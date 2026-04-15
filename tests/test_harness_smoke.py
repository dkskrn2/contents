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
GOLDEN_DEMO_RUN = json.loads((PROJECT_ROOT / "tests" / "golden" / "demo_run_expected.json").read_text(encoding="utf-8"))


class HarnessSmokeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = Path(tempfile.mkdtemp(prefix="content_automation_harness_"))
        (self.temp_dir / "config").mkdir(parents=True, exist_ok=True)

    def tearDown(self) -> None:
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def run_cli(self, command: str, extra_env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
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
        if extra_env:
            env.update(extra_env)
        return subprocess.run(
            ["python", str(MAIN_FILE), command, "--root", str(self.temp_dir)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=60,
            check=False,
            cwd=str(PROJECT_ROOT),
            env=env,
        )

    def test_bootstrap_creates_runtime_structure(self) -> None:
        result = self.run_cli("bootstrap")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.temp_dir / "runtime" / "logs" / "system").exists())
        self.assertTrue((self.temp_dir / "runtime" / "work" / "codex-input").exists())

    def test_probe_codex_writes_probe_log(self) -> None:
        result = self.run_cli("probe-codex")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = ast.literal_eval(result.stdout.strip())
        self.assertIn(payload["event"], {"probe", "probe_failed"})
        log_file = self.temp_dir / "runtime" / "logs" / "codex" / "codex_runner.jsonl"
        self.assertTrue(log_file.exists())
        log_text = log_file.read_text(encoding="utf-8")
        self.assertIn('"event"', log_text)

    def test_demo_run_reaches_awaiting_approval_and_generates_logs(self) -> None:
        result = self.run_cli("demo-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = ast.literal_eval(result.stdout.strip())
        self.assertEqual(payload["status"], GOLDEN_DEMO_RUN["status"])
        self.assertEqual(payload["approval_status"], GOLDEN_DEMO_RUN["approval_status"])

        expected_logs = [
            self.temp_dir / "runtime" / "logs" / "system" / "notion_store.jsonl",
            self.temp_dir / "runtime" / "logs" / "codex" / "codex_runner.jsonl",
            self.temp_dir / "runtime" / "logs" / "browser" / "browser_worker.jsonl",
            self.temp_dir / "runtime" / "logs" / "system" / "discord_approval.jsonl",
            self.temp_dir / "runtime" / "logs" / "system" / "orchestrator.jsonl",
        ]
        for path in expected_logs:
            self.assertTrue(path.exists(), f"missing log: {path}")

    def test_demo_run_codex_failure_is_quarantined(self) -> None:
        result = self.run_cli("demo-run", {"HARNESS_FAIL_CODEX": "1"})
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = ast.literal_eval(result.stdout.strip())
        self.assertEqual(payload["status"], "quarantined")
        self.assertEqual(payload["failed_stage"], "codex")
        notion_log = (self.temp_dir / "runtime" / "logs" / "system" / "notion_store.jsonl").read_text(encoding="utf-8")
        self.assertIn("save_failure", notion_log)

    def test_demo_run_browser_failure_is_quarantined(self) -> None:
        result = self.run_cli("demo-run", {"HARNESS_FAIL_BROWSER": "1"})
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = ast.literal_eval(result.stdout.strip())
        self.assertEqual(payload["status"], "quarantined")
        self.assertEqual(payload["failed_stage"], "browser")
        browser_log = (self.temp_dir / "runtime" / "logs" / "browser" / "browser_worker.jsonl").read_text(encoding="utf-8")
        self.assertIn("injected_failure", browser_log)

    def test_demo_run_discord_failure_is_quarantined(self) -> None:
        result = self.run_cli("demo-run", {"HARNESS_FAIL_DISCORD": "1"})
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = ast.literal_eval(result.stdout.strip())
        self.assertEqual(payload["status"], "quarantined")
        self.assertEqual(payload["failed_stage"], "discord")
        discord_log = (self.temp_dir / "runtime" / "logs" / "system" / "discord_approval.jsonl").read_text(encoding="utf-8")
        self.assertIn("injected_failure", discord_log)

    def test_probe_discord_writes_probe_log(self) -> None:
        result = self.run_cli("probe-discord")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = ast.literal_eval(result.stdout.strip())
        self.assertIn("configured", payload)
        discord_log = (self.temp_dir / "runtime" / "logs" / "system" / "discord_approval.jsonl").read_text(encoding="utf-8")
        self.assertIn("probe", discord_log)


if __name__ == "__main__":
    unittest.main()
