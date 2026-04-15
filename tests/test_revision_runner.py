from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = PROJECT_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from content_automation.codex_runner import CodexRunner  # noqa: E402
from content_automation.discord_gate import DiscordApprovalGate  # noqa: E402
from content_automation.models import ApprovalStatus, Channel, ContentItem, ContentStatus  # noqa: E402
from content_automation.notion_store import NotionStore  # noqa: E402
from content_automation.revision_runner import RevisionRunnerService  # noqa: E402
from content_automation.settings import load_settings  # noqa: E402


class RevisionRunnerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = Path(tempfile.mkdtemp(prefix="content_automation_revision_"))
        (self.temp_dir / "config").mkdir(parents=True, exist_ok=True)
        (self.temp_dir / "config" / ".env").write_text("", encoding="utf-8")

    def tearDown(self) -> None:
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_run_revisions_rewrites_and_requeues_content(self) -> None:
        settings = load_settings(self.temp_dir)
        notion = NotionStore(settings)
        codex = CodexRunner(settings)
        discord = DiscordApprovalGate(settings)
        runner = RevisionRunnerService(settings, notion, codex, discord)

        content = ContentItem(
            content_id="content_revision_demo",
            title="revision demo",
            headline="기존 헤드라인",
            summary="기존 요약",
            cta="기존 CTA",
            primary_channel=Channel.WEBSITE,
            channel_targets=[Channel.WEBSITE, Channel.LINKEDIN],
            format_family="insight_post",
            body_markdown="# 기존 초안\n\n본문입니다.",
            status=ContentStatus.REVISION_REQUESTED,
            approval_status=ApprovalStatus.REVISION_REQUESTED,
            revision_number=0,
        )
        notion.save_content(content)
        notion.set_revision_instruction(content.content_id, "첫 문장을 더 강하게 바꾸고 CTA는 유지")

        result = runner.run(content_id=content.content_id)
        self.assertEqual(result["count"], 1)

        updated = notion.get_content(content.content_id)
        self.assertIsNotNone(updated)
        self.assertEqual(updated.status, ContentStatus.AWAITING_APPROVAL)
        self.assertEqual(updated.approval_status, ApprovalStatus.PENDING)
        self.assertEqual(updated.revision_number, 1)
        self.assertIn("수정 반영", updated.headline)
        self.assertIn("첫 문장을 더 강하게", updated.body_markdown)


if __name__ == "__main__":
    unittest.main()
