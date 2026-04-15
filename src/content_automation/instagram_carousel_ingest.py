from __future__ import annotations

import hashlib
import json
import os
import re
import time
from pathlib import Path
from typing import Any
from urllib import parse

from PIL import Image
import pytesseract

from .chrome_cdp import ChromeCDPBrowser, ChromeCDPError
from .logging_utils import append_jsonl
from .models import SourceItem
from .notion_store import NotionStore
from .settings import Settings


def _stable_source_id(source_url: str) -> str:
    digest = hashlib.sha1(source_url.encode("utf-8")).hexdigest()[:12]
    return f"ig_carousel_{digest}"


class InstagramCarouselIngestService:
    def __init__(self, settings: Settings, notion: NotionStore) -> None:
        self.settings = settings
        self.notion = notion
        self.log_path = settings.paths.logs_browser / "instagram_carousel_ingest.jsonl"
        self.report_dir = settings.paths.cache / "instagram-carousel" / "reports"
        self.normalized_dir = settings.paths.cache / "instagram-carousel" / "normalized"
        self.raw_capture_dir = settings.paths.cache / "instagram-carousel" / "raw-capture"
        self.slides_dir = settings.paths.cache / "instagram-carousel" / "slides"
        self.tessdata_dir = settings.paths.cache / "ocr" / "tessdata"
        self.tesseract_cmd = self._detect_tesseract_cmd()
        self.tesseract_lang = self._detect_tesseract_lang()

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
            time.sleep(4)
            snapshot = tab.wait_for_text(min_length=80, timeout_seconds=90)
            first_payload = self._read_carousel_state(tab)
            if not self._looks_like_carousel(first_payload):
                raise ChromeCDPError(f"Instagram post {canonical_url} does not look like a carousel")

            source_id = _stable_source_id(canonical_url)
            slide_paths: list[str] = []
            slide_states: list[dict[str, Any]] = []
            dom_slides = list(first_payload.get("dom_slides", []) or [])

            if dom_slides:
                shared_png = self._capture_best_screenshot(tab)
                shared_ocr_text = ""
                for index, slide in enumerate(dom_slides, start=1):
                    slide_path = self._write_slide_png(source_id, index, shared_png)
                    slide_paths.append(str(slide_path))
                    if index == 1:
                        shared_ocr_text = self._extract_ocr_text(slide_path)
                    slide_states.append(
                        {
                            "index": index,
                            "image_srcs": [slide.get("src", "")],
                            "image_alts": [slide.get("alt", "")],
                            "visible_text": slide.get("alt", "") or "",
                            "ocr_text": shared_ocr_text if index == 1 else "",
                            "screenshot_path": str(slide_path),
                        }
                    )
            else:
                seen_slide_keys: set[str] = set()
                max_slides = 10
                for index in range(1, max_slides + 1):
                    payload = self._read_carousel_state(tab)
                    slide_key = self._slide_key(payload)
                    if slide_key in seen_slide_keys:
                        break
                    seen_slide_keys.add(slide_key)

                    png_bytes = self._capture_best_screenshot(tab)
                    slide_path = self._write_slide_png(source_id, index, png_bytes)
                    slide_paths.append(str(slide_path))
                    ocr_text = self._extract_ocr_text(slide_path)
                    slide_states.append(
                        {
                            "index": index,
                            "image_srcs": payload.get("image_srcs", []),
                            "image_alts": payload.get("image_alts", []),
                            "visible_text": payload.get("visible_text", ""),
                            "ocr_text": ocr_text,
                            "screenshot_path": str(slide_path),
                        }
                    )

                    if not payload.get("has_next"):
                        break
                    clicked = tab.click_first_button_by_aria(["다음", "next"])
                    if not clicked:
                        break
                    self._wait_for_slide_change(tab, slide_key)

            article_html = str(first_payload.get("container_html", "") or "")
            caption = self._extract_caption(first_payload, snapshot.text)
            merged_text = self._build_merged_text(caption, slide_states)
            if len(merged_text) < 80:
                raise ChromeCDPError(f"Instagram carousel {canonical_url} did not contain enough text to store")

            self.report_dir.mkdir(parents=True, exist_ok=True)
            self.normalized_dir.mkdir(parents=True, exist_ok=True)
            self.raw_capture_dir.mkdir(parents=True, exist_ok=True)
            report_json_path = self.report_dir / f"{source_id}.json"
            report_md_path = self.normalized_dir / f"{source_id}.md"
            raw_capture_path = self.raw_capture_dir / f"{source_id}.html"

            stored_payload = {
                "source_id": source_id,
                "source_url": canonical_url,
                "title": first_payload.get("title", "") or "Instagram Carousel",
                "note_text": merged_text,
                "slide_count": len(slide_states),
                "slides": slide_states,
                "raw_capture_html": article_html,
                "body_length": len(merged_text),
                "captured_via": "browser_carousel_dom",
            }
            report_json_path.write_text(json.dumps(stored_payload, ensure_ascii=False, indent=2), encoding="utf-8")
            report_md_path.write_text(merged_text, encoding="utf-8")
            raw_capture_path.write_text(article_html, encoding="utf-8")

            source = SourceItem(
                source_id=source_id,
                source_type="instagram_carousel",
                source_url=canonical_url,
                author=self._extract_author_from_payload(first_payload, canonical_url),
                published_at="",
                language="other",
                raw_excerpt=merged_text[:1800],
                topic_hint=["instagram", "carousel"],
                platform_hint=["instagram", "threads", "linkedin", "website", "line"],
                collection_method="browser_carousel",
                report_status="stored",
                report_json_path=str(report_json_path),
                report_md_path=str(report_md_path),
                raw_capture_path=str(raw_capture_path),
            )
            self.notion.save_source(source)
            self.notion.save_raw_event(
                "instagram_carousel_report_saved",
                {
                    "source_id": source_id,
                    "source_url": canonical_url,
                    "report_json_path": str(report_json_path),
                    "report_md_path": str(report_md_path),
                    "raw_capture_path": str(raw_capture_path),
                    "slide_paths": slide_paths,
                },
            )
            append_jsonl(
                self.log_path,
                {
                    "event": "instagram_carousel_ingested",
                    "source_id": source_id,
                    "source_url": canonical_url,
                    "slide_count": len(slide_states),
                    "report_json_path": str(report_json_path),
                    "report_md_path": str(report_md_path),
                    "raw_capture_path": str(raw_capture_path),
                },
            )
            return {
                "status": "stored",
                "source_id": source_id,
                "source_url": canonical_url,
                "slide_count": len(slide_states),
                "report_json_path": str(report_json_path),
                "report_md_path": str(report_md_path),
                "raw_capture_path": str(raw_capture_path),
                "body_length": len(merged_text),
            }
        finally:
            tab.close()

    def _read_carousel_state(self, tab) -> dict[str, Any]:
        return tab.evaluate(
            """
(() => {
  const container =
    document.querySelector('article') ||
    document.querySelector('[role="main"]') ||
    document.querySelector('main') ||
    document.querySelector('section');
  const title = document.title || '';
  const articleText = container && container.innerText ? container.innerText.trim() : '';
  const bodyText = document.body ? document.body.innerText.trim() : '';
  const metaDescription = document.querySelector('meta[property="og:description"]')?.content || '';
  const trackList = Array.from((container || document).querySelectorAll('ul')).find((list) => list.querySelectorAll('li img').length >= 2);
  const trackImages = trackList ? Array.from(trackList.querySelectorAll('li img')) : [];
  const images = trackImages.length
    ? trackImages.map((img) => ({
        src: img.src || '',
        alt: img.alt || '',
      }))
    : Array.from(document.querySelectorAll('main img, [role="main"] img, article img, section img'))
        .map((img) => ({
          src: img.src || '',
          alt: img.alt || '',
          width: img.clientWidth || 0,
          height: img.clientHeight || 0,
        }))
        .filter((img) => img.src);
  const visibleImages = images.slice(0, 10);
  const buttons = Array.from(document.querySelectorAll('button')).map((btn) => ({
    aria: btn.getAttribute('aria-label') || '',
    text: btn.innerText || '',
  }));
  const hasNext = buttons.some((btn) => {
    const aria = (btn.aria || '').toLowerCase();
    const text = (btn.text || '').toLowerCase();
    return aria.includes('다음') || aria.includes('next') || text.includes('다음') || text.includes('next');
  });
  const domSlides = visibleImages.map((img, index) => ({
    index: index + 1,
    src: img.src,
    alt: img.alt || '',
  }));
  return {
    title,
    article_text: articleText,
    body_text: bodyText,
    meta_description: metaDescription,
    container_html: container ? container.outerHTML : '',
    image_srcs: visibleImages.map((img) => img.src),
    image_alts: visibleImages.map((img) => img.alt),
    dom_slides: domSlides,
    visible_text: articleText || bodyText,
    has_next: hasNext,
  };
})()
"""
        )

    def _looks_like_carousel(self, payload: dict[str, Any]) -> bool:
        dom_slides = payload.get("dom_slides", []) or []
        image_srcs = payload.get("image_srcs", []) or []
        return bool(payload.get("has_next")) or len(image_srcs) > 1 or len(dom_slides) > 1

    def _capture_best_screenshot(self, tab) -> bytes:
        metrics = tab.evaluate(
            """
(() => {
  const candidates = Array.from(document.querySelectorAll('main img, [role="main"] img, article img, section img'))
    .map((img) => {
      const rect = img.getBoundingClientRect();
      return {
        x: rect.left,
        y: rect.top,
        width: rect.width,
        height: rect.height,
        area: rect.width * rect.height,
      };
    })
    .filter((item) => item.width > 250 && item.height > 250)
    .sort((a, b) => b.area - a.area);
  return candidates[0] || null;
})()
"""
        )
        if metrics:
            result = tab._call(
                "Page.captureScreenshot",
                {
                    "format": "png",
                    "clip": {
                        "x": float(max(0, metrics["x"])),
                        "y": float(max(0, metrics["y"])),
                        "width": float(max(1, metrics["width"])),
                        "height": float(max(1, metrics["height"])),
                        "scale": 1,
                    },
                },
            )
            data = result.get("data", "")
            if data:
                import base64

                return base64.b64decode(data)
        for selector in ("main", '[role="main"]', "article", "section"):
            try:
                return tab.capture_selector_screenshot(selector)
            except Exception:
                continue
        raise ChromeCDPError("Could not capture screenshot for carousel content")

    def _slide_key(self, payload: dict[str, Any]) -> str:
        image_srcs = payload.get("image_srcs", []) or []
        if image_srcs:
            return "|".join(image_srcs[:2])
        text = str(payload.get("visible_text", "") or "").strip()
        return text[:200]

    def _wait_for_slide_change(self, tab, previous_key: str) -> None:
        deadline = time.time() + 10
        while time.time() < deadline:
            payload = self._read_carousel_state(tab)
            if self._slide_key(payload) != previous_key:
                return
            time.sleep(1)

    def _write_slide_png(self, source_id: str, index: int, png_bytes: bytes) -> Path:
        slide_dir = self.slides_dir / source_id
        slide_dir.mkdir(parents=True, exist_ok=True)
        path = slide_dir / f"slide_{index:02d}.png"
        path.write_bytes(png_bytes)
        return path

    def _build_merged_text(self, caption: str, slides: list[dict[str, Any]]) -> str:
        parts: list[str] = []
        if caption:
            parts.append(caption)
        for slide in slides:
            slide_lines: list[str] = []
            for alt in slide.get("image_alts", []):
                alt_text = self._normalize_text(str(alt))
                if alt_text:
                    slide_lines.append(alt_text)
            ocr_text = self._normalize_text(str(slide.get("ocr_text", "")))
            if ocr_text:
                slide_lines.append(ocr_text)
            visible_text = self._normalize_text(str(slide.get("visible_text", "")))
            if visible_text:
                slide_lines.append(visible_text)
            if slide_lines:
                deduped_slide_lines = self._dedupe_lines(slide_lines)
                parts.append(f"[Slide {slide['index']}]\n" + "\n".join(deduped_slide_lines))
        merged = "\n\n".join(part for part in parts if part).strip()
        return "\n".join(self._dedupe_lines(merged.splitlines())).strip()

    def _extract_caption(self, payload: dict[str, Any], fallback_text: str) -> str:
        meta_description = str(payload.get("meta_description", "") or "").strip()
        if meta_description:
            quoted = re.search(r':\s*"(?P<caption>.*)"\s*\.?\s*$', meta_description, flags=re.S)
            if quoted:
                return self._normalize_text(quoted.group("caption"))
            return self._normalize_text(meta_description)

        article_text = str(payload.get("article_text", "") or "")
        if article_text:
            lines = [line.strip() for line in article_text.splitlines() if line.strip()]
            stop_markers = (
                "좋아요",
                "답글 달기",
                "번역 보기",
                "댓글",
                "게시물 더 보기",
                "likes",
                "comments",
                "Reply",
                "View translations",
            )
            trimmed: list[str] = []
            for line in lines:
                if any(marker in line for marker in stop_markers):
                    break
                trimmed.append(line)
            if trimmed:
                return self._normalize_text("\n".join(trimmed))

        return self._normalize_text(fallback_text)

    def _dedupe_lines(self, lines: list[str]) -> list[str]:
        deduped: list[str] = []
        seen: set[str] = set()
        for line in lines:
            clean = line.strip()
            if not clean:
                continue
            if clean in seen:
                continue
            seen.add(clean)
            deduped.append(clean)
        return deduped

    def _normalize_text(self, text: str) -> str:
        text = re.sub(r"[ \t]{2,}", " ", text or "")
        text = re.sub(r"\n{3,}", "\n\n", text)
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        return "\n".join(self._dedupe_lines(lines)).strip()

    def _detect_tesseract_cmd(self) -> str:
        candidates = [
            Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe"),
            Path(r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"),
        ]
        for candidate in candidates:
            if candidate.exists():
                return str(candidate)
        return "tesseract"

    def _detect_tesseract_lang(self) -> str:
        if (self.tessdata_dir / "kor.traineddata").exists():
            return "eng+kor"
        return "eng"

    def _extract_ocr_text(self, image_path: Path) -> str:
        try:
            pytesseract.pytesseract.tesseract_cmd = self.tesseract_cmd
            os.environ["TESSDATA_PREFIX"] = str(self.tessdata_dir)
            config = "--psm 6"
            with Image.open(image_path) as image:
                processed = image.convert("L")
                processed = processed.resize((processed.width * 2, processed.height * 2))
                text = pytesseract.image_to_string(processed, lang=self.tesseract_lang, config=config)
            return self._normalize_text(text)
        except Exception as exc:
            append_jsonl(
                self.log_path,
                {
                    "event": "instagram_carousel_ocr_failed",
                    "image_path": str(image_path),
                    "error": repr(exc),
                },
            )
            return ""

    def _canonicalize_instagram_post_url(self, url: str) -> str:
        parsed = parse.urlparse(url)
        path = parsed.path.rstrip("/")
        if "/p/" in path:
            parts = [part for part in path.split("/") if part]
            p_index = parts.index("p")
            if p_index + 1 < len(parts):
                return f"https://www.instagram.com/p/{parts[p_index + 1]}/"
        return f"{parsed.scheme}://{parsed.netloc}{path}/"

    def _extract_author_from_payload(self, payload: dict[str, Any], canonical_url: str) -> str:
        text = str(payload.get("article_text", "") or payload.get("body_text", ""))
        first_line = text.splitlines()[0].strip() if text.splitlines() else ""
        if first_line and " " not in first_line and first_line != "Instagram":
            return f"@{first_line}"
        return "@unknown"
