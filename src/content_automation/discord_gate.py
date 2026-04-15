from __future__ import annotations

from dataclasses import dataclass
import json
import re
from pathlib import Path
from typing import Any, Callable
from urllib import error, parse, request

from .logging_utils import append_jsonl
from .models import ApprovalStatus, ContentItem, ContentStatus, utcnow_iso
from .settings import Settings


@dataclass
class ApprovalRequest:
    content_id: str
    channel_targets: list[str]
    title: str
    headline: str
    summary: str
    cta: str
    body_markdown: str
    revision_number: int


@dataclass
class ApprovalDecision:
    message_id: str
    action: str
    content_id: str
    reason: str
    author_name: str
    raw_content: str


class DiscordDeliveryError(RuntimeError):
    pass


class DiscordBotAPI:
    def __init__(self, bot_token: str) -> None:
        self.bot_token = bot_token
        self.base_url = "https://discord.com/api/v10"
        self._opener = request.build_opener(request.ProxyHandler({}))

    def send_message(self, channel_id: str, payload: dict[str, Any]) -> dict[str, Any]:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        req = request.Request(
            f"{self.base_url}/channels/{channel_id}/messages",
            data=body,
            method="POST",
            headers={
                "Authorization": f"Bot {self.bot_token}",
                "Content-Type": "application/json",
                "Accept": "application/json",
                "User-Agent": "contents-runtime/0.1 (+https://discord.com)",
            },
        )
        try:
            with self._opener.open(req, timeout=30) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                return json.loads(raw) if raw else {}
        except error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            raise DiscordDeliveryError(f"Discord bot send failed: {exc.code} {raw}") from exc
        except error.URLError as exc:
            raise DiscordDeliveryError(f"Discord bot send failed: {exc.reason}") from exc

    def get_channel_messages(self, channel_id: str, limit: int = 50) -> list[dict[str, Any]]:
        req = request.Request(
            f"{self.base_url}/channels/{channel_id}/messages?limit={limit}",
            method="GET",
            headers={
                "Authorization": f"Bot {self.bot_token}",
                "Accept": "application/json",
                "User-Agent": "contents-runtime/0.1 (+https://discord.com)",
            },
        )
        try:
            with self._opener.open(req, timeout=30) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                payload = json.loads(raw) if raw else []
                return payload if isinstance(payload, list) else []
        except error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            raise DiscordDeliveryError(f"Discord bot read failed: {exc.code} {raw}") from exc
        except error.URLError as exc:
            raise DiscordDeliveryError(f"Discord bot read failed: {exc.reason}") from exc

    def add_reaction(self, channel_id: str, message_id: str, emoji: str) -> None:
        encoded_emoji = parse.quote(emoji, safe="")
        req = request.Request(
            f"{self.base_url}/channels/{channel_id}/messages/{message_id}/reactions/{encoded_emoji}/@me",
            method="PUT",
            headers={
                "Authorization": f"Bot {self.bot_token}",
                "Accept": "application/json",
                "User-Agent": "contents-runtime/0.1 (+https://discord.com)",
            },
        )
        try:
            with self._opener.open(req, timeout=30):
                return
        except error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            raise DiscordDeliveryError(f"Discord bot reaction add failed: {exc.code} {raw}") from exc
        except error.URLError as exc:
            raise DiscordDeliveryError(f"Discord bot reaction add failed: {exc.reason}") from exc

    def get_reaction_users(self, channel_id: str, message_id: str, emoji: str, limit: int = 20) -> list[dict[str, Any]]:
        encoded_emoji = parse.quote(emoji, safe="")
        req = request.Request(
            f"{self.base_url}/channels/{channel_id}/messages/{message_id}/reactions/{encoded_emoji}?limit={limit}",
            method="GET",
            headers={
                "Authorization": f"Bot {self.bot_token}",
                "Accept": "application/json",
                "User-Agent": "contents-runtime/0.1 (+https://discord.com)",
            },
        )
        try:
            with self._opener.open(req, timeout=30) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                payload = json.loads(raw) if raw else []
                return payload if isinstance(payload, list) else []
        except error.HTTPError as exc:
            raw = exc.read().decode("utf-8", errors="replace")
            raise DiscordDeliveryError(f"Discord bot reaction read failed: {exc.code} {raw}") from exc
        except error.URLError as exc:
            raise DiscordDeliveryError(f"Discord bot reaction read failed: {exc.reason}") from exc


class DiscordApprovalGate:
    """Discord bot approval gate with local stub fallback."""

    REACTION_ACTIONS = {
        "✅": "approve",
        "✏️": "revise",
        "❌": "reject",
    }

    def __init__(self, settings: Settings, message_sender: Callable[[str, dict[str, Any]], Any] | None = None) -> None:
        self.settings = settings
        self.log_path = settings.paths.logs_system / "discord_approval.jsonl"
        self.processed_ids_path = settings.paths.cache / "discord_processed_message_ids.json"
        self.bot_api = DiscordBotAPI(settings.discord_bot_token) if settings.discord_bot_token else None
        self.message_sender = message_sender or self._default_message_sender
        self.processed_ids = self._load_processed_ids()

    def is_enabled(self) -> bool:
        return bool(self.settings.discord_bot_token.strip() and self.settings.discord_approval_channel_id.strip())

    def probe(self) -> dict[str, Any]:
        payload = {
            "event": "probe",
            "configured": self.is_enabled(),
            "channel_id": self.settings.discord_approval_channel_id,
            "channel_name": self.settings.discord_approval_channel_name,
            "application_id": self.settings.discord_application_id,
        }
        append_jsonl(self.log_path, payload)
        return payload

    def send_test_message(self) -> dict[str, Any]:
        if not self.is_enabled():
            payload = {"event": "test_message_skipped", "reason": "missing_bot_config"}
            append_jsonl(self.log_path, payload)
            return payload
        message = {
            "content": (
                "Discord bot approval gate test\n"
                f"- channel_id: {self.settings.discord_approval_channel_id}\n"
                f"- channel_name: {self.settings.discord_approval_channel_name or 'default'}\n"
                "- status: bot reachable"
            )
        }
        self.message_sender(self.settings.discord_approval_channel_id, message)
        payload = {"event": "test_message_sent", "channel_id": self.settings.discord_approval_channel_id}
        append_jsonl(self.log_path, payload)
        return payload

    def _default_message_sender(self, channel_id: str, payload: dict[str, Any]) -> Any:
        if not self.bot_api:
            raise DiscordDeliveryError("Discord bot token is not configured")
        return self.bot_api.send_message(channel_id, payload)

    def _load_processed_ids(self) -> set[str]:
        if not self.processed_ids_path.exists():
            return set()
        try:
            payload = json.loads(self.processed_ids_path.read_text(encoding="utf-8"))
            return {str(item) for item in payload}
        except json.JSONDecodeError:
            return set()

    def _save_processed_ids(self) -> None:
        self.processed_ids_path.parent.mkdir(parents=True, exist_ok=True)
        self.processed_ids_path.write_text(
            json.dumps(sorted(self.processed_ids), ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def _truncate(self, text: str, limit: int) -> str:
        cleaned = re.sub(r"\n{3,}", "\n\n", text.strip())
        if len(cleaned) <= limit:
            return cleaned
        return cleaned[: max(0, limit - 3)].rstrip() + "..."

    def _extract_content_id_from_message(self, content: str) -> str:
        match = re.search(r"content_id:\s*(content_[A-Za-z0-9]+)", content)
        return match.group(1) if match else ""

    def _build_approval_message(self, payload: ApprovalRequest) -> dict[str, Any]:
        draft_body = self._truncate(payload.body_markdown or "(draft body missing)", 900)
        lines = [
            "Approval request",
            f"- content_id: {payload.content_id}",
            f"- channels: {', '.join(payload.channel_targets)}",
            f"- title: {payload.title}",
            f"- headline: {payload.headline}",
            f"- summary: {payload.summary}",
            f"- cta: {payload.cta}",
            f"- revision: {payload.revision_number}",
            "",
            "Draft preview",
            draft_body,
            "",
            "Decision",
            "- use the buttons below",
        ]
        if self.settings.discord_approval_channel_name:
            lines.insert(1, f"- approval_channel: {self.settings.discord_approval_channel_name}")
        return {
            "content": self._truncate("\n".join(lines), 1900),
            "components": [
                {
                    "type": 1,
                    "components": [
                        {
                            "type": 2,
                            "style": 3,
                            "label": "Approve",
                            "custom_id": f"approve:{payload.content_id}",
                        },
                        {
                            "type": 2,
                            "style": 1,
                            "label": "Revise",
                            "custom_id": f"revise:{payload.content_id}",
                        },
                        {
                            "type": 2,
                            "style": 4,
                            "label": "Reject",
                            "custom_id": f"reject:{payload.content_id}",
                        },
                    ],
                }
            ],
        }

    def _build_revision_message(self, content: ContentItem, reason: str) -> dict[str, Any]:
        lines = [
            "Revision requested",
            f"- content_id: {content.content_id}",
            f"- title: {content.title}",
            f"- revision: {content.revision_number}",
            f"- current_reason: {reason or 'Requested via Discord reaction'}",
            "",
            "Next step",
            "- open the matching Notion Content Item",
            "- fill the revision_reason field with concrete rewrite instructions",
            "- run: python main.py run-revisions",
        ]
        if self.settings.discord_approval_channel_name:
            lines.insert(1, f"- approval_channel: {self.settings.discord_approval_channel_name}")
        return {"content": "\n".join(lines)}

    def send_approval_request(self, content: ContentItem) -> ApprovalRequest:
        if self.settings.harness_fail_discord:
            append_jsonl(
                self.log_path,
                {
                    "event": "injected_failure",
                    "payload": {"content_id": content.content_id, "reason": "HARNESS_FAIL_DISCORD"},
                },
            )
            raise RuntimeError("Injected discord failure for harness")
        payload = ApprovalRequest(
            content_id=content.content_id,
            channel_targets=[channel.value for channel in content.channel_targets],
            title=content.title,
            headline=content.headline,
            summary=content.summary,
            cta=content.cta,
            body_markdown=content.body_markdown,
            revision_number=content.revision_number,
        )
        append_jsonl(self.log_path, {"event": "approval_requested", "payload": payload.__dict__})
        if self.is_enabled():
            response = self.message_sender(self.settings.discord_approval_channel_id, self._build_approval_message(payload))
            message_id = str((response or {}).get("id", ""))
            if message_id and self.bot_api:
                for emoji in self.REACTION_ACTIONS:
                    try:
                        self.bot_api.add_reaction(self.settings.discord_approval_channel_id, message_id, emoji)
                    except Exception as exc:
                        append_jsonl(
                            self.log_path,
                            {
                                "event": "approval_reaction_add_failed",
                                "payload": {
                                    "content_id": payload.content_id,
                                    "message_id": message_id,
                                    "emoji": emoji,
                                    "error": str(exc),
                                },
                            },
                        )
            append_jsonl(
                self.log_path,
                {"event": "approval_delivered", "payload": {**payload.__dict__, "message_id": message_id or None}},
            )
        else:
            append_jsonl(self.log_path, {"event": "approval_stubbed", "payload": payload.__dict__})
        return payload

    def send_revision_notice(self, content: ContentItem, reason: str) -> None:
        payload = {"content_id": content.content_id, "reason": reason, "revision_number": content.revision_number}
        append_jsonl(
            self.log_path,
            {
                "event": "revision_requested",
                "payload": payload,
            },
        )
        if self.is_enabled():
            self.message_sender(self.settings.discord_approval_channel_id, self._build_revision_message(content, reason))
            append_jsonl(self.log_path, {"event": "revision_delivered", "payload": payload})
        else:
            append_jsonl(self.log_path, {"event": "revision_stubbed", "payload": payload})

    def poll_decisions(self, limit: int = 50) -> list[ApprovalDecision]:
        if not self.is_enabled():
            return []
        if not self.bot_api:
            return []
        messages = self.bot_api.get_channel_messages(self.settings.discord_approval_channel_id, limit=limit)
        decisions: list[ApprovalDecision] = []
        ordered_messages = sorted(messages, key=lambda item: int(str(item.get("id", "0")) or "0"))
        for message in ordered_messages:
            message_id = str(message.get("id", ""))
            if not message_id:
                continue
            author = message.get("author", {}) or {}
            content = str(message.get("content", "")).strip()
            if author.get("bot"):
                decisions.extend(self._poll_reaction_decisions(message))
                continue
            if message_id in self.processed_ids:
                continue
            decision = self._parse_decision(message_id, content, str(author.get("username", "")))
            if decision:
                decisions.append(decision)
                self.processed_ids.add(message_id)
        if decisions:
            self._save_processed_ids()
            for decision in decisions:
                append_jsonl(self.log_path, {"event": "approval_decision_polled", "payload": decision.__dict__})
        return decisions

    def _poll_reaction_decisions(self, message: dict[str, Any]) -> list[ApprovalDecision]:
        if not self.bot_api:
            return []
        content = str(message.get("content", "")).strip()
        content_id = self._extract_content_id_from_message(content)
        if not content_id:
            return []
        message_id = str(message.get("id", ""))
        reaction_meta = {
            str(((item.get("emoji") or {}).get("name") or "")): {
                "count": int(item.get("count", 0) or 0),
                "me": bool(item.get("me")),
            }
            for item in (message.get("reactions") or [])
        }
        if not reaction_meta:
            return []
        decisions: list[ApprovalDecision] = []
        for emoji, action in self.REACTION_ACTIONS.items():
            meta = reaction_meta.get(emoji)
            if not meta:
                continue
            self_count = 1 if meta.get("me") else 0
            if int(meta.get("count", 0)) <= self_count:
                continue
            try:
                reaction_users = self.bot_api.get_reaction_users(
                    self.settings.discord_approval_channel_id,
                    message_id,
                    emoji,
                    limit=20,
                )
            except Exception as exc:
                append_jsonl(
                    self.log_path,
                    {
                        "event": "approval_reaction_read_failed",
                        "payload": {"message_id": message_id, "emoji": emoji, "error": str(exc)},
                    },
                )
                continue
            for user in reaction_users:
                if user.get("bot"):
                    continue
                user_id = str(user.get("id", ""))
                processed_key = f"reaction:{message_id}:{user_id}:{emoji}"
                if not user_id or processed_key in self.processed_ids:
                    continue
                reason = ""
                if action == "revise":
                    reason = "Requested via Discord reaction"
                elif action == "reject":
                    reason = "Rejected via Discord reaction"
                decisions.append(
                    ApprovalDecision(
                        message_id=message_id,
                        action=action,
                        content_id=content_id,
                        reason=reason,
                        author_name=str(user.get("username", "")),
                        raw_content=f"reaction:{emoji}",
                    )
                )
                self.processed_ids.add(processed_key)
        return decisions

    def _parse_decision(self, message_id: str, content: str, author_name: str) -> ApprovalDecision | None:
        pattern = re.compile(
            r"^\s*/?(approve|approved|a|승인|revise|revision|r|수정|reject|rejected|x|거절)\s+((?:content_)?[A-Za-z0-9]+)(?:\s+(.+))?\s*$",
            re.IGNORECASE,
        )
        match = pattern.match(content)
        if not match:
            return None
        raw_action = match.group(1).lower()
        action = {
            "approved": "approve",
            "approve": "approve",
            "a": "approve",
            "승인": "approve",
            "revise": "revise",
            "revision": "revise",
            "r": "revise",
            "수정": "revise",
            "reject": "reject",
            "rejected": "reject",
            "x": "reject",
            "거절": "reject",
        }[raw_action]
        content_id = match.group(2)
        if not content_id.lower().startswith("content_"):
            content_id = f"content_{content_id}"
        return ApprovalDecision(
            message_id=message_id,
            action=action,
            content_id=content_id,
            reason=(match.group(3) or "").strip(),
            author_name=author_name,
            raw_content=content,
        )

    def parse_interaction_custom_id(self, custom_id: str, *, actor_name: str, message_id: str) -> ApprovalDecision | None:
        parts = custom_id.strip().split(":", 1)
        if len(parts) != 2:
            return None
        action, content_id = parts
        action = action.strip().lower()
        content_id = content_id.strip()
        if action not in {"approve", "revise", "reject"} or not content_id:
            return None
        if not content_id.startswith("content_"):
            content_id = f"content_{content_id}"
        reason = ""
        if action == "revise":
            reason = "Requested via Discord button"
        elif action == "reject":
            reason = "Rejected via Discord button"
        return ApprovalDecision(
            message_id=message_id,
            action=action,
            content_id=content_id,
            reason=reason,
            author_name=actor_name,
            raw_content=f"button:{custom_id}",
        )

    def apply_decision(self, notion, decision: ApprovalDecision) -> dict[str, Any]:
        if decision.action == "approve":
            notion.update_content_workflow(
                decision.content_id,
                status=ContentStatus.APPROVED.value,
                approval_status=ApprovalStatus.APPROVED.value,
                approved_at=utcnow_iso(),
            )
        elif decision.action == "revise":
            notion.update_content_workflow(
                decision.content_id,
                status=ContentStatus.REVISION_REQUESTED.value,
                approval_status=ApprovalStatus.REVISION_REQUESTED.value,
                revision_reason=decision.reason,
            )
            if hasattr(notion, "get_content"):
                content = notion.get_content(decision.content_id)
                if content:
                    self.send_revision_notice(content, decision.reason)
        else:
            notion.update_content_workflow(
                decision.content_id,
                status=ContentStatus.QUARANTINED.value,
                approval_status=ApprovalStatus.REJECTED.value,
                quarantine_reason=decision.reason or "Rejected from Discord approval channel",
            )
        payload = {
            "message_id": decision.message_id,
            "content_id": decision.content_id,
            "action": decision.action,
            "reason": decision.reason,
            "author_name": decision.author_name,
        }
        append_jsonl(self.log_path, {"event": "approval_decision_applied", "payload": payload})
        return payload
