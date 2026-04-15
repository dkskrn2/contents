from __future__ import annotations

import hashlib
import json
import re
import time
from pathlib import Path
from typing import Any
from urllib import parse

from .chrome_cdp import ChromeCDPBrowser, ChromeCDPError
from .logging_utils import append_jsonl
from .models import SourceItem
from .notion_store import NotionStore
from .settings import Settings


def _stable_source_id(source_url: str) -> str:
    digest = hashlib.sha1(source_url.encode("utf-8")).hexdigest()[:12]
    return f"ig_post_{digest}"


class InstagramPostIngestService:
    def __init__(self, settings: Settings, notion: NotionStore) -> None:
        self.settings = settings
        self.notion = notion
        self.log_path = settings.paths.logs_browser / "instagram_post_ingest.jsonl"
        self.report_dir = settings.paths.cache / "instagram-posts" / "reports"
        self.normalized_dir = settings.paths.cache / "instagram-posts" / "normalized"
        self.raw_capture_dir = settings.paths.cache / "instagram-posts" / "raw-capture"

    def ingest(self, post_url: str) -> dict[str, Any]:
        canonical_url = self._canonicalize_instagram_post_url(post_url)
        existing_source_id = self.notion.get_source_id_by_url(canonical_url)
        if existing_source_id:
            append_jsonl(
                self.log_path,
                {"event": "duplicate_source_skipped", "source_url": canonical_url, "source_id": existing_source_id},
            )
            return {"status": "skipped_duplicate", "source_id": existing_source_id, "source_url": canonical_url}

        browser = ChromeCDPBrowser(self.settings)
        browser.ensure_running()
        tab = browser.open_tab(canonical_url)
        try:
            time.sleep(3)
            snapshot = tab.wait_for_text(min_length=80, timeout_seconds=90)
            payload = tab.evaluate(
                """
(() => {
  const article = document.querySelector("article");
  const articleText = article && article.innerText ? article.innerText.trim() : "";
  const title = document.title || "";
  const metaDescription = document.querySelector('meta[property="og:description"]')?.content || "";
  const ogImage = document.querySelector('meta[property="og:image"]')?.content || "";
  const bodyText = document.body ? document.body.innerText.trim() : "";
  const html = article ? article.outerHTML : document.documentElement.outerHTML;
  return {
    articleText,
    title,
    metaDescription,
    ogImage,
    bodyText,
    html,
  };
})()
"""
            )
        finally:
            tab.close()

        caption = self._normalize_text(
            payload.get("articleText", "") or payload.get("metaDescription", "") or snapshot.text or payload.get("bodyText", "")
        )
        if len(caption) < 50:
            raise ChromeCDPError(f"Instagram post {canonical_url} did not contain enough text to store")
        raw_html = str(payload.get("html", "") or "")
        title = str(payload.get("title", "") or "Instagram Post").strip()
        image_url = str(payload.get("ogImage", "") or "").strip()

        source_id = _stable_source_id(canonical_url)
        report_json_path = self.report_dir / f"{source_id}.json"
        report_md_path = self.normalized_dir / f"{source_id}.md"
        raw_capture_path = self.raw_capture_dir / f"{source_id}.html"
        report_json_path.parent.mkdir(parents=True, exist_ok=True)
        report_md_path.parent.mkdir(parents=True, exist_ok=True)
        raw_capture_path.parent.mkdir(parents=True, exist_ok=True)

        stored_payload = {
            "source_id": source_id,
            "source_url": canonical_url,
            "title": title,
            "note_text": caption,
            "image_url": image_url,
            "raw_capture_html": raw_html,
            "body_length": len(caption),
            "captured_via": "browser_article_dom",
        }
        report_json_path.write_text(json.dumps(stored_payload, ensure_ascii=False, indent=2), encoding="utf-8")
        report_md_path.write_text(caption, encoding="utf-8")
        raw_capture_path.write_text(raw_html, encoding="utf-8")

        source = SourceItem(
            source_id=source_id,
            source_type="social",
            source_url=canonical_url,
            author=self._extract_author_from_url(canonical_url),
            published_at="",
            language="other",
            raw_excerpt=caption[:2000],
            topic_hint=["instagram", "post"],
            platform_hint=["instagram", "threads", "linkedin", "website", "line"],
            collection_method="browser",
            report_status="stored",
            report_json_path=str(report_json_path),
            report_md_path=str(report_md_path),
            raw_capture_path=str(raw_capture_path),
        )
        self.notion.save_source(source)
        self.notion.save_raw_event(
            "instagram_post_report_saved",
            {
                "source_id": source_id,
                "source_url": canonical_url,
                "image_url": image_url,
                "report_json_path": str(report_json_path),
                "report_md_path": str(report_md_path),
                "raw_capture_path": str(raw_capture_path),
            },
        )
        append_jsonl(
            self.log_path,
            {
                "event": "instagram_post_ingested",
                "source_id": source_id,
                "source_url": canonical_url,
                "report_json_path": str(report_json_path),
                "report_md_path": str(report_md_path),
                "raw_capture_path": str(raw_capture_path),
                "body_length": len(caption),
            },
        )
        return {
            "status": "stored",
            "source_id": source_id,
            "source_url": canonical_url,
            "report_json_path": str(report_json_path),
            "report_md_path": str(report_md_path),
            "raw_capture_path": str(raw_capture_path),
            "body_length": len(caption),
        }

    def _canonicalize_instagram_post_url(self, url: str) -> str:
        parsed = parse.urlparse(url)
        path = parsed.path.rstrip("/")
        if "/p/" in path:
            parts = [part for part in path.split("/") if part]
            p_index = parts.index("p")
            if p_index + 1 < len(parts):
                return f"https://www.instagram.com/p/{parts[p_index + 1]}/"
        return f"{parsed.scheme}://{parsed.netloc}{path}/"

    def _extract_author_from_url(self, url: str) -> str:
        match = re.search(r"instagram\.com/([^/]+)/?$", url)
        if match:
            return f"@{match.group(1)}"
        return "@unknown"

    def _normalize_text(self, text: str) -> str:
        text = re.sub(r"[ \t]{2,}", " ", text or "")
        text = re.sub(r"\n{3,}", "\n\n", text)
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        deduped: list[str] = []
        prev = ""
        for line in lines:
            if line == prev:
                continue
            deduped.append(line)
            prev = line
        return "\n".join(deduped).strip()
