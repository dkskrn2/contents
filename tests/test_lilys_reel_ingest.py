from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

from content_automation.lilys_reel_ingest import LilysCredentials, LilysNoteSnapshot, LilysReelIngestService
from content_automation.notion_store import NotionStore
from content_automation.settings import load_settings


class LilysReelIngestTests(unittest.TestCase):
    def test_ingest_stores_real_note_text(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            settings = load_settings(root)
            notion = NotionStore(settings)
            service = LilysReelIngestService(settings, notion)
            long_note = ("요약\n실제 릴리스 노트 본문 " * 40).strip()

            browser_mock = MagicMock()
            with patch("content_automation.lilys_reel_ingest.ChromeCDPBrowser", return_value=browser_mock), patch.object(
                service, "_load_credentials", return_value=LilysCredentials("google", "token", "refresh", "1.3.0")
            ), patch.object(
                service,
                "_fetch_text",
                return_value="<html><head><title>Test Reel</title></head><body>content</body></html>",
            ), patch.object(
                service,
                "_create_digest_session",
                return_value={"digestSession": {"sid": 12345}},
            ), patch.object(
                service,
                "_poll_digest_ready",
                return_value={"digestSession": {"sid": 12345, "status": "completed"}},
            ), patch.object(
                service,
                "_fetch_note_from_browser_html",
                return_value=LilysNoteSnapshot(
                    digest_url="https://lilys.ai/digest/12345",
                    title="Lilys Note",
                    text=long_note,
                    body_length=len(long_note),
                    note_id="note_12345",
                ),
            ):
                result = service.ingest("https://www.instagram.com/reel/ABC123/")

            self.assertEqual(result["status"], "stored")
            report_json = Path(result["report_json_path"])
            report_md = Path(result["report_md_path"])
            self.assertTrue(report_json.exists())
            self.assertTrue(report_md.exists())
            payload = json.loads(report_json.read_text(encoding="utf-8"))
            self.assertEqual(payload["note_text"], long_note)
            self.assertEqual(payload["note_id"], "note_12345")
            self.assertEqual(report_md.read_text(encoding="utf-8"), long_note)

        self.assertEqual(notion.get_source_id_by_url("https://www.instagram.com/reel/ABC123/"), "ig_reel_ae04d2a15d82")

    def test_duplicate_url_is_skipped(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            settings = load_settings(root)
            notion = NotionStore(settings)
            service = LilysReelIngestService(settings, notion)
            long_note = ("요약\n중복 검사 테스트 본문 " * 40).strip()

            browser_mock = MagicMock()
            with patch("content_automation.lilys_reel_ingest.ChromeCDPBrowser", return_value=browser_mock), patch.object(
                service, "_load_credentials", return_value=LilysCredentials("google", "token", "refresh", "1.3.0")
            ), patch.object(
                service,
                "_fetch_text",
                return_value="<html><head><title>Test Reel</title></head><body>content</body></html>",
            ), patch.object(
                service,
                "_create_digest_session",
                return_value={"digestSession": {"sid": 22222}},
            ), patch.object(
                service,
                "_poll_digest_ready",
                return_value={"digestSession": {"sid": 22222, "status": "completed"}},
            ), patch.object(
                service,
                "_fetch_note_from_browser_html",
                return_value=LilysNoteSnapshot(
                    digest_url="https://lilys.ai/digest/22222",
                    title="Lilys Note",
                    text=long_note,
                    body_length=len(long_note),
                    note_id="note_22222",
                ),
            ):
                first = service.ingest("https://www.instagram.com/reel/XYZ987/")
                second = service.ingest("https://www.instagram.com/reel/XYZ987/")

            self.assertEqual(first["status"], "stored")
            self.assertEqual(second["status"], "skipped_duplicate")


if __name__ == "__main__":
    unittest.main()
