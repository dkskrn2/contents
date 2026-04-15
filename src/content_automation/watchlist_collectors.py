from __future__ import annotations

import hashlib
import html
import json
import re
import time
from pathlib import Path
from typing import Any
from urllib import error, parse, request

from .chrome_cdp import ChromeCDPBrowser, ChromeCDPError
from .instagram_carousel_ingest import InstagramCarouselIngestService
from .instagram_post_ingest import InstagramPostIngestService
from .lilys_reel_ingest import LilysReelIngestService
from .logging_utils import append_jsonl, write_json
from .models import SourceItem, utcnow_iso
from .notion_store import NotionStore
from .settings import Settings
from .watchlist_loader import WatcherProfile, WatchlistLoader
from .youtube_transcript_ingest import YouTubeTranscriptIngestService


def extract_youtube_video_urls(html_text: str, channel_url: str, *, limit: int = 3) -> list[str]:
    matches = re.findall(r'\"url\":\"(?:\\\/|/)?watch\?v=([A-Za-z0-9_-]{11}[^"]*)\"', html_text)
    if not matches:
        matches = re.findall(r'href=\"(?:\\\/|/)?watch\?v=([A-Za-z0-9_-]{11}[^"]*)\"', html_text)
    results: list[str] = []
    seen: set[str] = set()
    for match in matches:
        video_id = html.unescape(match).replace("\\u0026", "&")
        path = "/watch?v=" + video_id
        video_url = parse.urljoin("https://www.youtube.com", path)
        canonical = _canonical_youtube_url(video_url)
        if canonical in seen:
            continue
        seen.add(canonical)
        results.append(canonical)
        if len(results) >= limit:
            break
    return results


def extract_candidate_links(html_text: str, base_url: str, *, limit: int = 5) -> list[str]:
    parsed_base = parse.urlparse(base_url)
    hrefs = re.findall(r'href=[\"\']([^\"\']+)[\"\']', html_text, flags=re.IGNORECASE)
    results: list[str] = []
    seen: set[str] = set()
    preferred_keywords = (
        "/blog/",
        "/article",
        "/articles/",
        "/resources/",
        "/marketing/",
        "/content/",
        "/branding/",
        "/post/",
    )
    candidates: list[str] = []
    for href in hrefs:
        if href.startswith("#") or href.startswith("javascript:") or href.startswith("mailto:"):
            continue
        absolute = parse.urljoin(base_url, html.unescape(href))
        parsed = parse.urlparse(absolute)
        if parsed.netloc != parsed_base.netloc:
            continue
        clean = parse.urlunparse((parsed.scheme, parsed.netloc, parsed.path.rstrip("/") or "/", "", parsed.query, ""))
        if clean in seen or clean == base_url.rstrip("/"):
            continue
        seen.add(clean)
        candidates.append(clean)
    ranked = sorted(
        candidates,
        key=lambda item: (
            0 if any(keyword in item.lower() for keyword in preferred_keywords) else 1,
            len(item),
        ),
    )
    for item in ranked[:limit]:
        results.append(item)
    return results


def extract_instagram_content_urls(
    hrefs: list[str],
    *,
    profile_handle: str,
    mode: str,
    limit: int = 1,
) -> list[str]:
    normalized_handle = profile_handle.lstrip("@").strip().lower()
    if mode == "reel":
        content_segment = "reel"
    else:
        content_segment = "p"

    results: list[str] = []
    seen: set[str] = set()
    for href in hrefs:
        parsed = parse.urlparse(href)
        if parsed.netloc.lower() != "www.instagram.com":
            continue
        parts = [part for part in parsed.path.split("/") if part]
        if len(parts) < 2:
            continue

        handle = ""
        shortcode = ""
        if parts[0] == content_segment and len(parts) >= 2:
            shortcode = parts[1]
        elif len(parts) >= 3 and parts[1] == content_segment:
            handle = parts[0].lower()
            shortcode = parts[2]
        else:
            continue

        if handle and handle != normalized_handle:
            continue
        if not re.fullmatch(r"[A-Za-z0-9_-]+", shortcode):
            continue

        canonical = f"https://www.instagram.com/{content_segment}/{shortcode}/"
        if canonical in seen:
            continue
        seen.add(canonical)
        results.append(canonical)
        if len(results) >= limit:
            break
    return results


def extract_main_text(html_text: str) -> tuple[str, str]:
    title_match = re.search(r"<title>(.*?)</title>", html_text, flags=re.IGNORECASE | re.DOTALL)
    title = re.sub(r"\s+", " ", html.unescape(title_match.group(1))).strip() if title_match else ""
    text = re.sub(r"(?is)<script.*?</script>", " ", html_text)
    text = re.sub(r"(?is)<style.*?</style>", " ", text)
    text = re.sub(r"(?i)<br\s*/?>", "\n", text)
    text = re.sub(r"(?i)</(p|div|li|section|article|main|h1|h2|h3|h4|h5|h6)>", "\n", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"[ \t]{2,}", " ", text)
    cleaned = "\n".join(line.strip() for line in text.splitlines() if line.strip())
    return title, cleaned.strip()


def _canonical_youtube_url(url: str) -> str:
    parsed = parse.urlparse(url)
    if parsed.netloc == "youtu.be":
        return f"https://www.youtube.com/watch?v={parsed.path.lstrip('/')}"
    if parsed.path == "/watch":
        video_id = parse.parse_qs(parsed.query).get("v", [""])[0]
        return f"https://www.youtube.com/watch?v={video_id}" if video_id else url
    return parse.urlunparse((parsed.scheme or "https", parsed.netloc, parsed.path.rstrip("/") or "/", "", parsed.query, ""))


def make_ad_hoc_watcher_profile(
    *,
    watcher_id: str,
    channel: str,
    source_url: str,
    handle: str,
    display_name: str | None = None,
    topic_tags: list[str] | None = None,
) -> WatcherProfile:
    return WatcherProfile(
        watcher_id=watcher_id,
        channel=channel,
        handle=handle,
        display_name=display_name or handle.lstrip("@") or watcher_id,
        tier="ad_hoc",
        source_url=source_url,
        selection_reason="direct ad-hoc collector input",
        topic_tags=topic_tags or [channel],
        collection_strategy={"method": "direct_input"},
        authority={"followers": None, "subscribers": None, "authority_score": None, "rank_source": "direct_input"},
        engagement={"engagement_rate": None, "avg_likes": None, "avg_comments": None, "engagement_score": None},
        activity={"last_ranked_at": utcnow_iso()[:10], "posting_window_days": 30, "activity_score": None},
        notes="Generated from direct collector input.",
    )


class TextWatchlistCollectorService:
    def __init__(self, settings: Settings, notion: NotionStore) -> None:
        self.settings = settings
        self.notion = notion
        self.loader = WatchlistLoader(settings)
        self.log_path = settings.paths.logs_system / "text_watchlist_collector.jsonl"
        self.cache_root = settings.paths.cache / "text-sources"

    def collect(self, input_path: Path, *, channel: str, max_links_per_watcher: int = 3) -> dict[str, Any]:
        profiles = self.loader.load(input_path, channel=channel)
        return self.collect_profiles(profiles, channel=channel, max_links_per_watcher=max_links_per_watcher)

    def collect_profiles(self, profiles: list[WatcherProfile], *, channel: str, max_links_per_watcher: int = 3) -> dict[str, Any]:
        discovered: list[dict[str, Any]] = []
        seen_urls: set[str] = set()
        for profile in profiles:
            target_urls = [profile.source_url]
            if channel == "website":
                try:
                    seed_html = self._fetch_html(profile.source_url)
                    links = extract_candidate_links(seed_html, profile.source_url, limit=max_links_per_watcher)
                    if links:
                        target_urls = links
                except Exception as exc:
                    append_jsonl(self.log_path, {"event": "seed_fetch_failed", "watcher_id": profile.watcher_id, "error": str(exc)})
            for target_url in target_urls:
                if target_url in seen_urls:
                    append_jsonl(
                        self.log_path,
                        {"event": "duplicate_url_skipped", "watcher_id": profile.watcher_id, "source_url": target_url},
                    )
                    continue
                seen_urls.add(target_url)
                try:
                    payload = self._fetch_text_payload(target_url)
                except Exception as exc:
                    append_jsonl(
                        self.log_path,
                        {"event": "source_fetch_skipped", "watcher_id": profile.watcher_id, "source_url": target_url, "error": str(exc)},
                    )
                    continue
                source = self._build_source(profile, channel, target_url, payload)
                self._write_local_artifacts(source, payload, channel)
                self.notion.save_source(source)
                discovered.append(source.to_dict())
                append_jsonl(self.log_path, {"event": "text_source_collected", "watcher_id": profile.watcher_id, "source_url": target_url})
        export_path = self.settings.paths.exports / f"collected_{channel}_sources.json"
        write_json(export_path, {"count": len(discovered), "channel": channel, "sources": discovered})
        return {"count": len(discovered), "channel": channel, "export_path": str(export_path)}

    def collect_from_url(self, source_url: str, *, channel: str, max_links_per_watcher: int = 1) -> dict[str, Any]:
        parsed = parse.urlparse(source_url)
        handle = parsed.netloc or "@unknown"
        profile = make_ad_hoc_watcher_profile(
            watcher_id=f"{channel}_direct",
            channel=channel,
            source_url=source_url,
            handle=handle,
            display_name=handle,
            topic_tags=[channel],
        )
        return self.collect_profiles([profile], channel=channel, max_links_per_watcher=max_links_per_watcher)

    def _fetch_html(self, url: str) -> str:
        req = request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "text/html"})
        with request.urlopen(req, timeout=30) as resp:
            return resp.read().decode("utf-8", errors="ignore")

    def _fetch_text_payload(self, url: str) -> dict[str, str]:
        try:
            html_text = self._fetch_html(url)
            title, text = extract_main_text(html_text)
            if len(text) < 400 or self._looks_blocked(text):
                raise RuntimeError("insufficient_text_or_blocked")
            return {"title": title, "text": text, "html": html_text, "collection_method": "api"}
        except (error.HTTPError, error.URLError, RuntimeError) as exc:
            if self.settings.app_env == "test":
                raise
            try:
                browser = ChromeCDPBrowser(self.settings)
                browser.ensure_running()
                tab = browser.open_tab(url)
                try:
                    snapshot = tab.wait_for_text(min_length=300, timeout_seconds=60)
                finally:
                    tab.close()
                return {
                    "title": snapshot.title,
                    "text": snapshot.text,
                    "html": "",
                    "collection_method": "browser",
                }
            except ChromeCDPError as browser_exc:
                raise RuntimeError(f"browser_fallback_failed after {exc}: {browser_exc}") from browser_exc

    def _looks_blocked(self, text: str) -> bool:
        lowered = text.lower()
        return any(marker in lowered for marker in ("access denied", "enable javascript", "captcha", "robot"))

    def _build_source(self, profile: WatcherProfile, channel: str, source_url: str, payload: dict[str, str]) -> SourceItem:
        source_id = f"{channel}_{hashlib.sha1(source_url.encode('utf-8')).hexdigest()[:12]}"
        source_type = "blog" if channel == "website" else "social"
        return SourceItem(
            source_id=source_id,
            source_type=source_type,
            source_url=source_url,
            author=profile.handle,
            published_at="",
            language="other",
            raw_excerpt=payload["text"][:2000],
            topic_hint=profile.topic_tags[:5],
            platform_hint=["website", "linkedin", "threads", "instagram", "line"],
            collection_method=payload["collection_method"],
            report_status="stored",
            report_json_path=str(self.cache_root / channel / f"{source_id}.json"),
            report_md_path=str(self.cache_root / channel / f"{source_id}.md"),
            raw_capture_path=str(self.cache_root / channel / f"{source_id}.html"),
            ingested_at=utcnow_iso(),
        )

    def _write_local_artifacts(self, source: SourceItem, payload: dict[str, str], channel: str) -> None:
        channel_root = self.cache_root / channel
        channel_root.mkdir(parents=True, exist_ok=True)
        json_path = channel_root / f"{source.source_id}.json"
        md_path = channel_root / f"{source.source_id}.md"
        html_path = channel_root / f"{source.source_id}.html"
        json_path.write_text(
            json.dumps(
                {
                    "source_id": source.source_id,
                    "source_url": source.source_url,
                    "title": payload["title"],
                    "text": payload["text"],
                    "collection_method": payload["collection_method"],
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
        md_path.write_text(payload["text"], encoding="utf-8")
        if payload["html"]:
            html_path.write_text(payload["html"], encoding="utf-8")


class YouTubeWatchlistCollectorService:
    def __init__(self, settings: Settings, notion: NotionStore) -> None:
        self.settings = settings
        self.notion = notion
        self.loader = WatchlistLoader(settings)
        self.log_path = settings.paths.logs_system / "youtube_watchlist_collector.jsonl"
        self.transcript = YouTubeTranscriptIngestService(settings, notion)

    def collect(self, input_path: Path, *, max_videos_per_watcher: int = 1) -> dict[str, Any]:
        profiles = self.loader.load(input_path, channel="youtube")
        return self.collect_profiles(profiles, max_videos_per_watcher=max_videos_per_watcher)

    def collect_profiles(self, profiles: list[WatcherProfile], *, max_videos_per_watcher: int = 1) -> dict[str, Any]:
        ingested: list[dict[str, Any]] = []
        for profile in profiles:
            channel_page = profile.source_url.rstrip("/") + "/videos"
            try:
                req = request.Request(channel_page, headers={"User-Agent": "Mozilla/5.0", "Accept": "text/html"})
                with request.urlopen(req, timeout=30) as resp:
                    html_text = resp.read().decode("utf-8", errors="ignore")
            except Exception as exc:
                append_jsonl(self.log_path, {"event": "channel_fetch_skipped", "watcher_id": profile.watcher_id, "error": str(exc)})
                continue
            video_urls = extract_youtube_video_urls(html_text, channel_page, limit=max_videos_per_watcher)
            for video_url in video_urls:
                try:
                    result = self.transcript.ingest(
                        video_url,
                        author=profile.handle,
                        topic_hint=profile.topic_tags[:5],
                        platform_hint=["website", "linkedin", "threads", "instagram", "line"],
                    )
                except Exception as exc:
                    append_jsonl(
                        self.log_path,
                        {
                            "event": "youtube_video_ingest_failed",
                            "watcher_id": profile.watcher_id,
                            "source_url": video_url,
                            "error": str(exc),
                        },
                    )
                    continue
                ingested.append(result)
                append_jsonl(
                    self.log_path,
                    {
                        "event": "youtube_video_ingested",
                        "watcher_id": profile.watcher_id,
                        "source_url": video_url,
                        "collection_method": "youtube_transcript",
                    },
                )
        export_path = self.settings.paths.exports / "collected_youtube_sources.json"
        write_json(export_path, {"count": len(ingested), "channel": "youtube", "sources": ingested})
        return {"count": len(ingested), "channel": "youtube", "export_path": str(export_path)}

    def collect_from_channel_url(self, source_url: str, *, max_videos_per_watcher: int = 1) -> dict[str, Any]:
        parsed = parse.urlparse(source_url)
        path = parsed.path.strip("/")
        handle = f"@{path.split('/')[0]}" if path else "@unknown"
        profile = make_ad_hoc_watcher_profile(
            watcher_id="youtube_direct",
            channel="youtube",
            source_url=source_url,
            handle=handle,
            display_name=handle,
            topic_tags=["youtube"],
        )
        return self.collect_profiles([profile], max_videos_per_watcher=max_videos_per_watcher)


class InstagramWatchlistCollectorService:
    def __init__(self, settings: Settings, notion: NotionStore) -> None:
        self.settings = settings
        self.notion = notion
        self.loader = WatchlistLoader(settings)
        self.log_path = settings.paths.logs_system / "instagram_watchlist_collector.jsonl"
        self.reels = LilysReelIngestService(settings, notion)
        self.carousels = InstagramCarouselIngestService(settings, notion)
        self.posts = InstagramPostIngestService(settings, notion)

    def collect(self, input_path: Path, *, max_reels_per_watcher: int = 1, max_posts_per_watcher: int = 1) -> dict[str, Any]:
        profiles = self.loader.load(input_path, channel="instagram")
        return self.collect_profiles(profiles, max_reels_per_watcher=max_reels_per_watcher, max_posts_per_watcher=max_posts_per_watcher)

    def collect_profiles(
        self,
        profiles: list[WatcherProfile],
        *,
        max_reels_per_watcher: int = 1,
        max_posts_per_watcher: int = 1,
    ) -> dict[str, Any]:
        browser = ChromeCDPBrowser(self.settings)
        browser.ensure_running()
        collected: list[dict[str, Any]] = []
        seen_urls: set[str] = set()
        for profile in profiles:
            if "instagram.com" not in profile.source_url:
                append_jsonl(
                    self.log_path,
                    {"event": "watcher_skipped_non_instagram", "watcher_id": profile.watcher_id, "source_url": profile.source_url},
                )
                continue
            profile_root = self._profile_root(profile.source_url)
            profile_handle = self._profile_handle(profile_root)
            targets = [
                (profile_root, "post", max_posts_per_watcher),
                (profile_root.rstrip("/") + "/reels/", "reel", max_reels_per_watcher),
            ]
            for target_url, mode, limit in targets:
                try:
                    urls = self._collect_instagram_urls(
                        browser,
                        target_url,
                        profile_handle=profile_handle,
                        mode=mode,
                        limit=limit,
                    )
                except Exception as exc:
                    append_jsonl(
                        self.log_path,
                        {"event": "watcher_scan_failed", "watcher_id": profile.watcher_id, "target_url": target_url, "error": str(exc)},
                    )
                    continue
                for url in urls:
                    if url in seen_urls:
                        continue
                    seen_urls.add(url)
                    try:
                        if mode == "reel":
                            result = self.reels.ingest(url)
                        else:
                            try:
                                result = self.carousels.ingest(url)
                            except Exception as carousel_exc:
                                append_jsonl(
                                    self.log_path,
                                    {
                                        "event": "instagram_post_fallback_to_single",
                                        "watcher_id": profile.watcher_id,
                                        "source_url": url,
                                        "error": str(carousel_exc),
                                    },
                                )
                                result = self.posts.ingest(url)
                    except Exception as exc:
                        append_jsonl(
                            self.log_path,
                            {"event": "instagram_source_ingest_failed", "watcher_id": profile.watcher_id, "source_url": url, "error": str(exc)},
                        )
                        continue
                    if result.get("status") != "stored":
                        append_jsonl(
                            self.log_path,
                            {
                                "event": "instagram_source_skipped",
                                "watcher_id": profile.watcher_id,
                                "source_url": url,
                                "mode": mode,
                                "status": result.get("status", "unknown"),
                            },
                        )
                        continue
                    collected.append(result)
                    append_jsonl(
                        self.log_path,
                        {"event": "instagram_source_ingested", "watcher_id": profile.watcher_id, "source_url": url, "mode": mode},
                    )
        export_path = self.settings.paths.exports / "collected_instagram_sources.json"
        write_json(export_path, {"count": len(collected), "channel": "instagram", "sources": collected})
        return {"count": len(collected), "channel": "instagram", "export_path": str(export_path)}

    def collect_from_profile_url(
        self,
        source_url: str,
        *,
        max_reels_per_watcher: int = 1,
        max_posts_per_watcher: int = 1,
    ) -> dict[str, Any]:
        profile_root = self._profile_root(source_url)
        handle = self._profile_handle(profile_root)
        profile = make_ad_hoc_watcher_profile(
            watcher_id="instagram_direct",
            channel="instagram",
            source_url=profile_root,
            handle=f"@{handle}" if handle else "@unknown",
            display_name=handle or "instagram",
            topic_tags=["instagram"],
        )
        return self.collect_profiles([profile], max_reels_per_watcher=max_reels_per_watcher, max_posts_per_watcher=max_posts_per_watcher)

    def _profile_root(self, url: str) -> str:
        parsed = parse.urlparse(url)
        parts = [part for part in parsed.path.split("/") if part]
        if not parts:
            return url.rstrip("/")
        return f"https://www.instagram.com/{parts[0]}/"

    def _profile_handle(self, profile_root: str) -> str:
        parsed = parse.urlparse(profile_root)
        parts = [part for part in parsed.path.split("/") if part]
        return parts[0] if parts else ""

    def _collect_instagram_urls(
        self,
        browser: ChromeCDPBrowser,
        url: str,
        *,
        profile_handle: str,
        mode: str,
        limit: int,
    ) -> list[str]:
        tab = browser.open_tab(url)
        try:
            time.sleep(4)
            snapshot = tab.wait_for_text(min_length=40, timeout_seconds=60)
            data = tab.evaluate(
                """
(() => {
  const hrefs = Array.from(document.querySelectorAll('a[href]'))
    .map((node) => node.href)
    .filter(Boolean);
  return {
    hrefs,
    title: document.title || "",
    bodyText: document.body ? document.body.innerText : "",
  };
})()
"""
            )
        finally:
            tab.close()
        hrefs = [str(item) for item in data.get("hrefs", [])]
        results = extract_instagram_content_urls(hrefs, profile_handle=profile_handle, mode=mode, limit=limit)
        if not results:
            raise ChromeCDPError(
                f"No Instagram {mode} URLs found on {url} for handle={profile_handle!r} (title={snapshot.title!r})"
            )
        return results
