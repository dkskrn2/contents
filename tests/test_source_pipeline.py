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

from content_automation.codex_runner import CodexRunner  # noqa: E402
from content_automation.notion_store import NotionStore  # noqa: E402
from content_automation.paths import ensure_runtime_paths  # noqa: E402
from content_automation.pattern_extractor import PatternExtractorService  # noqa: E402
from content_automation.settings import load_settings  # noqa: E402
from content_automation.source_discovery import SourceDiscoveryService  # noqa: E402


class SourcePipelineTests(unittest.TestCase):
    ENV_KEYS = ["CODEX_CLI_MODE", "CODEX_CLI_COMMAND", "CODEX_CLI_TIMEOUT_SECONDS"]

    def setUp(self) -> None:
        self.temp_dir = Path(tempfile.mkdtemp(prefix="content_automation_source_"))
        (self.temp_dir / "config").mkdir(parents=True, exist_ok=True)
        self.source_fixture = PROJECT_ROOT / "tests" / "fixtures" / "source" / "sample_source.json"
        self.original_env = {key: os.environ.get(key) for key in self.ENV_KEYS}
        for key in self.ENV_KEYS:
            os.environ.pop(key, None)
        (self.temp_dir / "config" / ".env").write_text("CODEX_CLI_MODE=stub\n", encoding="utf-8")
        self.settings = load_settings(self.temp_dir)
        ensure_runtime_paths(self.settings.paths)

    def tearDown(self) -> None:
        for key in self.ENV_KEYS:
            os.environ.pop(key, None)
        for key, value in self.original_env.items():
            if value is not None:
                os.environ[key] = value
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def test_discover_sources_exports_and_logs(self) -> None:
        notion = NotionStore(self.settings)
        service = SourceDiscoveryService(self.settings, notion)
        result = service.discover(self.source_fixture)

        self.assertEqual(result["count"], 1)
        export_path = Path(result["export_path"])
        self.assertTrue(export_path.exists())
        payload = json.loads(export_path.read_text(encoding="utf-8"))
        self.assertEqual(payload["sources"][0]["source_id"], "src_demo_001")

        notion_log = (self.settings.paths.logs_system / "notion_store.jsonl").read_text(encoding="utf-8")
        self.assertIn("save_source_items", notion_log)

    def test_extract_patterns_from_discovered_sources(self) -> None:
        notion = NotionStore(self.settings)
        discovery = SourceDiscoveryService(self.settings, notion)
        discovery_result = discovery.discover(self.source_fixture)

        extractor = PatternExtractorService(self.settings, CodexRunner(self.settings))
        result = extractor.extract(Path(discovery_result["export_path"]))

        self.assertEqual(result["count"], 1)
        export_path = Path(result["export_path"])
        self.assertTrue(export_path.exists())
        payload = json.loads(export_path.read_text(encoding="utf-8"))
        signal = payload["signals"][0]
        self.assertEqual(signal["source_id"], "src_demo_001")
        self.assertIn("topic", signal)
        self.assertIn("channel_fit", signal)


if __name__ == "__main__":
    unittest.main()
