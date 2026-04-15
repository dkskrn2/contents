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

from content_automation.models import ApprovalStatus, Channel, ContentItem, ContentStatus  # noqa: E402
from content_automation.notion_store import NotionStore  # noqa: E402
from content_automation.publish_queue import PublishQueue  # noqa: E402
from content_automation.publish_runner import PublishRunnerService  # noqa: E402
from content_automation.settings import load_settings  # noqa: E402


class PublishQueueTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = Path(tempfile.mkdtemp(prefix="content_automation_publish_queue_"))
        (self.temp_dir / "config").mkdir(parents=True, exist_ok=True)
        (self.temp_dir / "config" / ".env").write_text("", encoding="utf-8")

    def tearDown(self) -> None:
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _make_content(self) -> ContentItem:
        return ContentItem(
            content_id="content_publish_demo",
            title="publish demo",
            headline="headline",
            summary="summary",
            cta="cta",
            primary_channel=Channel.WEBSITE,
            channel_targets=[Channel.WEBSITE, Channel.LINE],
            format_family="insight_post",
            status=ContentStatus.APPROVED,
            approval_status=ApprovalStatus.APPROVED,
            revision_number=0,
        )

    def test_enqueue_dedupes_by_content_and_revision(self) -> None:
        settings = load_settings(self.temp_dir)
        queue = PublishQueue(settings)
        content = self._make_content()

        first = queue.enqueue_content(content)
        second = queue.enqueue_content(content)

        self.assertTrue(first["queued"])
        self.assertFalse(second["queued"])
        self.assertTrue(second["duplicate"])
        jobs = json.loads((settings.paths.cache / "publish_jobs.json").read_text(encoding="utf-8"))
        self.assertEqual(len(jobs), 1)

    def test_publish_worker_processes_queue_and_updates_content(self) -> None:
        settings = load_settings(self.temp_dir)
        notion = NotionStore(settings)
        queue = PublishQueue(settings)
        content = self._make_content()
        notion.save_content(content)
        queue.enqueue_content(content)

        runner = PublishRunnerService(settings, notion)
        result = runner.run_once()

        self.assertEqual(result["status"], "published")
        updated = notion.get_content(content.content_id)
        self.assertIsNotNone(updated)
        self.assertEqual(updated.status, ContentStatus.PUBLISHED)
        jobs = json.loads((settings.paths.cache / "publish_jobs.json").read_text(encoding="utf-8"))
        self.assertEqual(jobs[0]["status"], "completed")
        self.assertTrue((settings.paths.logs_publish / "website.jsonl").exists())
        self.assertTrue((settings.paths.logs_publish / "line.jsonl").exists())


if __name__ == "__main__":
    unittest.main()
