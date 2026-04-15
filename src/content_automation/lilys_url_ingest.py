from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path
from typing import Any
from urllib import parse

from .chrome_cdp import ChromeCDPBrowser
from .lilys_reel_ingest import LilysReelIngestService
from .logging_utils import append_jsonl
from .models import SourceItem
from .notion_store import NotionStore
from .settings import Settings


def stable_source_id(prefix: str, source_url: str) -> str:
    digest = hashlib.sha1(source_url.encode("utf-8")).hexdigest()[:12]
    return f"{prefix}_{digest}"


class LilysUrlIngestService(LilysReelIngestService):
    def __init__(self, settings: Settings, notion: NotionStore) -> None:
        super().__init__(settings, notion)
        self.log_path = settings.paths.logs_browser / "lilys_url_ingest.jsonl"

    def ingest_url(
        self,
        source_url: str,
        *,
        source_type: str,
        author: str,
        topic_hint: list[str],
        platform_hint: list[str],
        collection_method: str,
    ) -> dict[str, Any]:
        canonical_url = self._canonicalize_source_url(source_url)
        browser: ChromeCDPBrowser | None = None
        opened_page: dict[str, Any] | None = None
        if self.settings.app_env != "test":
            browser = ChromeCDPBrowser(self.settings)
            browser.ensure_running()
            opened_page = browser.open_url(canonical_url)
            time.sleep(3)
        try:
            existing_source_id = self.notion.get_source_id_by_url(canonical_url)
            if existing_source_id:
                payload = {
                    "event": "duplicate_source_skipped",
                    "source_url": canonical_url,
                    "source_id": existing_source_id,
                }
                append_jsonl(self.log_path, payload)
                return {"status": "skipped_duplicate", "source_id": existing_source_id, "source_url": canonical_url}

            creds = self._load_credentials()
            source_id = stable_source_id(source_type, canonical_url)
            html = self._fetch_text(canonical_url)
            title = self._extract_title(html) or canonical_url

            append_jsonl(self.log_path, {"event": "digest_creation_started", "source_id": source_id, "source_url": canonical_url})
            digest_payload = self._create_digest_session(creds, canonical_url, title, html)
            digest_id = str(digest_payload["digestSession"]["sid"])
            digest_url = f"https://lilys.ai/digest/{digest_id}"
            self._poll_digest_ready(creds, digest_id)

            append_jsonl(self.log_path, {"event": "digest_ready", "source_id": source_id, "digest_url": digest_url})
            note_snapshot = self._fetch_note_from_browser_html(browser, digest_url)

            report_json_path = self.report_dir / f"{source_id}.json"
            report_md_path = self.raw_dir / f"{source_id}.md"
            raw_capture_path = self.raw_capture_dir / f"{source_id}.html"
            report_json_path.parent.mkdir(parents=True, exist_ok=True)
            report_md_path.parent.mkdir(parents=True, exist_ok=True)
            raw_capture_path.parent.mkdir(parents=True, exist_ok=True)

            stored_payload = {
                "source_id": source_id,
                "source_url": canonical_url,
                "digest_id": digest_id,
                "digest_url": digest_url,
                "note_id": note_snapshot.note_id,
                "note_title": note_snapshot.title,
                "note_text": note_snapshot.text,
                "raw_capture_html": note_snapshot.raw_text or note_snapshot.text,
                "body_length": note_snapshot.body_length,
                "captured_via": "browser_digest_html_selector",
                "source_type": source_type,
            }
            report_json_path.write_text(json.dumps(stored_payload, ensure_ascii=False, indent=2), encoding="utf-8")
            report_md_path.write_text(note_snapshot.text, encoding="utf-8")
            raw_capture_path.write_text(note_snapshot.raw_text or note_snapshot.text, encoding="utf-8")

            source = SourceItem(
                source_id=source_id,
                source_type=source_type,
                source_url=canonical_url,
                author=author,
                published_at="",
                language="other",
                raw_excerpt=note_snapshot.text[:2000],
                topic_hint=topic_hint,
                platform_hint=platform_hint,
                collection_method=collection_method,
                report_status="stored",
                digest_url=digest_url,
                report_json_path=str(report_json_path),
                report_md_path=str(report_md_path),
                raw_capture_path=str(raw_capture_path),
            )
            self.notion.save_source(source)
            self.notion.save_raw_event(
                "lilys_url_report_saved",
                {
                    "source_id": source_id,
                    "source_url": canonical_url,
                    "digest_url": digest_url,
                    "report_json_path": str(report_json_path),
                    "report_md_path": str(report_md_path),
                    "raw_capture_path": str(raw_capture_path),
                },
            )
            append_jsonl(
                self.log_path,
                {
                    "event": "lilys_url_ingested",
                    "source_id": source_id,
                    "source_url": canonical_url,
                    "digest_id": digest_id,
                    "digest_url": digest_url,
                    "report_json_path": str(report_json_path),
                    "report_md_path": str(report_md_path),
                    "raw_capture_path": str(raw_capture_path),
                    "body_length": note_snapshot.body_length,
                },
            )
            return {
                "status": "stored",
                "source_id": source_id,
                "source_url": canonical_url,
                "digest_id": digest_id,
                "digest_url": digest_url,
                "report_json_path": str(report_json_path),
                "report_md_path": str(report_md_path),
                "raw_capture_path": str(raw_capture_path),
                "body_length": note_snapshot.body_length,
            }
        finally:
            if browser is not None and opened_page is not None:
                browser.close_created_page(opened_page)
                append_jsonl(
                    self.log_path,
                    {
                        "event": "cleanup_complete",
                        "source_url": canonical_url,
                        "target_id": str(opened_page.get("id", "") or ""),
                    },
                )

    def _canonicalize_source_url(self, url: str) -> str:
        parsed = parse.urlparse(url)
        host = parsed.netloc.lower()
        path = parsed.path.rstrip("/")
        if "instagram.com" in host and "/reel/" in path:
            parts = [part for part in path.split("/") if part]
            reel_index = parts.index("reel")
            if reel_index + 1 < len(parts):
                return f"https://www.instagram.com/reel/{parts[reel_index + 1]}/"
        if "youtube.com" in host or "youtu.be" in host:
            if "youtu.be" in host:
                video_id = path.lstrip("/")
                return f"https://www.youtube.com/watch?v={video_id}"
            if path == "/watch":
                video_id = parse.parse_qs(parsed.query).get("v", [""])[0]
                if video_id:
                    return f"https://www.youtube.com/watch?v={video_id}"
            if path.startswith("/shorts/"):
                video_id = path.split("/shorts/", 1)[1].split("/")[0]
                return f"https://www.youtube.com/shorts/{video_id}"
        normalized = parse.urlunparse((parsed.scheme or "https", parsed.netloc, path or "/", "", parsed.query, ""))
        return normalized
