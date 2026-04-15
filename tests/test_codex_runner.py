from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = PROJECT_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from content_automation.codex_runner import CodexRunner, CodexTask  # noqa: E402
from content_automation.settings import load_settings  # noqa: E402


class CodexRunnerTests(unittest.TestCase):
    ENV_KEYS = [
        "CODEX_CLI_MODE",
        "CODEX_CLI_COMMAND",
        "CODEX_CLI_TIMEOUT_SECONDS",
    ]

    def setUp(self) -> None:
        self.temp_dir = Path(tempfile.mkdtemp(prefix="content_automation_codex_"))
        (self.temp_dir / "config").mkdir(parents=True, exist_ok=True)
        (self.temp_dir / "schemas").mkdir(parents=True, exist_ok=True)
        shutil.copy2(PROJECT_ROOT / "schemas" / "codex_task_result.schema.json", self.temp_dir / "schemas" / "codex_task_result.schema.json")
        self.original_env = {key: os.environ.get(key) for key in self.ENV_KEYS}
        for key in self.ENV_KEYS:
            os.environ.pop(key, None)

    def tearDown(self) -> None:
        for key in self.ENV_KEYS:
            os.environ.pop(key, None)
        for key, value in self.original_env.items():
            if value is not None:
                os.environ[key] = value
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _write_env(self, mode: str) -> None:
        (self.temp_dir / "config" / ".env").write_text(
            "\n".join(
                [
                    f"CODEX_CLI_MODE={mode}",
                    "CODEX_CLI_COMMAND=codex",
                    "CODEX_CLI_TIMEOUT_SECONDS=60",
                ]
            ),
            encoding="utf-8",
        )

    def _task(self) -> CodexTask:
        return CodexTask(
            job_id="job_test",
            content_id="content_test",
            step_name="compose_draft",
            prompt="Generate a first-pass draft.",
            payload={"content": {"headline": "headline", "cta": "cta"}},
        )

    def test_run_task_uses_stub_mode_by_default(self) -> None:
        self._write_env("stub")
        settings = load_settings(self.temp_dir)
        runner = CodexRunner(settings)
        result = runner.run_task(self._task())
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["result"]["mode"], "stub")

    def test_run_task_uses_exec_mode_and_parses_output(self) -> None:
        self._write_env("exec")
        settings = load_settings(self.temp_dir)
        runner = CodexRunner(settings)
        task = self._task()

        def fake_run(command, **kwargs):
            output_path = Path(command[command.index("--output-last-message") + 1])
            output_path.write_text(
                json.dumps(
                    {
                        "job_id": task.job_id,
                        "content_id": task.content_id,
                        "step_name": task.step_name,
                        "status": "success",
                        "result": {
                            "mode": "exec",
                            "summary": "Draft created.",
                            "headline": "refined headline",
                            "body_markdown": "body",
                            "cta": "cta",
                            "notes": [],
                        },
                        "warnings": [],
                        "error": None,
                    },
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )

            class Completed:
                returncode = 0
                stdout = ""
                stderr = ""

            return Completed()

        with patch("content_automation.codex_runner.subprocess.run", side_effect=fake_run) as mocked:
            result = runner.run_task(task)

        self.assertTrue(mocked.called)
        self.assertEqual(result["result"]["mode"], "exec")
        self.assertEqual(result["result"]["headline"], "refined headline")


if __name__ == "__main__":
    unittest.main()
