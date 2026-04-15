from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .codex_runner import CodexRunner, CodexTask
from .logging_utils import append_jsonl, write_json
from .models import Brief, Channel, PatternSignal, new_id
from .notion_store import NotionStore
from .settings import Settings


class FormatRouter:
    DEFAULT_CHANNELS = [Channel.WEBSITE.value, Channel.LINKEDIN.value, Channel.THREADS.value]

    def route(self, signal: PatternSignal) -> dict[str, Any]:
        channels = self._normalize_channels(signal.channel_fit)
        format_family = self._resolve_format_family(signal)
        return {
            "goal": self._resolve_goal(signal, channels),
            "audience": self._resolve_audience(signal),
            "channel_plan": channels,
            "format_family": format_family,
            "hook": self._resolve_hook(signal),
            "cta": self._resolve_cta(channels),
            "score_hint": self._resolve_score_hint(signal, channels),
        }

    def _normalize_channels(self, raw_channels: list[str]) -> list[str]:
        known = {channel.value for channel in Channel}
        channels = [channel for channel in raw_channels if channel in known]
        deduped = list(dict.fromkeys(channels))
        return deduped or self.DEFAULT_CHANNELS

    def _resolve_format_family(self, signal: PatternSignal) -> str:
        value = signal.format_type.lower().strip()
        if value in {"carousel", "short_text", "article", "insight_post"}:
            return value
        if value in {"blog", "article_long", "guide"}:
            return "article"
        if value in {"thread", "thread_series"}:
            return "short_text"
        if value in {"video_script", "reel"}:
            return "insight_post"
        return "insight_post"

    def _resolve_goal(self, signal: PatternSignal, channels: list[str]) -> str:
        if Channel.WEBSITE.value in channels and signal.estimated_depth in {"deep", "long"}:
            return "lead"
        if signal.evidence_type in {"checklist", "framework", "data"}:
            return "save"
        if Channel.INSTAGRAM.value in channels:
            return "reach"
        return "click"

    def _resolve_audience(self, signal: PatternSignal) -> list[str]:
        topic_text = f"{signal.topic} {signal.angle} {signal.summary}".lower()
        audience: list[str] = []
        if any(keyword in topic_text for keyword in ("founder", "ceo", "대표", "창업", "business owner")):
            audience.append("founder")
        if any(keyword in topic_text for keyword in ("design", "ux", "브랜딩", "brand")):
            audience.append("designer")
        if any(keyword in topic_text for keyword in ("marketing", "campaign", "마케팅", "콘텐츠", "copywriting")):
            audience.append("marketer")
        if any(keyword in topic_text for keyword in ("ops", "operation", "workflow", "automation", "운영", "자동화")):
            audience.append("operator")
        return audience or ["operator", "marketer"]

    def _resolve_hook(self, signal: PatternSignal) -> str:
        prefix = {
            "question": "왜 이런 문제가 반복될까",
            "checklist": "이 항목부터 점검해보자",
            "story": "반복되는 실수에는 구조가 있다",
            "data": "지표는 이미 방향을 말하고 있다",
            "claim": "문제는 실행보다 구조에 있다",
        }.get(signal.hook_type, "문제는 실행보다 구조에 있다")
        return f"{prefix}: {signal.topic}"

    def _resolve_cta(self, channels: list[str]) -> str:
        if Channel.WEBSITE.value in channels:
            return "이 구조를 기준으로 현재 운영 방식을 점검해보세요."
        if Channel.THREADS.value in channels:
            return "원하면 이 구조를 더 짧게 정리해드릴게요."
        return "저장해두고 다음 콘텐츠 기획에 바로 써보세요."

    def _resolve_score_hint(self, signal: PatternSignal, channels: list[str]) -> float:
        base = max(0.0, min(signal.confidence, 1.0))
        bonus = 0.05 if Channel.WEBSITE.value in channels else 0.0
        return round(min(base + bonus, 1.0), 2)


class BriefGeneratorService:
    def __init__(self, settings: Settings, codex: CodexRunner, notion: NotionStore) -> None:
        self.settings = settings
        self.codex = codex
        self.notion = notion
        self.router = FormatRouter()
        self.log_path = settings.paths.logs_codex / "brief_generator.jsonl"

    def generate(self, input_path: Path) -> dict[str, Any]:
        signals = self._load_signals(input_path)
        briefs: list[dict[str, Any]] = []
        for signal in signals:
            brief = self._generate_brief(signal)
            payload = brief.to_dict()
            notion_saved = True
            notion_error = ""
            try:
                self.notion.save_brief(brief)
            except Exception as exc:
                notion_saved = False
                notion_error = str(exc)
                append_jsonl(
                    self.log_path,
                    {
                        "event": "brief_notion_save_failed",
                        "brief_id": brief.brief_id,
                        "error": notion_error,
                    },
                )
            payload["notion_saved"] = notion_saved
            if notion_error:
                payload["notion_error"] = notion_error
            briefs.append(payload)
            append_jsonl(self.log_path, {"event": "brief_generated", "payload": payload})
        export_path = self.settings.paths.exports / "briefs.json"
        write_json(export_path, {"count": len(briefs), "briefs": briefs})
        return {"count": len(briefs), "export_path": str(export_path), "brief_ids": [item["brief_id"] for item in briefs]}

    def _generate_brief(self, signal: PatternSignal) -> Brief:
        route = self.router.route(signal)
        result = self.codex.run_task(
            CodexTask(
                job_id=f"job_{signal.source_id}",
                content_id=signal.source_id,
                step_name="generate_brief",
                prompt=(
                    "Create a normalized content brief from the pattern signal. "
                    "Use the router suggestion as a constraint, not as boilerplate. "
                    "Return concise channel-ready planning fields only. "
                    "Sources may be in any language, but every user-facing output field in the brief must be written in Korean."
                ),
                payload={"signal": signal.to_dict(), "router_suggestion": route},
                schema_name="brief.schema.json",
                result_hint="brief",
            )
        )
        if not result.get("brief_id"):
            result["brief_id"] = new_id("brief")
        return Brief(**result)

    def _load_signals(self, input_path: Path) -> list[PatternSignal]:
        payload = json.loads(input_path.read_text(encoding="utf-8-sig"))
        raw_signals = payload["signals"] if isinstance(payload, dict) and "signals" in payload else payload
        if not isinstance(raw_signals, list):
            raw_signals = [raw_signals]
        return [PatternSignal(**item) for item in raw_signals]
