from __future__ import annotations

from dataclasses import dataclass
from typing import Any


def title_schema() -> dict[str, Any]:
    return {"title": {}}


def rich_text_schema() -> dict[str, Any]:
    return {"rich_text": {}}


def number_schema() -> dict[str, Any]:
    return {"number": {"format": "number"}}


def url_schema() -> dict[str, Any]:
    return {"url": {}}


def checkbox_schema() -> dict[str, Any]:
    return {"checkbox": {}}


def date_schema() -> dict[str, Any]:
    return {"date": {}}


def select_schema(options: list[str]) -> dict[str, Any]:
    return {
        "select": {
            "options": [{"name": option} for option in options],
        }
    }


def multi_select_schema(options: list[str]) -> dict[str, Any]:
    return {
        "multi_select": {
            "options": [{"name": option} for option in options],
        }
    }


@dataclass(frozen=True)
class NotionDataSourceDefinition:
    name: str
    env_key: str
    external_id_property: str
    title_property: str
    properties: dict[str, dict[str, Any]]


DEFINITIONS: dict[str, NotionDataSourceDefinition] = {
    "Source Items": NotionDataSourceDefinition(
        name="Source Items",
        env_key="NOTION_SOURCE_ITEMS_DATA_SOURCE_ID",
        external_id_property="source_id",
        title_property="Title",
        properties={
            "Title": title_schema(),
            "source_id": rich_text_schema(),
            "source_type": select_schema(["blog", "rss", "youtube", "manual", "social", "instagram_reel_lilys"]),
            "source_url": url_schema(),
            "author": rich_text_schema(),
            "published_at": date_schema(),
            "language": select_schema(["ko", "en", "other"]),
            "status": select_schema(["discovered", "analyzed", "rejected"]),
            "topic_hint": multi_select_schema(["automation", "content", "marketing", "branding"]),
            "platform_hint": multi_select_schema(["website", "linkedin", "threads", "instagram", "line"]),
            "raw_excerpt": rich_text_schema(),
            "collection_method": select_schema(["manual", "rss", "search", "browser", "api", "instagram_lilys"]),
            "report_status": select_schema(["none", "captured", "normalized", "stored", "failed"]),
            "digest_url": url_schema(),
            "report_json_path": rich_text_schema(),
            "report_md_path": rich_text_schema(),
            "raw_capture_path": rich_text_schema(),
            "ingested_at": date_schema(),
        },
    ),
    "Briefs": NotionDataSourceDefinition(
        name="Briefs",
        env_key="NOTION_BRIEFS_DATA_SOURCE_ID",
        external_id_property="brief_id",
        title_property="Title",
        properties={
            "Title": title_schema(),
            "brief_id": rich_text_schema(),
            "goal": select_schema(["lead", "reach", "save", "click"]),
            "audience": multi_select_schema(["operator", "marketer", "founder", "designer"]),
            "topic": rich_text_schema(),
            "angle": rich_text_schema(),
            "hook": rich_text_schema(),
            "core_message": rich_text_schema(),
            "cta": rich_text_schema(),
            "format_family": select_schema(["insight_post", "carousel", "short_text", "article"]),
            "channel_plan": multi_select_schema(["website", "linkedin", "threads", "instagram", "line"]),
            "score": number_schema(),
            "status": select_schema(["briefed", "queued", "dropped"]),
            "created_at": date_schema(),
        },
    ),
    "Content Items": NotionDataSourceDefinition(
        name="Content Items",
        env_key="NOTION_CONTENT_ITEMS_DATA_SOURCE_ID",
        external_id_property="content_id",
        title_property="Title",
        properties={
            "Title": title_schema(),
            "content_id": rich_text_schema(),
            "revision_number": number_schema(),
            "primary_channel": select_schema(["website", "linkedin", "threads", "instagram", "line"]),
            "channel_targets": multi_select_schema(["website", "linkedin", "threads", "instagram", "line"]),
            "status": select_schema(
                [
                    "drafted",
                    "rendered",
                    "awaiting_approval",
                    "revision_requested",
                    "approved",
                    "scheduled",
                    "partially_published",
                    "published",
                    "failed",
                    "quarantined",
                ]
            ),
            "approval_status": select_schema(["pending", "approved", "revision_requested", "rejected"]),
            "approval_message_id": rich_text_schema(),
            "approval_requested_at": date_schema(),
            "approved_at": date_schema(),
            "revision_reason": rich_text_schema(),
            "headline": rich_text_schema(),
            "summary": rich_text_schema(),
            "cta": rich_text_schema(),
            "format_family": select_schema(["insight_post", "carousel", "short_text", "article"]),
            "scheduled_for": date_schema(),
            "published_at": date_schema(),
            "quarantine_reason": rich_text_schema(),
            "created_at": date_schema(),
        },
    ),
    "Assets": NotionDataSourceDefinition(
        name="Assets",
        env_key="NOTION_ASSETS_DATA_SOURCE_ID",
        external_id_property="asset_id",
        title_property="Title",
        properties={
            "Title": title_schema(),
            "asset_id": rich_text_schema(),
            "content_id": rich_text_schema(),
            "asset_type": select_schema(["image", "video", "cover", "thumbnail"]),
            "provider": select_schema(["gemini", "nanobanana", "manual"]),
            "local_path": rich_text_schema(),
            "hosted_url": url_schema(),
            "mime_type": select_schema(["image/png", "image/jpeg", "video/mp4", "other"]),
            "checksum": rich_text_schema(),
            "provenance": rich_text_schema(),
            "variant": rich_text_schema(),
            "downloaded_at": date_schema(),
            "uploaded_at": date_schema(),
            "status": select_schema(["downloaded", "normalized", "hosted", "attached", "failed"]),
        },
    ),
    "Publish Attempts": NotionDataSourceDefinition(
        name="Publish Attempts",
        env_key="NOTION_PUBLISH_ATTEMPTS_DATA_SOURCE_ID",
        external_id_property="attempt_id",
        title_property="Title",
        properties={
            "Title": title_schema(),
            "attempt_id": rich_text_schema(),
            "content_id": rich_text_schema(),
            "channel": select_schema(["website", "linkedin", "threads", "instagram", "line"]),
            "publish_mode": select_schema(["dry_run", "scheduled", "auto", "harness"]),
            "status": select_schema(["queued", "publishing", "published", "failed", "quarantined", "stubbed"]),
            "attempt_number": number_schema(),
            "started_at": date_schema(),
            "finished_at": date_schema(),
            "external_post_id": rich_text_schema(),
            "response_summary": rich_text_schema(),
            "delivery_path": select_schema(["official_api", "browser_fallback"]),
        },
    ),
    "Failures": NotionDataSourceDefinition(
        name="Failures",
        env_key="NOTION_FAILURES_DATA_SOURCE_ID",
        external_id_property="failure_id",
        title_property="Title",
        properties={
            "Title": title_schema(),
            "failure_id": rich_text_schema(),
            "content_id": rich_text_schema(),
            "scope": select_schema(["codex", "browser", "discord", "publish", "system"]),
            "step_name": rich_text_schema(),
            "error_type": rich_text_schema(),
            "message": rich_text_schema(),
            "stderr_summary": rich_text_schema(),
            "selector_snapshot": rich_text_schema(),
            "retry_count": number_schema(),
            "occurred_at": date_schema(),
            "resolved": checkbox_schema(),
        },
    ),
    "Experiments": NotionDataSourceDefinition(
        name="Experiments",
        env_key="NOTION_EXPERIMENTS_DATA_SOURCE_ID",
        external_id_property="experiment_id",
        title_property="Title",
        properties={
            "Title": title_schema(),
            "experiment_id": rich_text_schema(),
            "variant_name": rich_text_schema(),
            "test_dimension": select_schema(["hook", "headline", "cta", "cover_text", "asset"]),
            "hypothesis": rich_text_schema(),
            "status": select_schema(["planned", "running", "won", "lost", "stopped"]),
            "winner": checkbox_schema(),
            "notes": rich_text_schema(),
        },
    ),
}


def title_value(text: str) -> dict[str, Any]:
    return {"title": [{"type": "text", "text": {"content": text[:2000]}}]}


def rich_text_value(text: str) -> dict[str, Any]:
    return {"rich_text": [{"type": "text", "text": {"content": text[:2000]}}]} if text else {"rich_text": []}


def select_value(value: str) -> dict[str, Any]:
    return {"select": {"name": value}} if value else {"select": None}


def multi_select_value(values: list[str]) -> dict[str, Any]:
    return {"multi_select": [{"name": value} for value in values]}


def date_value(value: str) -> dict[str, Any]:
    return {"date": {"start": value}} if value else {"date": None}


def number_value(value: int | float | None) -> dict[str, Any]:
    return {"number": value}


def checkbox_value(value: bool) -> dict[str, Any]:
    return {"checkbox": value}


def url_value(value: str) -> dict[str, Any]:
    return {"url": value or None}
