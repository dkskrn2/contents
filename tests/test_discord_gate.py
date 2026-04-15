from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path
import os


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = PROJECT_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from content_automation.discord_gate import ApprovalDecision, DiscordApprovalGate  # noqa: E402
from content_automation.models import ApprovalStatus, Channel, ContentItem, ContentStatus  # noqa: E402
from content_automation.settings import load_settings  # noqa: E402


class DiscordGateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = Path(tempfile.mkdtemp(prefix="content_automation_discord_"))
        (self.temp_dir / "config").mkdir(parents=True, exist_ok=True)
        (self.temp_dir / "config" / ".env").write_text("", encoding="utf-8")
        self._original_env: dict[str, str | None] = {}
        for key in [
            "DISCORD_BOT_TOKEN",
            "DISCORD_APPLICATION_ID",
            "DISCORD_PUBLIC_KEY",
            "DISCORD_GUILD_ID",
            "DISCORD_APPROVAL_CHANNEL_ID",
            "DISCORD_APPROVAL_CHANNEL_NAME",
        ]:
            self._original_env[key] = os.environ.get(key)
            os.environ.pop(key, None)

    def tearDown(self) -> None:
        for key, value in self._original_env.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def make_content(self) -> ContentItem:
        return ContentItem(
            content_id="content_demo",
            title="discord test",
            headline="headline",
            summary="summary",
            cta="cta",
            primary_channel=Channel.WEBSITE,
            channel_targets=[Channel.WEBSITE, Channel.LINKEDIN],
            format_family="insight_post",
            body_markdown="first paragraph\n\nsecond paragraph",
            status=ContentStatus.DRAFTED,
            approval_status=ApprovalStatus.PENDING,
        )

    def test_stub_mode_logs_without_bot_config(self) -> None:
        settings = load_settings(self.temp_dir)
        gate = DiscordApprovalGate(settings)
        payload = gate.send_approval_request(self.make_content())
        self.assertEqual(payload.content_id, "content_demo")
        log_text = (settings.paths.logs_system / "discord_approval.jsonl").read_text(encoding="utf-8")
        self.assertIn("approval_requested", log_text)
        self.assertIn("approval_stubbed", log_text)

    def test_live_mode_uses_injected_sender(self) -> None:
        (self.temp_dir / "config" / ".env").write_text(
            (
                "DISCORD_BOT_TOKEN=test-token\n"
                "DISCORD_APPLICATION_ID=app-123\n"
                "DISCORD_GUILD_ID=guild-123\n"
                "DISCORD_APPROVAL_CHANNEL_ID=channel-123\n"
                "DISCORD_APPROVAL_CHANNEL_NAME=ops\n"
            ),
            encoding="utf-8",
        )
        settings = load_settings(self.temp_dir)
        deliveries: list[dict[str, str]] = []
        added_reactions: list[tuple[str, str, str]] = []

        def fake_sender(channel_id: str, payload: dict[str, str]) -> dict[str, str]:
            deliveries.append({"channel_id": channel_id, "content": payload["content"]})
            return {"id": "message-123"}

        class FakeBotAPI:
            def add_reaction(self, channel_id: str, message_id: str, emoji: str) -> None:
                added_reactions.append((channel_id, message_id, emoji))

        gate = DiscordApprovalGate(settings, message_sender=fake_sender)
        gate.bot_api = FakeBotAPI()
        gate.send_approval_request(self.make_content())

        self.assertEqual(len(deliveries), 1)
        self.assertEqual(deliveries[0]["channel_id"], "channel-123")
        self.assertIn("content_demo", deliveries[0]["content"])
        self.assertIn("Draft preview", deliveries[0]["content"])
        self.assertIn("first paragraph", deliveries[0]["content"])
        self.assertNotIn("approve: a content_demo", deliveries[0]["content"])
        self.assertEqual(
            added_reactions,
            [
                ("channel-123", "message-123", "✅"),
                ("channel-123", "message-123", "✏️"),
                ("channel-123", "message-123", "❌"),
            ],
        )
        log_text = (settings.paths.logs_system / "discord_approval.jsonl").read_text(encoding="utf-8")
        self.assertIn("approval_delivered", log_text)

    def test_send_test_message_skips_without_bot_config(self) -> None:
        settings = load_settings(self.temp_dir)
        gate = DiscordApprovalGate(settings)
        payload = gate.send_test_message()
        self.assertEqual(payload["event"], "test_message_skipped")

    def test_poll_decisions_parses_and_dedupes_messages(self) -> None:
        (self.temp_dir / "config" / ".env").write_text(
            (
                "DISCORD_BOT_TOKEN=test-token\n"
                "DISCORD_APPROVAL_CHANNEL_ID=channel-123\n"
            ),
            encoding="utf-8",
        )
        settings = load_settings(self.temp_dir)
        gate = DiscordApprovalGate(settings)

        class FakeBotAPI:
            def get_channel_messages(self, channel_id: str, limit: int = 50):  # noqa: ARG002
                return [
                    {
                        "id": "1",
                        "content": "a abc123",
                        "author": {"username": "tester", "bot": False},
                    },
                    {
                        "id": "2",
                        "content": "수정 def456 hook is weak",
                        "author": {"username": "tester", "bot": False},
                    },
                    {
                        "id": "3",
                        "content": "거절 xyz789 off-topic",
                        "author": {"username": "tester", "bot": False},
                    },
                    {
                        "id": "4",
                        "content": "ignore this",
                        "author": {"username": "tester", "bot": False},
                    },
                ]

        gate.bot_api = FakeBotAPI()
        decisions = gate.poll_decisions()
        self.assertEqual(len(decisions), 3)
        self.assertEqual(decisions[0].action, "approve")
        self.assertEqual(decisions[0].content_id, "content_abc123")
        self.assertEqual(decisions[1].action, "revise")
        self.assertEqual(decisions[1].reason, "hook is weak")
        self.assertEqual(decisions[2].action, "reject")
        self.assertEqual(decisions[2].reason, "off-topic")

        again = gate.poll_decisions()
        self.assertEqual(again, [])

    def test_poll_decisions_parses_reactions_on_approval_message(self) -> None:
        (self.temp_dir / "config" / ".env").write_text(
            (
                "DISCORD_BOT_TOKEN=test-token\n"
                "DISCORD_APPROVAL_CHANNEL_ID=channel-123\n"
            ),
            encoding="utf-8",
        )
        settings = load_settings(self.temp_dir)
        gate = DiscordApprovalGate(settings)

        class FakeBotAPI:
            def get_channel_messages(self, channel_id: str, limit: int = 50):  # noqa: ARG002
                return [
                    {
                        "id": "200",
                        "content": "Approval request\n- content_id: content_demo123",
                        "author": {"username": "contents", "bot": True},
                        "reactions": [
                            {
                                "emoji": {"name": "✅"},
                                "count": 2,
                                "me": True,
                            }
                        ],
                    }
                ]

            def get_reaction_users(self, channel_id: str, message_id: str, emoji: str, limit: int = 20):  # noqa: ARG002
                if emoji == "✅":
                    return [{"id": "u1", "username": "reviewer", "bot": False}]
                return []

        gate.bot_api = FakeBotAPI()
        decisions = gate.poll_decisions()
        self.assertEqual(len(decisions), 1)
        self.assertEqual(decisions[0].action, "approve")
        self.assertEqual(decisions[0].content_id, "content_demo123")
        self.assertEqual(decisions[0].author_name, "reviewer")

        again = gate.poll_decisions()
        self.assertEqual(again, [])

    def test_apply_decision_updates_notion_workflow(self) -> None:
        settings = load_settings(self.temp_dir)
        gate = DiscordApprovalGate(settings)
        updates: list[dict[str, str]] = []

        class FakeNotion:
            def update_content_workflow(self, content_id: str, **kwargs) -> None:
                updates.append({"content_id": content_id, **kwargs})

        gate.apply_decision(
            FakeNotion(),
            ApprovalDecision(
                message_id="1",
                action="approve",
                content_id="content_approve",
                reason="",
                author_name="tester",
                raw_content="approve content_approve",
            ),
        )
        gate.apply_decision(
            FakeNotion(),
            ApprovalDecision(
                message_id="2",
                action="revise",
                content_id="content_revise",
                reason="shorten headline",
                author_name="tester",
                raw_content="revise content_revise shorten headline",
            ),
        )
        gate.apply_decision(
            FakeNotion(),
            ApprovalDecision(
                message_id="3",
                action="reject",
                content_id="content_reject",
                reason="off-topic",
                author_name="tester",
                raw_content="reject content_reject off-topic",
            ),
        )

        self.assertEqual(len(updates), 3)
        self.assertEqual(updates[0]["status"], "approved")
        self.assertEqual(updates[0]["approval_status"], "approved")
        self.assertEqual(updates[1]["status"], "revision_requested")
        self.assertEqual(updates[1]["revision_reason"], "shorten headline")
        self.assertEqual(updates[2]["status"], "quarantined")
        self.assertEqual(updates[2]["approval_status"], "rejected")


if __name__ == "__main__":
    unittest.main()
