from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from .logging_utils import append_jsonl, write_json
from .settings import Settings


@dataclass
class WatcherProfile:
    watcher_id: str
    channel: str
    handle: str
    display_name: str
    tier: str
    source_url: str
    selection_reason: str
    topic_tags: list[str]
    collection_strategy: dict[str, Any]
    authority: dict[str, Any]
    engagement: dict[str, Any]
    activity: dict[str, Any]
    notes: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class WatchlistLoader:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.log_path = settings.paths.logs_system / "watchlist_loader.jsonl"

    def load(self, input_path: Path, channel: str | None = None) -> list[WatcherProfile]:
        payload = json.loads(input_path.read_text(encoding="utf-8"))
        if not isinstance(payload, list):
            raise ValueError("watchlist input must be a JSON array")
        profiles = [self._to_profile(item) for item in payload]
        if channel:
            profiles = [profile for profile in profiles if profile.channel == channel]
        return profiles

    def inspect(self, input_path: Path, channel: str | None = None) -> dict[str, Any]:
        profiles = self.load(input_path, channel=channel)
        payload = {
            "count": len(profiles),
            "channel": channel or "all",
            "watcher_ids": [profile.watcher_id for profile in profiles],
            "profiles": [profile.to_dict() for profile in profiles],
        }
        export_path = self.settings.paths.exports / f"watchlist_{channel or 'all'}.json"
        write_json(export_path, payload)
        append_jsonl(
            self.log_path,
            {
                "event": "watchlist_inspected",
                "channel": channel or "all",
                "count": len(profiles),
                "export_path": str(export_path),
            },
        )
        return {"count": len(profiles), "channel": channel or "all", "export_path": str(export_path)}

    def _to_profile(self, payload: dict[str, Any]) -> WatcherProfile:
        return WatcherProfile(
            watcher_id=str(payload["watcher_id"]),
            channel=str(payload["channel"]),
            handle=str(payload["handle"]),
            display_name=str(payload["display_name"]),
            tier=str(payload["tier"]),
            source_url=str(payload["source_url"]),
            selection_reason=str(payload["selection_reason"]),
            topic_tags=[str(item) for item in payload.get("topic_tags", [])],
            collection_strategy=dict(payload.get("collection_strategy", {})),
            authority=dict(payload.get("authority", {})),
            engagement=dict(payload.get("engagement", {})),
            activity=dict(payload.get("activity", {})),
            notes=str(payload.get("notes", "")),
        )
