from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .codex_runner import CodexRunner, CodexTask
from .logging_utils import append_jsonl, write_json
from .models import PatternSignal, SourceItem, SourceStatus
from .settings import Settings


class PatternExtractorService:
    def __init__(self, settings: Settings, codex: CodexRunner) -> None:
        self.settings = settings
        self.codex = codex
        self.log_path = settings.paths.logs_codex / "pattern_extractor.jsonl"

    def extract(self, input_path: Path) -> dict[str, Any]:
        sources = self._load_sources(input_path)
        signals: list[dict[str, Any]] = []
        for source in sources:
            signal = self._extract_source(source)
            signals.append(signal.to_dict())
            append_jsonl(self.log_path, {"event": "pattern_extracted", "payload": signal.to_dict()})
        export_path = self.settings.paths.exports / "pattern_signals.json"
        write_json(export_path, {"count": len(signals), "signals": signals})
        return {"count": len(signals), "export_path": str(export_path), "source_ids": [item["source_id"] for item in signals]}

    def _extract_source(self, source: SourceItem) -> PatternSignal:
        result = self.codex.run_task(
            CodexTask(
                job_id=f"job_{source.source_id}",
                content_id=source.source_id,
                step_name="extract_patterns",
                prompt=(
                    "Extract normalized pattern signals from the source excerpt. "
                    "Summarize the topic, angle, hook, format, evidence style, tone, and best-fit channels."
                ),
                payload={"source": source.to_dict()},
                schema_name="pattern_signal.schema.json",
                result_hint="pattern_signal",
            )
        )
        return PatternSignal(**result)

    def _load_sources(self, input_path: Path) -> list[SourceItem]:
        payload = json.loads(input_path.read_text(encoding="utf-8-sig"))
        raw_sources = payload["sources"] if isinstance(payload, dict) and "sources" in payload else payload
        if not isinstance(raw_sources, list):
            raw_sources = [raw_sources]
        return [self._to_source_item(item) for item in raw_sources]

    def _to_source_item(self, payload: dict[str, Any]) -> SourceItem:
        return SourceItem(
            source_id=str(payload["source_id"]),
            source_type=str(payload.get("source_type", "manual")),
            source_url=str(payload.get("source_url", "")),
            author=str(payload.get("author", "")),
            published_at=str(payload.get("published_at", "")),
            language=str(payload.get("language", "other")),
            raw_excerpt=str(payload.get("raw_excerpt", "")),
            topic_hint=[str(item) for item in payload.get("topic_hint", [])],
            platform_hint=[str(item) for item in payload.get("platform_hint", [])],
            status=SourceStatus(str(payload.get("status", SourceStatus.DISCOVERED.value))),
            ingested_at=str(payload.get("ingested_at", payload.get("published_at", ""))),
        )
