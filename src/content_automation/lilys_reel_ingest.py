from __future__ import annotations

import hashlib
import html
import json
import re
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib import error, parse, request

from .chrome_cdp import ChromeCDPBrowser, ChromeCDPError
from .logging_utils import append_jsonl
from .models import SourceItem
from .notion_store import NotionStore
from .settings import Settings


def _stable_source_id(source_url: str) -> str:
    digest = hashlib.sha1(source_url.encode("utf-8")).hexdigest()[:12]
    return f"ig_reel_{digest}"


@dataclass
class LilysCredentials:
    provider: str
    access_token: str
    refresh_token: str
    extension_version: str


@dataclass
class LilysNoteSnapshot:
    digest_url: str
    title: str
    text: str
    body_length: int
    raw_text: str = ""
    note_id: str = ""


class LilysReelIngestService:
    def __init__(self, settings: Settings, notion: NotionStore) -> None:
        self.settings = settings
        self.notion = notion
        self.log_path = settings.paths.logs_browser / "lilys_reel_ingest.jsonl"
        self.report_dir = settings.paths.cache / "lilys" / "reports"
        self.raw_dir = settings.paths.cache / "lilys" / "normalized"
        self.raw_capture_dir = settings.paths.cache / "lilys" / "raw-capture"
        self.extension_root = (
            settings.chrome_user_data_dir
            / settings.chrome_profile_directory_name
            / "Extensions"
            / "ooipofofnficlkcfhfncjiccaoceaodh"
        )
        self.extension_storage = (
            settings.chrome_user_data_dir
            / settings.chrome_profile_directory_name
            / "Local Extension Settings"
            / "ooipofofnficlkcfhfncjiccaoceaodh"
        )

    def ingest(self, reel_url: str) -> dict[str, Any]:
        canonical_url = self._canonicalize_instagram_reel_url(reel_url)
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
            source_id = _stable_source_id(canonical_url)
            html = self._fetch_text(canonical_url)
            title = self._extract_title(html) or "Instagram Reel"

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
            }
            report_json_path.write_text(json.dumps(stored_payload, ensure_ascii=False, indent=2), encoding="utf-8")
            report_md_path.write_text(note_snapshot.text, encoding="utf-8")
            raw_capture_path.write_text(note_snapshot.raw_text or note_snapshot.text, encoding="utf-8")

            source = SourceItem(
                source_id=source_id,
                source_type="instagram_reel_lilys",
                source_url=canonical_url,
                author=self._extract_author_from_url(reel_url),
                published_at="",
                language="other",
                raw_excerpt=note_snapshot.text[:2000],
                topic_hint=["instagram", "reel", "lilys"],
                platform_hint=["instagram", "threads", "linkedin", "website", "line"],
                collection_method="instagram_lilys",
                report_status="stored",
                digest_url=digest_url,
                report_json_path=str(report_json_path),
                report_md_path=str(report_md_path),
                raw_capture_path=str(raw_capture_path),
            )
            self.notion.save_source(source)
            self.notion.save_raw_event(
                "lilys_reel_report_saved",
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
                    "event": "lilys_reel_ingested",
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

    def _canonicalize_instagram_reel_url(self, url: str) -> str:
        parsed = parse.urlparse(url)
        path = parsed.path.rstrip("/")
        if "/reel/" in path:
            parts = [part for part in path.split("/") if part]
            reel_index = parts.index("reel")
            if reel_index + 1 < len(parts):
                return f"https://www.instagram.com/reel/{parts[reel_index + 1]}/"
        return f"{parsed.scheme}://{parsed.netloc}{path}/"

    def _extract_author_from_url(self, url: str) -> str:
        parsed = parse.urlparse(url)
        parts = [part for part in parsed.path.split("/") if part]
        if parts and parts[0] != "reel":
            return f"@{parts[0]}"
        return "@unknown"

    def _load_credentials(self) -> LilysCredentials:
        version_dirs = sorted(self.extension_root.iterdir(), key=lambda p: p.name, reverse=True)
        manifest = json.loads((version_dirs[0] / "manifest.json").read_text(encoding="utf-8"))
        extension_version = manifest.get("version", "")
        combined = []
        for path in sorted(self.extension_storage.glob("*.log")):
            try:
                combined.append(path.read_bytes().decode("latin-1", errors="ignore"))
            except OSError:
                continue
        blob = "\n".join(combined)
        token_matches = self._extract_leveldb_string_values(blob, "accessToken")
        refresh_matches = self._extract_leveldb_string_values(blob, "refreshToken")
        provider_matches = self._extract_leveldb_string_values(blob, "provider")
        if not token_matches:
            raise RuntimeError("Lilys access token not found in extension storage")
        provider = provider_matches[-1] if provider_matches else "google"
        refresh_token = refresh_matches[-1] if refresh_matches else ""
        return LilysCredentials(
            provider=provider,
            access_token=token_matches[-1],
            refresh_token=refresh_token,
            extension_version=extension_version,
        )

    def _extract_leveldb_string_values(self, blob: str, key: str) -> list[str]:
        values: list[str] = []
        start = 0
        while True:
            index = blob.find(key, start)
            if index == -1:
                break
            quote_start = blob.find('"', index + len(key))
            if quote_start == -1:
                break
            quote_end = blob.find('"', quote_start + 1)
            if quote_end == -1:
                break
            value = blob[quote_start + 1 : quote_end].strip()
            if value:
                values.append(value)
            start = quote_end + 1
        values.sort(key=len)
        return values

    def _fetch_text(self, url: str) -> str:
        req = request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "text/html"})
        with request.urlopen(req, timeout=30) as resp:
            return resp.read().decode("utf-8", errors="ignore")

    def _extract_title(self, html: str) -> str:
        match = re.search(r"<title>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)
        if not match:
            return ""
        return re.sub(r"\s+", " ", match.group(1)).strip()

    def _request_json(self, req: request.Request) -> dict[str, Any]:
        try:
            with request.urlopen(req, timeout=30) as resp:
                raw = resp.read().decode("utf-8")
                return json.loads(raw) if raw else {}
        except error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="ignore")
            raise RuntimeError(f"HTTP {exc.code} for {req.full_url}: {body}") from exc

    def _create_digest_session(self, creds: LilysCredentials, reel_url: str, title: str, html: str) -> dict[str, Any]:
        body = {
            "url": reel_url,
            "title": title,
            "provider": creds.provider,
            "collectionId": None,
            "html": html,
            "usageAmount": 1,
            "shouldStartImmediately": True,
            "sourceType": "webPage",
        }
        req = request.Request(
            "https://api.lilys.ai/backend/lazy-digest-session",
            method="POST",
            data=json.dumps(body, ensure_ascii=False).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {creds.access_token}",
                "Lilys-Provider": creds.provider,
                "X-Extension-Version": creds.extension_version,
                "User-Agent": "Mozilla/5.0",
                "Accept": "application/json",
            },
        )
        try:
            return self._request_json(req)
        except RuntimeError as exc:
            if "invalid_token" not in str(exc) or not creds.refresh_token:
                raise
            refreshed_access_token = self._refresh_access_token(creds)
            creds.access_token = refreshed_access_token
            req = request.Request(
                "https://api.lilys.ai/backend/lazy-digest-session",
                method="POST",
                data=json.dumps(body, ensure_ascii=False).encode("utf-8"),
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {refreshed_access_token}",
                    "Lilys-Provider": creds.provider,
                    "X-Extension-Version": creds.extension_version,
                    "User-Agent": "Mozilla/5.0",
                    "Accept": "application/json",
                },
            )
            return self._request_json(req)

    def _refresh_access_token(self, creds: LilysCredentials) -> str:
        auth_path = "/auth/google-access-token" if creds.provider in {"google", "email"} else "/auth/naver-access-token"
        req = request.Request(
            f"https://api.lilys.ai/backend{auth_path}",
            method="POST",
            data=json.dumps({"refreshToken": creds.refresh_token}, ensure_ascii=False).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "User-Agent": "Mozilla/5.0",
                "Accept": "application/json",
            },
        )
        payload = self._request_json(req)
        access_token = str(payload.get("access_token", "")).strip()
        if not access_token:
            raise RuntimeError("Lilys token refresh succeeded but access_token was missing")
        return access_token

    def _poll_digest_ready(self, creds: LilysCredentials, digest_id: str) -> dict[str, Any]:
        url = f"https://api.lilys.ai/backend/digest-session/{digest_id}?password="
        last_payload: dict[str, Any] = {}
        for _ in range(30):
            req = request.Request(
                url,
                method="GET",
                headers={
                    "Authorization": f"Bearer {creds.access_token}",
                    "Lilys-Provider": creds.provider,
                    "X-Extension-Version": creds.extension_version,
                    "User-Agent": "Mozilla/5.0",
                    "Accept": "application/json",
                },
            )
            try:
                last_payload = self._request_json(req)
            except RuntimeError as exc:
                if "unauthorized" not in str(exc).lower() and "invalid_token" not in str(exc).lower():
                    raise
                if not creds.refresh_token:
                    raise
                creds.access_token = self._refresh_access_token(creds)
                req = request.Request(
                    url,
                    method="GET",
                    headers={
                        "Authorization": f"Bearer {creds.access_token}",
                        "Lilys-Provider": creds.provider,
                        "X-Extension-Version": creds.extension_version,
                        "User-Agent": "Mozilla/5.0",
                        "Accept": "application/json",
                    },
                )
                last_payload = self._request_json(req)
            serialized = json.dumps(last_payload, ensure_ascii=False)
            if '"status":"completed"' in serialized or '"state":"completed"' in serialized:
                return last_payload
            time.sleep(2)
        return last_payload

    def _fetch_note_from_api(self, creds: LilysCredentials, digest_id: str, digest_url: str) -> LilysNoteSnapshot:
        note_meta = self._poll_note_metadata(creds, digest_id)
        note_id = str(note_meta.get("noteId", "")).strip()
        if not note_id:
            raise RuntimeError(f"Lilys note metadata for digest {digest_id} did not contain noteId")
        note_payload = self._get_note(creds, digest_id, note_id)
        title = str(note_payload.get("title", "") or note_meta.get("title", "") or "Lilys Note").strip()
        raw_html = str(note_payload.get("htmlContent", "") or "")
        cleaned_text = self._normalize_note_html(raw_html)
        if not cleaned_text:
            raw_text_fallback = str(note_payload.get("textContent", "") or note_payload.get("content", "") or "")
            cleaned_text = self._normalize_note_text(raw_text_fallback)
        if not cleaned_text:
            raise RuntimeError(f"Lilys note body for digest {digest_id} was empty after normalization")
        return LilysNoteSnapshot(
            digest_url=digest_url,
            title=title,
            text=cleaned_text,
            body_length=len(cleaned_text),
            raw_text=raw_html or cleaned_text,
            note_id=note_id,
        )

    def _poll_note_metadata(self, creds: LilysCredentials, digest_id: str) -> dict[str, Any]:
        for _ in range(30):
            metadata = self._get_notes_metadata(creds, digest_id)
            notes = metadata.get("notes") or []
            if notes:
                return notes[0]
            time.sleep(2)
        raise RuntimeError(f"Lilys note metadata did not become available for digest {digest_id}")

    def _get_notes_metadata(self, creds: LilysCredentials, digest_id: str) -> dict[str, Any]:
        req = request.Request(
            f"https://wp8tovrz8a.execute-api.ap-northeast-2.amazonaws.com/release/v3/note/{digest_id}/metadata?provider={parse.quote(creds.provider)}&whisper=false&password=",
            method="GET",
            headers={
                "Authorization": f"Bearer {creds.access_token}",
                "Lilys-Provider": creds.provider,
                "User-Agent": "Mozilla/5.0",
                "Accept": "application/json",
            },
        )
        try:
            return self._request_json(req)
        except RuntimeError as exc:
            if "unauthorized" not in str(exc).lower() and "invalid_token" not in str(exc).lower():
                raise
            if not creds.refresh_token:
                raise
            creds.access_token = self._refresh_access_token(creds)
            req = request.Request(
                f"https://wp8tovrz8a.execute-api.ap-northeast-2.amazonaws.com/release/v3/note/{digest_id}/metadata?provider={parse.quote(creds.provider)}&whisper=false&password=",
                method="GET",
                headers={
                    "Authorization": f"Bearer {creds.access_token}",
                    "Lilys-Provider": creds.provider,
                    "User-Agent": "Mozilla/5.0",
                    "Accept": "application/json",
                },
            )
            return self._request_json(req)

    def _get_note(self, creds: LilysCredentials, digest_id: str, note_id: str) -> dict[str, Any]:
        req = request.Request(
            f"https://wp8tovrz8a.execute-api.ap-northeast-2.amazonaws.com/release/v3/note/{digest_id}/{note_id}?provider={parse.quote(creds.provider)}&whisper=false&password=",
            method="GET",
            headers={
                "Authorization": f"Bearer {creds.access_token}",
                "Lilys-Provider": creds.provider,
                "User-Agent": "Mozilla/5.0",
                "Accept": "application/json",
            },
        )
        payload = self._request_json(req)
        if payload.get("isLargeResponse") and payload.get("dataUrl"):
            large_req = request.Request(
                str(payload["dataUrl"]),
                method="GET",
                headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"},
            )
            large_payload = self._request_json(large_req)
            return dict(large_payload.get("note") or {})
        return dict(payload.get("note") or {})

    def _fetch_note_from_browser_html(
        self,
        browser: ChromeCDPBrowser | None,
        digest_url: str,
    ) -> LilysNoteSnapshot:
        if browser is None:
            raise RuntimeError("Browser-backed Lilys note fetch requires a Chrome browser instance")
        tab = browser.open_tab(digest_url)
        try:
            snapshot = tab.wait_for_selector_content(
                ".flex.flex-col.flex-1.overflow-y-auto",
                min_text_length=200,
                timeout_seconds=300,
            )
        finally:
            tab.close()
        cleaned_text = self._normalize_note_html(snapshot.html)
        if not cleaned_text:
            cleaned_text = self._normalize_note_text(snapshot.text)
        if not cleaned_text:
            raise ChromeCDPError(f"Lilys digest page {digest_url} did not contain usable note text")
        html_lower = snapshot.html.lower()
        if (
            len(cleaned_text.strip()) < 200
            or "bg-red-50" in html_lower
            or 'alt="warning"' in html_lower
        ):
            raise ChromeCDPError(f"Lilys digest page {digest_url} ended in warning/empty state")
        title = snapshot.title.strip() or "Lilys Note"
        note_id = digest_url.rstrip("/").split("/")[-1]
        return LilysNoteSnapshot(
            digest_url=digest_url,
            title=title,
            text=cleaned_text,
            body_length=len(cleaned_text),
            raw_text=snapshot.html,
            note_id=note_id,
        )

    def _looks_like_search_results(self, text: str) -> bool:
        lowered = text.lower()
        return "these are results for javascript:document.body.innertext" in lowered or "search instead for" in lowered

    def _normalize_note_text(self, text: str) -> str:
        lines = [line.strip() for line in text.splitlines()]
        noise_exact = {
            "logo",
            "lilysTextLogo",
            "새로 추가하기",
            "home",
            "홈",
            "NOW",
            "subscription",
            "내 구독",
            "myknowledge",
            "내 지식",
            "result",
            "기본 컬렉션",
            "questionIcon도움말 / 커뮤니티",
            "dropdownArrow",
            "download다운로드",
            "setting",
            "고급모델",
            "업그레이드",
            "무료",
            "Instagram",
            "open",
        }
        cleaned = [
            line
            for line in lines
            if line
            and line not in noise_exact
            and not line.startswith("Skip to main content")
            and not line.startswith("Accessibility")
        ]
        summary_start = 0
        for index, line in enumerate(cleaned):
            if line in {"요약", "Summary"}:
                summary_start = index
                break
        summary_lines = cleaned[summary_start:]

        footer_markers = {
            "thumbs up",
            "thumbs down",
            "regenerate note",
            "Save to Notion",
            "Share",
            "Download",
            "copy",
            "일반모델",
        }
        transient_ui_markers = {"확장", "커스텀", "공유"}
        trimmed: list[str] = []
        for line in summary_lines:
            if line in transient_ui_markers:
                continue
            if line in footer_markers:
                break
            trimmed.append(line)

        deduped: list[str] = []
        seen_long_lines: set[str] = set()
        previous = ""
        for line in trimmed:
            if line == previous:
                continue
            if len(line) >= 80 and line in seen_long_lines:
                continue
            deduped.append(line)
            previous = line
            if len(line) >= 80:
                seen_long_lines.add(line)

        return "\n".join(deduped).strip()

    def _normalize_note_html(self, raw_html: str) -> str:
        text = html.unescape(raw_html)
        text = re.sub(r"<br\\s*/?>", "\n", text, flags=re.IGNORECASE)
        text = re.sub(r"</(p|div|li|ul|ol|h1|h2|h3|h4|h5|h6|section)>", "\n", text, flags=re.IGNORECASE)
        text = re.sub(r"<[^>]+>", "", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return self._normalize_note_text(text)
