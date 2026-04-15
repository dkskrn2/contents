from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .logging_utils import append_jsonl, write_json
from .models import SourceItem, SourceStatus, utcnow_iso
from .notion_store import NotionStore
from .settings import Settings


class SourceDiscoveryService:
    def __init__(self, settings: Settings, notion: NotionStore) -> None:
        self.settings = settings
        self.notion = notion
        self.log_path = settings.paths.logs_system / "source_discovery.jsonl"

    def discover(self, input_path: Path) -> dict[str, Any]:
        sources = self._load_sources(input_path)
        discovered: list[dict[str, Any]] = []
        for source in sources:
            self.notion.save_source(source)
            payload = source.to_dict()
            discovered.append(payload)
            append_jsonl(self.log_path, {"event": "source_discovered", "payload": payload})
        export_path = self.settings.paths.exports / "discovered_sources.json"
        write_json(export_path, {"count": len(discovered), "sources": discovered})
        return {"count": len(discovered), "export_path": str(export_path), "source_ids": [item["source_id"] for item in discovered]}

    def _load_sources(self, input_path: Path) -> list[SourceItem]:
        if input_path.is_dir():
            items: list[SourceItem] = []
            for path in sorted(input_path.glob("*.json")):
                items.extend(self._load_sources(path))
            return items
        payload = json.loads(input_path.read_text(encoding="utf-8"))
        if isinstance(payload, list):
            return [self._source_from_payload(item) for item in payload]
        return [self._source_from_payload(payload)]

    def _source_from_payload(self, payload: dict[str, Any]) -> SourceItem:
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
            ingested_at=str(payload.get("ingested_at", payload.get("published_at", ""))) or utcnow_iso(),
        )
