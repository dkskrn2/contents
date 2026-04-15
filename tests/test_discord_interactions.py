from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = PROJECT_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from content_automation.codex_runner import CodexRunner  # noqa: E402
from content_automation.discord_gate import ApprovalRequest, DiscordApprovalGate  # noqa: E402
from content_automation.discord_interactions import DiscordInteractionService  # noqa: E402
from content_automation.models import ApprovalStatus, Channel, ContentItem, ContentStatus  # noqa: E402
from content_automation.notion_store import NotionStore  # noqa: E402
from content_automation.publish_queue import PublishQueue  # noqa: E402
from content_automation.settings import load_settings  # noqa: E402


class DiscordInteractionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = Path(tempfile.mkdtemp(prefix="content_automation_interactions_"))
        (self.temp_dir / "config").mkdir(parents=True, exist_ok=True)
        self._original_env: dict[str, str | None] = {}
        for key in [
            "DISCORD_PUBLIC_KEY",
            "DISCORD_INTERACTIONS_PATH",
            "DISCORD_INTERACTIONS_HOST",
            "DISCORD_INTERACTIONS_PORT",
        ]:
            self._original_env[key] = os.environ.get(key)
            os.environ.pop(key, None)
        private_key = Ed25519PrivateKey.generate()
        public_key = private_key.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw).hex()
        self.private_key = private_key
        (self.temp_dir / "config" / ".env").write_text(
            (
                f"DISCORD_PUBLIC_KEY={public_key}\n"
                "DISCORD_INTERACTIONS_PATH=/discord/interactions\n"
            ),
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        for key, value in self._original_env.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_button_interaction_updates_status(self) -> None:
        settings = load_settings(self.temp_dir)
        notion = NotionStore(settings)
        gate = DiscordApprovalGate(settings)
        service = DiscordInteractionService(settings, notion, CodexRunner(settings), gate)

        content = ContentItem(
            content_id="content_button_demo",
            title="button demo",
            headline="button demo headline",
            summary="summary",
            cta="cta",
            primary_channel=Channel.WEBSITE,
            channel_targets=[Channel.WEBSITE],
            format_family="insight_post",
            status=ContentStatus.AWAITING_APPROVAL,
            approval_status=ApprovalStatus.PENDING,
        )
        notion.save_content(content)

        body = {
            "type": 3,
            "data": {"custom_id": "approve:content_button_demo"},
            "message": {"id": "msg-1", "content": "Approval request\n- content_id: content_button_demo"},
            "member": {"user": {"username": "tester"}},
        }
        raw = json.dumps(body, ensure_ascii=False).encode("utf-8")
        timestamp = "1234567890"
        signature = self.private_key.sign(timestamp.encode("utf-8") + raw).hex()

        status, payload = service.handle_request(
            {"X-Signature-Ed25519": signature, "X-Signature-Timestamp": timestamp},
            raw,
        )
        self.assertEqual(status, 200)
        self.assertEqual(payload["type"], 7)
        updated = notion.get_content("content_button_demo")
        self.assertIsNotNone(updated)
        self.assertEqual(updated.status, ContentStatus.APPROVED)
        self.assertEqual(updated.approval_status, ApprovalStatus.APPROVED)
        jobs = json.loads((settings.paths.cache / "publish_jobs.json").read_text(encoding="utf-8"))
        self.assertEqual(len(jobs), 1)
        self.assertEqual(jobs[0]["content_id"], "content_button_demo")

    def test_approval_message_contains_buttons(self) -> None:
        settings = load_settings(self.temp_dir)
        gate = DiscordApprovalGate(settings)
        payload = gate._build_approval_message(  # noqa: SLF001
            ApprovalRequest(
                content_id="content_button_payload",
                channel_targets=["website"],
                title="title",
                headline="headline",
                summary="summary",
                cta="cta",
                body_markdown="body",
                revision_number=0,
            )
        )
        components = payload.get("components", [])
        self.assertEqual(len(components), 1)
        buttons = components[0]["components"]
        self.assertEqual([button["label"] for button in buttons], ["Approve", "Revise", "Reject"])
        self.assertEqual(buttons[0]["custom_id"], "approve:content_button_payload")

    def test_health_payload_exposes_service_status(self) -> None:
        settings = load_settings(self.temp_dir)
        notion = NotionStore(settings)
        gate = DiscordApprovalGate(settings)
        service = DiscordInteractionService(settings, notion, CodexRunner(settings), gate)

        payload = service.health_payload()

        self.assertEqual(payload["status"], "ok")
        self.assertEqual(payload["service"], "discord-interactions")
        self.assertEqual(payload["path"], "/discord/interactions")


if __name__ == "__main__":
    unittest.main()
