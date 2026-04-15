from __future__ import annotations

import hashlib
import html
import json
import re
from pathlib import Path
from typing import Any
from urllib import parse, request
from xml.etree import ElementTree

from youtube_transcript_api import YouTubeTranscriptApi

from .models import SourceItem, utcnow_iso
from .notion_store import NotionStore
from .settings import Settings


def _stable_source_id(source_url: str) -> str:
    digest = hashlib.sha1(source_url.encode("utf-8")).hexdigest()[:12]
    return f"youtube_{digest}"


def canonicalize_youtube_url(url: str) -> str:
    parsed = parse.urlparse(url)
    host = parsed.netloc.lower()
    path = parsed.path.rstrip("/")
    if "youtu.be" in host:
        return f"https://www.youtube.com/watch?v={path.lstrip('/')}"
    if path == "/watch":
        video_id = parse.parse_qs(parsed.query).get("v", [""])[0]
        return f"https://www.youtube.com/watch?v={video_id}" if video_id else url
    if path.startswith("/shorts/"):
        video_id = path.split("/shorts/", 1)[1].split("/")[0]
        return f"https://www.youtube.com/shorts/{video_id}"
    return parse.urlunparse((parsed.scheme or "https", parsed.netloc, path or "/", "", parsed.query, ""))


def fetch_text(url: str) -> str:
    req = request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "text/html,application/xhtml+xml"})
    with request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def extract_title(html_text: str) -> str:
    patterns = [
        r'<meta property="og:title" content="(.*?)">',
        r"<title>(.*?)</title>",
    ]
    for pattern in patterns:
        match = re.search(pattern, html_text, flags=re.IGNORECASE | re.DOTALL)
        if match:
            return re.sub(r"\s+", " ", html.unescape(match.group(1))).strip()
    return ""


def extract_description(html_text: str) -> str:
    patterns = [
        r'<meta name="description" content="(.*?)">',
        r'<meta property="og:description" content="(.*?)">',
    ]
    for pattern in patterns:
        match = re.search(pattern, html_text, flags=re.IGNORECASE | re.DOTALL)
        if match:
            return re.sub(r"\s+", " ", html.unescape(match.group(1))).strip()
    return ""


def extract_caption_tracks(html_text: str) -> list[dict[str, Any]]:
    match = re.search(r'"captionTracks":(\[.*?\])', html_text, flags=re.DOTALL)
    if not match:
        return []
    try:
        payload = json.loads(match.group(1))
    except json.JSONDecodeError:
        return []
    if isinstance(payload, list):
        return [track for track in payload if isinstance(track, dict)]
    return []


def choose_caption_track(tracks: list[dict[str, Any]]) -> dict[str, Any] | None:
    if not tracks:
        return None
    priorities = ("ko", "en")
    for language_code in priorities:
        for track in tracks:
            if str(track.get("languageCode", "")).lower().startswith(language_code):
                return track
    for track in tracks:
        if not track.get("kind"):
            return track
    return tracks[0]


def fetch_transcript_text(track_url: str) -> str:
    req = request.Request(track_url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/xml,text/xml"})
    with request.urlopen(req, timeout=30) as resp:
        payload = resp.read().decode("utf-8", errors="ignore")
    root = ElementTree.fromstring(payload)
    chunks: list[str] = []
    for node in root.findall(".//text"):
        text = "".join(node.itertext()).strip()
        if text:
            chunks.append(re.sub(r"\s+", " ", html.unescape(text)).strip())
    deduped: list[str] = []
    previous = ""
    for chunk in chunks:
        if chunk == previous:
            continue
        deduped.append(chunk)
        previous = chunk
    return "\n".join(deduped).strip()


def _video_id_from_url(url: str) -> str:
    canonical = canonicalize_youtube_url(url)
    parsed = parse.urlparse(canonical)
    if parsed.path == "/watch":
        return parse.parse_qs(parsed.query).get("v", [""])[0]
    if parsed.path.startswith("/shorts/"):
        return parsed.path.split("/shorts/", 1)[1].split("/")[0]
    return ""


def fetch_transcript_via_api(video_id: str, languages: list[str] | None = None) -> tuple[str, str]:
    transcript = YouTubeTranscriptApi().fetch(video_id, languages=languages or ["ko", "en"], preserve_formatting=False)
    chunks: list[str] = []
    for item in transcript:
        text = re.sub(r"\s+", " ", str(item.text)).strip()
        if text:
            chunks.append(text)
    deduped: list[str] = []
    previous = ""
    for chunk in chunks:
        if chunk == previous:
            continue
        deduped.append(chunk)
        previous = chunk
    language = getattr(transcript, "language_code", "") or ""
    return "\n".join(deduped).strip(), str(language)


class YouTubeTranscriptIngestService:
    def __init__(self, settings: Settings, notion: NotionStore) -> None:
        self.settings = settings
        self.notion = notion
        self.cache_root = settings.paths.cache / "youtube-transcripts"
        self.report_dir = self.cache_root / "reports"
        self.normalized_dir = self.cache_root / "normalized"
        self.raw_capture_dir = self.cache_root / "raw-capture"

    def ingest(
        self,
        source_url: str,
        *,
        author: str,
        topic_hint: list[str],
        platform_hint: list[str],
    ) -> dict[str, Any]:
        canonical_url = canonicalize_youtube_url(source_url)
        existing_source_id = self.notion.get_source_id_by_url(canonical_url)
        source_id = existing_source_id or _stable_source_id(canonical_url)
        if existing_source_id and self._existing_report_is_usable(source_id):
            return {"status": "skipped_duplicate", "source_id": existing_source_id, "source_url": canonical_url}

        html_text = fetch_text(canonical_url)
        title = extract_title(html_text) or canonical_url
        description = extract_description(html_text)
        video_id = _video_id_from_url(canonical_url)
        transcript = ""
        transcript_language = ""
        try:
            if not video_id:
                raise RuntimeError("missing_video_id")
            transcript, transcript_language = fetch_transcript_via_api(video_id, ["ko", "en"])
        except Exception:
            track = choose_caption_track(extract_caption_tracks(html_text))
            if not track or not str(track.get("baseUrl", "")).strip():
                raise RuntimeError(f"No usable YouTube caption track found for {canonical_url}")
            transcript = fetch_transcript_text(str(track["baseUrl"]))
            transcript_language = str(track.get("languageCode", ""))
        if len(transcript) < 200:
            raise RuntimeError(f"YouTube transcript too short for {canonical_url}")

        self.report_dir.mkdir(parents=True, exist_ok=True)
        self.normalized_dir.mkdir(parents=True, exist_ok=True)
        self.raw_capture_dir.mkdir(parents=True, exist_ok=True)

        combined_text = "\n\n".join(part for part in [title, description, transcript] if part).strip()
        report_json_path = self.report_dir / f"{source_id}.json"
        report_md_path = self.normalized_dir / f"{source_id}.md"
        raw_capture_path = self.raw_capture_dir / f"{source_id}.html"

        payload = {
            "source_id": source_id,
            "source_url": canonical_url,
            "title": title,
            "description": description,
            "track_language": transcript_language,
            "transcript_text": transcript,
            "combined_text": combined_text,
            "captured_via": "youtube_transcript_api",
            "captured_at": utcnow_iso(),
        }
        report_json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        report_md_path.write_text(combined_text, encoding="utf-8")
        raw_capture_path.write_text(html_text, encoding="utf-8")

        source = SourceItem(
            source_id=source_id,
            source_type="youtube_transcript",
            source_url=canonical_url,
            author=author,
            published_at="",
            language=transcript_language or "other",
            raw_excerpt=combined_text[:2000],
            topic_hint=topic_hint,
            platform_hint=platform_hint,
            collection_method="youtube_transcript",
            report_status="stored",
            report_json_path=str(report_json_path),
            report_md_path=str(report_md_path),
            raw_capture_path=str(raw_capture_path),
        )
        self.notion.save_source(source)
        self.notion.save_raw_event(
            "youtube_transcript_report_saved",
            {
                "source_id": source_id,
                "source_url": canonical_url,
                "report_json_path": str(report_json_path),
                "report_md_path": str(report_md_path),
                "raw_capture_path": str(raw_capture_path),
            },
        )
        return {
            "status": "stored",
            "source_id": source_id,
            "source_url": canonical_url,
            "report_json_path": str(report_json_path),
            "report_md_path": str(report_md_path),
            "raw_capture_path": str(raw_capture_path),
            "body_length": len(combined_text),
        }

    def _existing_report_is_usable(self, source_id: str) -> bool:
        report_json_path = self.report_dir / f"{source_id}.json"
        report_md_path = self.normalized_dir / f"{source_id}.md"
        if not report_json_path.exists() or not report_md_path.exists():
            return False
        try:
            payload = json.loads(report_json_path.read_text(encoding="utf-8-sig"))
        except (OSError, json.JSONDecodeError):
            return False
        combined_text = str(payload.get("combined_text", "")).strip()
        transcript_text = str(payload.get("transcript_text", "")).strip()
        return len(combined_text) >= 400 and len(transcript_text) >= 200
