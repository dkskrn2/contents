from __future__ import annotations

from dataclasses import fields
import json
from pathlib import Path
import re
from typing import Any

from .channel_renderers import ChannelRendererService
from .codex_runner import CodexRunner, CodexTask
from .logging_utils import append_jsonl, write_json
from .models import ApprovalStatus, Brief, Channel, ContentItem, ContentStatus, new_id
from .notion_store import NotionStore
from .settings import Settings


class DraftComposerService:
    def __init__(self, settings: Settings, codex: CodexRunner, notion: NotionStore) -> None:
        self.settings = settings
        self.codex = codex
        self.notion = notion
        self.renderers = ChannelRendererService()
        self.log_path = settings.paths.logs_codex / "draft_composer.jsonl"

    def compose(self, input_path: Path) -> dict[str, Any]:
        briefs = self._load_briefs(input_path)
        draft_packages: list[dict[str, Any]] = []
        for brief in briefs:
            package = self._compose_from_brief(brief)
            draft_packages.append(package)
            append_jsonl(self.log_path, {"event": "draft_composed", "payload": package})
        export_path = self.settings.paths.exports / "draft_packages.json"
        write_json(export_path, {"count": len(draft_packages), "drafts": draft_packages})
        return {
            "count": len(draft_packages),
            "export_path": str(export_path),
            "content_ids": [item["content"]["content_id"] for item in draft_packages],
        }

    def _compose_from_brief(self, brief: Brief) -> dict[str, Any]:
        draft_result = self.codex.run_task(
            CodexTask(
                job_id=f"job_{brief.brief_id}",
                content_id=brief.brief_id,
                step_name="compose_draft",
                prompt=self._compose_prompt(brief),
                payload={"brief": brief.to_dict()},
            )
        )
        content = self._build_content_item(brief, draft_result)
        render_file_paths = self._write_channel_render_files(content)
        notion_saved = True
        notion_error = ""
        try:
            self.notion.save_content(content)
        except Exception as exc:
            notion_saved = False
            notion_error = str(exc)
            append_jsonl(
                self.log_path,
                {
                    "event": "content_notion_save_failed",
                    "content_id": content.content_id,
                    "error": notion_error,
                },
            )
        return {
            "brief_id": brief.brief_id,
            "content": content.to_dict(),
            "draft": draft_result,
            "channel_renders": content.channel_renders,
            "channel_render_files": render_file_paths,
            "notion_saved": notion_saved,
            "notion_error": notion_error or None,
        }

    def _build_content_item(self, brief: Brief, draft_result: dict[str, Any]) -> ContentItem:
        result = draft_result.get("result", {})
        primary_channel = self._resolve_primary_channel(brief.channel_plan)
        title = str(result.get("headline") or brief.topic)
        summary = str(result.get("summary") or brief.core_message)
        cta = str(result.get("cta") or brief.cta)
        body_markdown = str(result.get("body_markdown", "") or "")[:5000]
        content = ContentItem(
            content_id=new_id("content"),
            title=title[:160],
            headline=str(result.get("headline", brief.hook))[:240],
            summary=summary[:400],
            cta=cta[:240],
            primary_channel=primary_channel,
            channel_targets=self._resolve_channel_targets(brief.channel_plan),
            format_family=brief.format_family,
            body_markdown=body_markdown,
            content_blocks=self._build_canonical_blocks(
                title=title[:160],
                headline=str(result.get("headline", brief.hook))[:240],
                summary=summary[:400],
                body_markdown=body_markdown,
                cta=cta[:240],
            ),
            canonical_text=self._build_canonical_text(
                title=title[:160],
                summary=summary[:400],
                body_markdown=body_markdown,
                cta=cta[:240],
            ),
            status=ContentStatus.DRAFTED,
            approval_status=ApprovalStatus.PENDING,
        )
        content.channel_renders = self.renderers.render_all(content)
        return content

    def _write_channel_render_files(self, content: ContentItem) -> dict[str, str]:
        render_dir = self.settings.paths.exports / "channel-renders" / content.content_id
        render_dir.mkdir(parents=True, exist_ok=True)
        render_paths: dict[str, str] = {}
        for channel, render in content.channel_renders.items():
            html_path = render_dir / f"{channel}.html"
            html_path.write_text(str(render.get("html", "")), encoding="utf-8")
            render_paths[channel] = str(html_path)
        return render_paths

    def _build_canonical_blocks(
        self,
        *,
        title: str,
        headline: str,
        summary: str,
        body_markdown: str,
        cta: str,
    ) -> list[dict[str, str]]:
        blocks: list[dict[str, str]] = [
            {"type": "hero", "heading": headline or title, "body": summary},
        ]
        for section in self._parse_markdown_sections(body_markdown):
            if section["heading"].lower() == "cta":
                continue
            blocks.append(
                {
                    "type": "section",
                    "heading": section["heading"][:160],
                    "body": section["body"][:800],
                }
            )
        blocks.append({"type": "cta", "heading": "다음 액션", "body": cta})
        normalized: list[dict[str, str]] = []
        seen: set[tuple[str, str]] = set()
        for block in blocks:
            key = (block.get("heading", "").strip(), block.get("body", "").strip())
            if key in seen:
                continue
            seen.add(key)
            normalized.append(block)
        return normalized

    def _build_canonical_text(self, *, title: str, summary: str, body_markdown: str, cta: str) -> str:
        parts = [title.strip(), summary.strip(), body_markdown.strip(), cta.strip()]
        return "\n\n".join(part for part in parts if part)

    def _compose_prompt(self, brief: Brief) -> str:
        prompt = (
            "Generate a first-pass channel-ready draft package from the brief. "
            "Keep the copy concise and structurally reusable. "
            "The final draft must be written in Korean, even if the source material was collected from global non-Korean channels."
        )
        if brief.format_family == "carousel" or Channel.INSTAGRAM.value in brief.channel_plan:
            prompt += (
                "\n"
                "Follow the Instagram carousel playbook.\n"
                "- Start with a strong hook.\n"
                "- Unfold the story as problem -> interpretation -> application -> next action.\n"
                "- Keep one clear point per slide.\n"
                "- Use one CTA only.\n"
                "- body_markdown must follow this structure exactly:\n"
                "  # {title}\n"
                "  ## {slide headline 1}\n"
                "  {1-3 sentence body}\n"
                "  ## {slide headline 2}\n"
                "  {1-3 sentence body}\n"
                "  ## {slide headline 3}\n"
                "  {1-3 sentence body}\n"
                "  ## {slide headline 4}\n"
                "  {1-3 sentence body or short bullets}\n"
                "  ## CTA\n"
                "  {cta}\n"
                "- Section headings must be user-facing slide headlines, not labels like slide 1 or section 2.\n"
                "- Avoid filler, duplicated title wording, and long paragraphs.\n"
                "- Make the output feel capture-ready for an Instagram card news post."
            )
        return prompt

    def _parse_markdown_sections(self, body_markdown: str) -> list[dict[str, str]]:
        sections: list[dict[str, str]] = []
        current_heading = ""
        current_lines: list[str] = []

        def flush() -> None:
            nonlocal current_heading, current_lines
            heading = self._clean_markdown_heading(current_heading)
            body = self._clean_markdown_body("\n".join(current_lines))
            if heading and body:
                sections.append({"heading": heading, "body": body})
            current_heading = ""
            current_lines = []

        for raw_line in body_markdown.splitlines():
            stripped = raw_line.strip()
            if not stripped:
                if current_heading:
                    current_lines.append("")
                continue
            if stripped.startswith("# "):
                continue
            if stripped.startswith("## "):
                flush()
                current_heading = stripped[3:].strip()
                continue
            if current_heading:
                current_lines.append(raw_line)

        flush()
        if sections:
            return sections

        fallback_sections = [section.strip() for section in body_markdown.split("\n\n") if section.strip()]
        parsed: list[dict[str, str]] = []
        for index, section in enumerate(fallback_sections, start=1):
            parsed.append(
                {
                    "heading": f"핵심 포인트 {index}",
                    "body": self._clean_markdown_body(section),
                }
            )
        return parsed

    def _clean_markdown_heading(self, heading: str) -> str:
        cleaned = re.sub(r"[*_`]+", "", heading).strip(" :-|")
        return re.sub(r"\s+", " ", cleaned).strip()

    def _clean_markdown_body(self, body: str) -> str:
        lines = []
        for raw_line in body.splitlines():
            stripped = raw_line.strip()
            if not stripped:
                continue
            stripped = re.sub(r"^[-*]\s+", "", stripped)
            stripped = re.sub(r"^\d+\.\s+", "", stripped)
            stripped = re.sub(r"[*_`]+", "", stripped)
            lines.append(stripped)
        compact = " ".join(lines)
        return re.sub(r"\s+", " ", compact).strip()

    def _resolve_primary_channel(self, channel_plan: list[str]) -> Channel:
        known = {channel.value: channel for channel in Channel}
        for item in channel_plan:
            if item in known:
                return known[item]
        return Channel.WEBSITE

    def _resolve_channel_targets(self, channel_plan: list[str]) -> list[Channel]:
        known = {channel.value: channel for channel in Channel}
        targets = [known[item] for item in channel_plan if item in known]
        return targets or [Channel.WEBSITE]

    def _load_briefs(self, input_path: Path) -> list[Brief]:
        payload = json.loads(input_path.read_text(encoding="utf-8-sig"))
        raw_briefs = payload["briefs"] if isinstance(payload, dict) and "briefs" in payload else payload
        if not isinstance(raw_briefs, list):
            raw_briefs = [raw_briefs]
        brief_fields = {field.name for field in fields(Brief)}
        normalized = [{key: value for key, value in item.items() if key in brief_fields} for item in raw_briefs]
        return [Brief(**item) for item in normalized]
