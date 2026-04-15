from __future__ import annotations

import unittest

from content_automation.youtube_transcript_ingest import (
    choose_caption_track,
    extract_caption_tracks,
    fetch_transcript_text,
)


class YouTubeTranscriptParsingTests(unittest.TestCase):
    def test_extract_caption_tracks(self) -> None:
        html_text = """
        <html><body>
        "captionTracks":[
          {"baseUrl":"https://www.youtube.com/api/timedtext?v=abc\\u0026lang=en","languageCode":"en"},
          {"baseUrl":"https://www.youtube.com/api/timedtext?v=abc\\u0026lang=ko","languageCode":"ko"}
        ]
        </body></html>
        """
        tracks = extract_caption_tracks(html_text)
        self.assertEqual(2, len(tracks))
        self.assertEqual("https://www.youtube.com/api/timedtext?v=abc&lang=en", tracks[0]["baseUrl"])

    def test_choose_caption_track_prefers_korean_then_english(self) -> None:
        tracks = [
            {"baseUrl": "https://example.com/de", "languageCode": "de"},
            {"baseUrl": "https://example.com/en", "languageCode": "en"},
            {"baseUrl": "https://example.com/ko", "languageCode": "ko"},
        ]
        chosen = choose_caption_track(tracks)
        self.assertIsNotNone(chosen)
        self.assertEqual("ko", chosen["languageCode"])

    def test_fetch_transcript_text_parses_xml(self) -> None:
        from unittest.mock import patch

        xml_payload = """<transcript>
          <text start="0" dur="1.2">Hello &amp; welcome</text>
          <text start="1.2" dur="1.1">Hello &amp; welcome</text>
          <text start="2.3" dur="1.0">This is a test.</text>
        </transcript>"""

        class _Resp:
            def __enter__(self):
                return self

            def __exit__(self, exc_type, exc, tb):
                return False

            def read(self):
                return xml_payload.encode("utf-8")

        with patch("content_automation.youtube_transcript_ingest.request.urlopen", return_value=_Resp()):
            transcript = fetch_transcript_text("https://example.com/timedtext")
        self.assertEqual("Hello & welcome\nThis is a test.", transcript)


if __name__ == "__main__":
    unittest.main()
