from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from .logging_utils import append_jsonl
from .models import ContentItem, utcnow_iso
from .settings import Settings


@dataclass
class PublishJob:
    job_id: str
    content_id: str
    revision_number: int
    channels: list[str]
    idempotency_key: str
    status: str
    enqueued_at: str
    started_at: str = ""
    finished_at: str = ""
    error: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class PublishQueue:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.path = settings.paths.cache / "publish_jobs.json"
        self.log_path = settings.paths.logs_system / "publish_queue.jsonl"

    def enqueue_content(self, content: ContentItem) -> dict[str, Any]:
        jobs = self._load_jobs()
        idempotency_key = self._idempotency_key(content.content_id, content.revision_number)
        for existing in jobs:
            if existing.get("idempotency_key") != idempotency_key:
                continue
            if existing.get("status") in {"queued", "processing", "completed"}:
                payload = {
                    "queued": False,
                    "duplicate": True,
                    "job": existing,
                }
                append_jsonl(self.log_path, {"event": "publish_job_duplicate", "payload": payload})
                return payload
        job = PublishJob(
            job_id=f"publish_{content.content_id}_{content.revision_number}",
            content_id=content.content_id,
            revision_number=content.revision_number,
            channels=[channel.value for channel in content.channel_targets],
            idempotency_key=idempotency_key,
            status="queued",
            enqueued_at=utcnow_iso(),
        )
        jobs.append(job.to_dict())
        self._save_jobs(jobs)
        payload = {
            "queued": True,
            "duplicate": False,
            "job": job.to_dict(),
        }
        append_jsonl(self.log_path, {"event": "publish_job_enqueued", "payload": payload})
        return payload

    def claim_next(self) -> PublishJob | None:
        jobs = self._load_jobs()
        for index, item in enumerate(jobs):
            if item.get("status") != "queued":
                continue
            item["status"] = "processing"
            item["started_at"] = utcnow_iso()
            jobs[index] = item
            self._save_jobs(jobs)
            job = self._job_from_payload(item)
            append_jsonl(self.log_path, {"event": "publish_job_claimed", "payload": job.to_dict()})
            return job
        return None

    def complete_job(self, job_id: str, *, error: str = "") -> dict[str, Any]:
        jobs = self._load_jobs()
        updated: dict[str, Any] | None = None
        for index, item in enumerate(jobs):
            if item.get("job_id") != job_id:
                continue
            item["status"] = "failed" if error else "completed"
            item["finished_at"] = utcnow_iso()
            item["error"] = error
            jobs[index] = item
            updated = item
            break
        self._save_jobs(jobs)
        if updated is None:
            updated = {}
        append_jsonl(self.log_path, {"event": "publish_job_completed", "payload": updated})
        return updated

    def _load_jobs(self) -> list[dict[str, Any]]:
        if not self.path.exists():
            return []
        try:
            payload = json.loads(self.path.read_text(encoding="utf-8"))
            return payload if isinstance(payload, list) else []
        except json.JSONDecodeError:
            return []

    def _save_jobs(self, jobs: list[dict[str, Any]]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(jobs, ensure_ascii=False, indent=2), encoding="utf-8")

    def _job_from_payload(self, payload: dict[str, Any]) -> PublishJob:
        return PublishJob(
            job_id=str(payload["job_id"]),
            content_id=str(payload["content_id"]),
            revision_number=int(payload.get("revision_number", 0)),
            channels=[str(item) for item in payload.get("channels", [])],
            idempotency_key=str(payload.get("idempotency_key", "")),
            status=str(payload.get("status", "queued")),
            enqueued_at=str(payload.get("enqueued_at", "")),
            started_at=str(payload.get("started_at", "")),
            finished_at=str(payload.get("finished_at", "")),
            error=str(payload.get("error", "")),
        )

    def _idempotency_key(self, content_id: str, revision_number: int) -> str:
        return f"{content_id}:r{revision_number}"
