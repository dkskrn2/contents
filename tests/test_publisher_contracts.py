from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = PROJECT_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from content_automation.models import Asset, Channel, ContentItem, FailureRecord, new_id  # noqa: E402
from content_automation.models import ApprovalStatus, ContentStatus  # noqa: E402
from content_automation.notion_store import NotionStore  # noqa: E402
from content_automation.publishers import build_publishers  # noqa: E402
from content_automation.settings import load_settings  # noqa: E402


REQUIRED_KEYS = json.loads(
    (PROJECT_ROOT / "tests" / "golden" / "publish_attempt_required_keys.json").read_text(encoding="utf-8")
)


class PublisherContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = Path(tempfile.mkdtemp(prefix="content_automation_publishers_"))
        (self.temp_dir / "config").mkdir(parents=True, exist_ok=True)
        self.write_env("")

    def tearDown(self) -> None:
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def write_env(self, extra: str) -> None:
        env_file = self.temp_dir / "config" / ".env"
        env_file.write_text(extra, encoding="utf-8")

    def make_settings(self):
        return load_settings(self.temp_dir)

    def make_content(self) -> ContentItem:
        return ContentItem(
            content_id=new_id("content"),
            title="publisher contract test",
            headline="publisher headline",
            summary="publisher summary",
            cta="publisher cta",
            primary_channel=Channel.WEBSITE,
            channel_targets=[Channel.INSTAGRAM, Channel.THREADS, Channel.WEBSITE, Channel.LINKEDIN, Channel.LINE],
            format_family="insight_post",
            status=ContentStatus.APPROVED,
            approval_status=ApprovalStatus.APPROVED,
        )

    def make_assets(self, content_id: str) -> list[Asset]:
        return [
            Asset(
                asset_id=new_id("asset"),
                content_id=content_id,
                provider="gemini",
                asset_type="image",
                local_path="runtime/downloads/demo.png",
            )
        ]

    def test_all_publishers_emit_required_contract(self) -> None:
        settings = self.make_settings()
        publishers = build_publishers(settings)
        content = self.make_content()
        assets = self.make_assets(content.content_id)

        for channel, publisher in publishers.items():
            attempt = publisher.publish(content, assets)
            payload = attempt.to_dict()
            for key in REQUIRED_KEYS:
                self.assertIn(key, payload)
            self.assertEqual(payload["channel"], channel.value)
            self.assertEqual(payload["delivery_path"], "official_api")

            log_file = settings.paths.logs_publish / f"{channel.value}.jsonl"
            self.assertTrue(log_file.exists(), f"missing publish log for {channel.value}")
            log_text = log_file.read_text(encoding="utf-8")
            self.assertIn("publish_stub", log_text)

    def test_selected_publisher_failure_is_visible(self) -> None:
        self.write_env("HARNESS_FAIL_PUBLISH=linkedin\n")
        settings = self.make_settings()
        publishers = build_publishers(settings)
        content = self.make_content()
        assets = self.make_assets(content.content_id)

        with self.assertRaises(RuntimeError):
            publishers[Channel.LINKEDIN].publish(content, assets)

        log_file = settings.paths.logs_publish / "linkedin.jsonl"
        self.assertTrue(log_file.exists())
        log_text = log_file.read_text(encoding="utf-8")
        self.assertIn("publish_injected_failure", log_text)

    def test_publish_failure_can_be_recorded_in_notion_store(self) -> None:
        settings = self.make_settings()
        notion = NotionStore(settings)
        failure = FailureRecord(
            failure_id=new_id("failure"),
            content_id=new_id("content"),
            scope="publish",
            step_name="linkedin_publish",
            error_type="RuntimeError",
            message="Injected publish failure for linkedin",
            retry_count=0,
        )
        notion.save_failure(failure)
        notion_log = settings.paths.logs_system / "notion_store.jsonl"
        self.assertTrue(notion_log.exists())
        self.assertIn("save_failure", notion_log.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
