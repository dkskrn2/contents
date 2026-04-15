from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = PROJECT_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from content_automation.models import ApprovalStatus, Asset, Brief, Channel, ContentItem, ContentStatus, FailureRecord, PublishAttempt, DeliveryPath  # noqa: E402
from content_automation.models import new_id  # noqa: E402
from content_automation.notion_schema import DEFINITIONS  # noqa: E402
from content_automation.notion_store import NotionStore  # noqa: E402
from content_automation.settings import load_settings  # noqa: E402


class NotionIntegrationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = Path(tempfile.mkdtemp(prefix="content_automation_notion_"))
        (self.temp_dir / "config").mkdir(parents=True, exist_ok=True)
        (self.temp_dir / "config" / ".env").write_text("", encoding="utf-8")

    def tearDown(self) -> None:
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_schema_definitions_exist_for_all_tables(self) -> None:
        expected = {
            "Source Items",
            "Briefs",
            "Content Items",
            "Assets",
            "Publish Attempts",
            "Failures",
            "Experiments",
        }
        self.assertEqual(set(DEFINITIONS.keys()), expected)

    def test_local_fallback_logging_without_token(self) -> None:
        settings = load_settings(self.temp_dir)
        store = NotionStore(settings)

        brief = Brief(
            brief_id=new_id("brief"),
            goal="lead",
            audience=["operator"],
            topic="notion integration",
            angle="save to notion",
            hook="hook",
            core_message="message",
            cta="cta",
            format_family="insight_post",
            channel_plan=["website"],
        )
        content = ContentItem(
            content_id=new_id("content"),
            title="notion content",
            headline="headline",
            summary="summary",
            cta="cta",
            primary_channel=Channel.WEBSITE,
            channel_targets=[Channel.WEBSITE],
            format_family="insight_post",
            status=ContentStatus.APPROVED,
            approval_status=ApprovalStatus.APPROVED,
        )
        asset = Asset(asset_id=new_id("asset"), content_id=content.content_id, provider="gemini", asset_type="image", local_path="runtime/downloads/demo.png")
        attempt = PublishAttempt(
            attempt_id=new_id("attempt"),
            content_id=content.content_id,
            channel=Channel.WEBSITE,
            delivery_path=DeliveryPath.OFFICIAL_API,
            status="stubbed",
            attempt_number=1,
        )
        failure = FailureRecord(
            failure_id=new_id("failure"),
            content_id=content.content_id,
            scope="system",
            step_name="test",
            error_type="RuntimeError",
            message="boom",
            retry_count=0,
        )

        store.save_brief(brief)
        store.save_content(content)
        store.save_asset(asset)
        store.save_publish_attempt(attempt)
        store.save_failure(failure)

        log_path = self.temp_dir / "runtime" / "logs" / "system" / "notion_store.jsonl"
        self.assertTrue(log_path.exists())
        log_text = log_path.read_text(encoding="utf-8")
        self.assertIn("save_briefs", log_text)
        self.assertIn("save_content_items", log_text)
        self.assertIn("save_assets", log_text)
        self.assertIn("save_publish_attempts", log_text)
        self.assertIn("save_failures", log_text)

    def test_probe_skips_without_token(self) -> None:
        settings = load_settings(self.temp_dir)
        store = NotionStore(settings)
        payload = store.probe()
        self.assertEqual(payload["event"], "probe_skipped")


if __name__ == "__main__":
    unittest.main()
