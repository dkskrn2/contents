from __future__ import annotations

import ast
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
MAIN_FILE = PROJECT_ROOT / "main.py"


class BriefGenerationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = Path(tempfile.mkdtemp(prefix="content_automation_briefs_"))
        (self.temp_dir / "config").mkdir(parents=True, exist_ok=True)

    def tearDown(self) -> None:
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def run_cli(self, command: str, input_path: Path | None = None) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        for key in [
            "CODEX_CLI_MODE",
            "CODEX_CLI_COMMAND",
            "CODEX_CLI_TIMEOUT_SECONDS",
            "DISCORD_BOT_TOKEN",
            "DISCORD_APPLICATION_ID",
            "DISCORD_PUBLIC_KEY",
            "DISCORD_GUILD_ID",
            "DISCORD_APPROVAL_CHANNEL_ID",
            "DISCORD_APPROVAL_CHANNEL_NAME",
            "NOTION_TOKEN",
            "NOTION_PARENT_PAGE_ID",
            "NOTION_SOURCE_ITEMS_DATA_SOURCE_ID",
            "NOTION_BRIEFS_DATA_SOURCE_ID",
            "NOTION_CONTENT_ITEMS_DATA_SOURCE_ID",
            "NOTION_ASSETS_DATA_SOURCE_ID",
            "NOTION_PUBLISH_ATTEMPTS_DATA_SOURCE_ID",
            "NOTION_FAILURES_DATA_SOURCE_ID",
            "NOTION_EXPERIMENTS_DATA_SOURCE_ID",
        ]:
            env.pop(key, None)

        args = ["python", str(MAIN_FILE), command, "--root", str(self.temp_dir)]
        if input_path is not None:
            args.extend(["--input", str(input_path)])
        return subprocess.run(
            args,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=60,
            check=False,
            cwd=str(PROJECT_ROOT),
            env=env,
        )

    def test_generate_briefs_from_pattern_signals(self) -> None:
        source_fixture = PROJECT_ROOT / "tests" / "fixtures" / "source" / "sample_source.json"

        result = self.run_cli("discover-sources", source_fixture)
        self.assertEqual(result.returncode, 0, result.stderr)

        result = self.run_cli("extract-patterns", self.temp_dir / "runtime" / "exports" / "discovered_sources.json")
        self.assertEqual(result.returncode, 0, result.stderr)

        result = self.run_cli("generate-briefs", self.temp_dir / "runtime" / "exports" / "pattern_signals.json")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = ast.literal_eval(result.stdout.strip())
        self.assertEqual(payload["count"], 1)

        export_path = self.temp_dir / "runtime" / "exports" / "briefs.json"
        self.assertTrue(export_path.exists())
        export_payload = json.loads(export_path.read_text(encoding="utf-8"))
        self.assertEqual(export_payload["count"], 1)
        brief = export_payload["briefs"][0]
        self.assertIn("brief_id", brief)
        self.assertIn(brief["goal"], {"lead", "reach", "save", "click"})
        self.assertTrue(brief["channel_plan"])

        notion_log = (self.temp_dir / "runtime" / "logs" / "system" / "notion_store.jsonl").read_text(encoding="utf-8")
        self.assertIn("save_briefs", notion_log.lower())


if __name__ == "__main__":
    unittest.main()
