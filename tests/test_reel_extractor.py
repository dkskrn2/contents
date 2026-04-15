from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from content_automation.reel_extractor import ReelExtractionJob, ReelExtractor
from content_automation.settings import load_settings


class ReelExtractorTests(unittest.TestCase):
    def test_extract_stub_writes_contract_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            settings = load_settings(root)
            extractor = ReelExtractor(settings)
            result = extractor.extract(
                ReelExtractionJob(
                    source_id="src_reel_001",
                    source_url="https://www.instagram.com/reel/example/",
                    caption_text="Short caption fallback",
                    language="ko",
                )
            )
            self.assertEqual(result["status"], "partial")
            self.assertTrue(Path(result["export_path"]).exists())


if __name__ == "__main__":
    unittest.main()
