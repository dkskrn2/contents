from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .brief_generator import BriefGeneratorService
from .codex_runner import CodexRunner
from .draft_composer import DraftComposerService
from .discord_gate import DiscordApprovalGate
from .logging_utils import append_jsonl, write_json
from .models import ApprovalStatus, Channel, ContentItem, ContentStatus, SourceItem
from .notion_store import NotionStore
from .pattern_extractor import PatternExtractorService
from .settings import Settings


class SourcePipelineService:
    def __init__(self, settings: Settings, notion: NotionStore, codex: CodexRunner) -> None:
        self.settings = settings
        self.notion = notion
        self.codex = codex
        self.patterns = PatternExtractorService(settings, codex)
        self.briefs = BriefGeneratorService(settings, codex, notion)
        self.drafts = DraftComposerService(settings, codex, notion)
        self.discord = DiscordApprovalGate(settings)
        self.log_path = settings.paths.logs_codex / "source_pipeline.jsonl"

    def run_from_report(self, report_path: Path) -> dict[str, Any]:
        source = self._load_source_from_report(report_path)
        source_export_path = self.settings.paths.work_codex_input / f"{source.source_id}_source_pipeline_source.json"
        write_json(source_export_path, {"count": 1, "sources": [source.to_dict()]})

        pattern_result = self.patterns.extract(source_export_path)
        pattern_export_path = Path(pattern_result["export_path"])

        brief_result = self.briefs.generate(pattern_export_path)
        brief_export_path = Path(brief_result["export_path"])

        draft_result = self.drafts.compose(brief_export_path)
        draft_export_path = Path(draft_result["export_path"])
        approval_runs = self._dispatch_approval_requests(draft_export_path)

        result = {
            "status": "ok",
            "source_id": source.source_id,
            "source_url": source.source_url,
            "source_export_path": str(source_export_path),
            "pattern_export_path": str(pattern_export_path),
            "brief_export_path": str(brief_export_path),
            "draft_export_path": str(draft_export_path),
            "brief_ids": brief_result.get("brief_ids", []),
            "content_ids": draft_result.get("content_ids", []),
            "approval_runs": approval_runs,
        }
        append_jsonl(self.log_path, {"event": "source_pipeline_completed", **result})
        return result

    def _dispatch_approval_requests(self, draft_export_path: Path) -> list[dict[str, Any]]:
        payload = json.loads(draft_export_path.read_text(encoding="utf-8-sig"))
        draft_items = payload.get("drafts", [])
        approval_runs: list[dict[str, Any]] = []
        for item in draft_items:
            content_payload = item.get("content", {})
            content = self._content_from_payload(content_payload)
            content.status = ContentStatus.AWAITING_APPROVAL
            content.approval_status = ApprovalStatus.PENDING
            notion_saved = True
            notion_error = ""
            try:
                self.notion.save_content(content)
            except Exception as exc:
                notion_saved = False
                notion_error = str(exc)
            delivered = False
            approval_error = ""
            try:
                approval = self.discord.send_approval_request(content)
                delivered = True
                approval_payload = approval.__dict__
            except Exception as exc:
                approval_error = str(exc)
                approval_payload = {}
            approval_run = {
                "content_id": content.content_id,
                "status": content.status.value,
                "approval_status": content.approval_status.value,
                "notion_saved": notion_saved,
                "notion_error": notion_error or None,
                "discord_delivered": delivered,
                "discord_error": approval_error or None,
                "approval": approval_payload,
            }
            approval_runs.append(approval_run)
            append_jsonl(self.log_path, {"event": "source_pipeline_approval", "payload": approval_run})
        return approval_runs

    def _content_from_payload(self, payload: dict[str, Any]) -> ContentItem:
        return ContentItem(
            content_id=str(payload["content_id"]),
            title=str(payload.get("title", "")),
            headline=str(payload.get("headline", "")),
            summary=str(payload.get("summary", "")),
            cta=str(payload.get("cta", "")),
            primary_channel=Channel(str(payload.get("primary_channel", Channel.WEBSITE.value))),
            channel_targets=[
                Channel(str(item))
                for item in payload.get("channel_targets", [Channel.WEBSITE.value])
            ],
            format_family=str(payload.get("format_family", "")),
            body_markdown=str(payload.get("body_markdown", "")),
            status=ContentStatus(str(payload.get("status", ContentStatus.DRAFTED.value))),
            approval_status=ApprovalStatus(str(payload.get("approval_status", ApprovalStatus.PENDING.value))),
            revision_number=int(payload.get("revision_number", 0)),
            created_at=str(payload.get("created_at", "")),
        )

    def _load_source_from_report(self, report_path: Path) -> SourceItem:
        payload = json.loads(report_path.read_text(encoding="utf-8-sig"))
        source_id = str(payload.get("source_id") or report_path.stem)
        source_url = str(payload.get("source_url", ""))
        note_text = str(
            payload.get("note_text", "")
            or payload.get("combined_text", "")
            or payload.get("text", "")
            or payload.get("transcript_text", "")
            or payload.get("description", "")
            or ""
        )
        topic_hint = self._infer_topic_hint(payload, report_path)
        platform_hint = self._infer_platform_hint(payload)
        source_type = self._infer_source_type(payload, report_path)
        author = self._infer_author(payload, report_path)
        report_md_path = self._resolve_sibling_path(report_path, "normalized", ".md")
        raw_capture_path = self._resolve_sibling_path(report_path, "raw-capture", ".html")
        return SourceItem(
            source_id=source_id,
            source_type=source_type,
            source_url=source_url,
            author=author,
            published_at="",
            language="other",
            raw_excerpt=note_text[:12000],
            topic_hint=topic_hint,
            platform_hint=platform_hint,
            collection_method=str(payload.get("captured_via", "")),
            report_status="stored",
            digest_url=str(payload.get("digest_url", "")),
            report_json_path=str(report_path),
            report_md_path=str(report_md_path),
            raw_capture_path=str(raw_capture_path),
        )

    def _resolve_sibling_path(self, report_path: Path, sibling_dir_name: str, suffix: str) -> Path:
        return report_path.parent.parent / sibling_dir_name / f"{report_path.stem}{suffix}"

    def _infer_topic_hint(self, payload: dict[str, Any], report_path: Path) -> list[str]:
        hints = payload.get("topic_hint")
        if isinstance(hints, list) and hints:
            return [str(item) for item in hints]
        source_url = str(payload.get("source_url", ""))
        if "instagram" in source_url:
            return ["instagram", "carousel"]
        if "youtube" in source_url or report_path.parts[-3:-2] == ("youtube-transcripts",):
            return ["youtube", "transcript"]
        return ["content", "source"]

    def _infer_platform_hint(self, payload: dict[str, Any]) -> list[str]:
        hints = payload.get("platform_hint")
        if isinstance(hints, list) and hints:
            return [str(item) for item in hints]
        return ["website", "linkedin", "threads", "instagram", "line"]

    def _infer_source_type(self, payload: dict[str, Any], report_path: Path) -> str:
        value = str(payload.get("source_type", "")).strip()
        if value:
            return value
        if "instagram-carousel" in str(report_path):
            return "instagram_carousel"
        if "instagram-posts" in str(report_path):
            return "instagram_post"
        if "lilys" in str(report_path):
            return "instagram_reel_lilys"
        if "youtube-transcripts" in str(report_path):
            return "youtube_video"
        if "text-sources" in str(report_path):
            return "text_source"
        return "source_report"

    def _infer_author(self, payload: dict[str, Any], report_path: Path) -> str:
        value = str(payload.get("author", "")).strip()
        if value:
            return value
        if "instagram-carousel" in str(report_path) or "lilys" in str(report_path):
            note_text = str(payload.get("note_text", "") or payload.get("text", "") or "")
            first_line = note_text.splitlines()[0].strip() if note_text.splitlines() else ""
            if first_line.startswith("@"):
                return first_line
        return "@unknown"
