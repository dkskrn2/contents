from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from .codex_runner import CodexRunner
from .discord_gate import ApprovalDecision, DiscordApprovalGate
from .logging_utils import append_jsonl
from .notion_store import NotionStore
from .publish_queue import PublishQueue
from .settings import Settings


class DiscordInteractionService:
    def __init__(self, settings: Settings, notion: NotionStore, codex: CodexRunner, gate: DiscordApprovalGate) -> None:
        self.settings = settings
        self.notion = notion
        self.codex = codex
        self.gate = gate
        self.publish_queue = PublishQueue(settings)
        self.log_path = settings.paths.logs_system / "discord_interactions.jsonl"
        self.path = settings.discord_interactions_path
        self.health_path = "/healthz"
        self._public_key = Ed25519PublicKey.from_public_bytes(bytes.fromhex(settings.discord_public_key))

    def verify_request(self, *, signature: str, timestamp: str, body: bytes) -> bool:
        try:
            self._public_key.verify(bytes.fromhex(signature), timestamp.encode("utf-8") + body)
            return True
        except (InvalidSignature, ValueError):
            return False

    def handle_request(self, headers: dict[str, str], body: bytes) -> tuple[int, dict[str, Any]]:
        signature = headers.get("X-Signature-Ed25519", "")
        timestamp = headers.get("X-Signature-Timestamp", "")
        if not signature or not timestamp or not self.verify_request(signature=signature, timestamp=timestamp, body=body):
            append_jsonl(self.log_path, {"event": "interaction_invalid_signature"})
            return 401, {"error": "invalid signature"}
        payload = json.loads(body.decode("utf-8"))
        interaction_type = int(payload.get("type", 0) or 0)
        if interaction_type == 1:
            return 200, {"type": 1}
        if interaction_type != 3:
            return 200, {"type": 4, "data": {"content": "Unsupported interaction.", "flags": 64}}
        return self._handle_component_interaction(payload)

    def _handle_component_interaction(self, payload: dict[str, Any]) -> tuple[int, dict[str, Any]]:
        data = payload.get("data", {}) or {}
        custom_id = str(data.get("custom_id", ""))
        actor_name = str((payload.get("member", {}) or {}).get("user", {}).get("username", "")) or str(
            (payload.get("user", {}) or {}).get("username", "")
        )
        message_id = str((payload.get("message", {}) or {}).get("id", ""))
        decision = self.gate.parse_interaction_custom_id(custom_id, actor_name=actor_name, message_id=message_id)
        if not decision:
            return 200, {"type": 4, "data": {"content": "Invalid action.", "flags": 64}}
        current = self.notion.get_content(decision.content_id)
        if current is None:
            current = self.notion.sync_content_from_remote(decision.content_id)
        if current and current.approval_status.value in {"approved", "rejected"}:
            return 200, {"type": 4, "data": {"content": "This item is already closed.", "flags": 64}}
        self.gate.apply_decision(self.notion, decision)
        if decision.action == "approve":
            approved_content = self.notion.get_content(decision.content_id)
            if approved_content is None:
                approved_content = self.notion.sync_content_from_remote(decision.content_id)
            if approved_content is not None:
                enqueue_payload = self.publish_queue.enqueue_content(approved_content)
                append_jsonl(
                    self.log_path,
                    {
                        "event": "publish_job_enqueued_from_interaction",
                        "payload": {
                            "content_id": decision.content_id,
                            "enqueue": enqueue_payload,
                        },
                    },
                )
        updated_message = self._build_updated_message(payload, decision)
        append_jsonl(self.log_path, {"event": "interaction_applied", "payload": decision.__dict__})
        return 200, {"type": 7, "data": updated_message}

    def health_payload(self) -> dict[str, Any]:
        return {
            "status": "ok",
            "service": "discord-interactions",
            "path": self.path,
        }

    def _build_updated_message(self, payload: dict[str, Any], decision: ApprovalDecision) -> dict[str, Any]:
        original_content = str((payload.get("message", {}) or {}).get("content", ""))
        status_line = {
            "approve": f"Status: approved by {decision.author_name}",
            "revise": f"Status: revision requested by {decision.author_name}",
            "reject": f"Status: rejected by {decision.author_name}",
        }[decision.action]
        return {
            "content": f"{original_content}\n\n{status_line}",
            "components": [],
        }


class DiscordInteractionHandler(BaseHTTPRequestHandler):
    service: DiscordInteractionService | None = None

    def _write_json(self, status: int, payload: dict[str, Any]) -> None:
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:  # noqa: N802
        if not self.service:
            self._write_json(503, {"status": "booting"})
            return
        if self.path == self.service.health_path:
            self._write_json(200, self.service.health_payload())
            return
        self._write_json(404, {"error": "not found"})

    def do_POST(self) -> None:  # noqa: N802
        if not self.service or self.path != self.service.path:
            self._write_json(404, {"error": "not found"})
            return
        content_length = int(self.headers.get("Content-Length", "0") or 0)
        body = self.rfile.read(content_length)
        status, payload = self.service.handle_request(dict(self.headers.items()), body)
        self._write_json(status, payload)

    def log_message(self, format: str, *args) -> None:  # noqa: A003
        return


def run_discord_interaction_server(settings: Settings, notion: NotionStore, codex: CodexRunner, gate: DiscordApprovalGate) -> None:
    service = DiscordInteractionService(settings, notion, codex, gate)
    DiscordInteractionHandler.service = service
    server = ThreadingHTTPServer((settings.discord_interactions_host, settings.discord_interactions_port), DiscordInteractionHandler)
    append_jsonl(
        service.log_path,
        {
            "event": "interaction_server_started",
            "host": settings.discord_interactions_host,
            "port": settings.discord_interactions_port,
            "path": settings.discord_interactions_path,
        },
    )
    try:
        server.serve_forever()
    finally:
        server.server_close()
