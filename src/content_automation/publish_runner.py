from __future__ import annotations

from typing import Any

from .logging_utils import append_jsonl
from .models import ApprovalStatus, Channel, ContentStatus, FailureRecord, new_id
from .notion_store import NotionStore
from .publish_queue import PublishJob, PublishQueue
from .publishers import build_publishers
from .settings import Settings


class PublishRunnerService:
    def __init__(self, settings: Settings, notion: NotionStore) -> None:
        self.settings = settings
        self.notion = notion
        self.queue = PublishQueue(settings)
        self.publishers = build_publishers(settings)
        self.log_path = settings.paths.logs_publish / "publish_runner.jsonl"

    def run_once(self) -> dict[str, Any]:
        job = self.queue.claim_next()
        if job is None:
            return {"status": "idle", "processed": 0}
        result = self._process_job(job)
        self.queue.complete_job(job.job_id, error=str(result.get("error", "") or ""))
        append_jsonl(self.log_path, {"event": "publish_job_processed", "payload": result})
        return result

    def _process_job(self, job: PublishJob) -> dict[str, Any]:
        content = self.notion.get_content(job.content_id)
        if content is None:
            content = self.notion.sync_content_from_remote(job.content_id)
        if content is None:
            error = f"Unknown content_id: {job.content_id}"
            self._record_failure(job.content_id, "publish_lookup", error)
            return {"status": "failed", "processed": 1, "content_id": job.content_id, "error": error}

        attempts: list[dict[str, Any]] = []
        failures: list[dict[str, Any]] = []
        for channel_name in job.channels:
            channel = Channel(channel_name)
            publisher = self.publishers[channel]
            try:
                attempt = publisher.publish(content, [])
                self.notion.save_publish_attempt(attempt)
                attempts.append(attempt.to_dict())
            except Exception as exc:
                error = str(exc)
                failures.append({"channel": channel.value, "error": error})
                self._record_failure(content.content_id, f"{channel.value}_publish", error)

        if attempts and not failures:
            self.notion.update_content_workflow(
                content.content_id,
                status=ContentStatus.PUBLISHED.value,
                approval_status=ApprovalStatus.APPROVED.value,
            )
            return {
                "status": "published",
                "processed": 1,
                "content_id": content.content_id,
                "attempts": attempts,
                "failures": [],
            }
        if attempts and failures:
            self.notion.update_content_workflow(
                content.content_id,
                status=ContentStatus.PARTIALLY_PUBLISHED.value,
                approval_status=ApprovalStatus.APPROVED.value,
            )
            return {
                "status": "partially_published",
                "processed": 1,
                "content_id": content.content_id,
                "attempts": attempts,
                "failures": failures,
            }
        self.notion.update_content_workflow(
            content.content_id,
            status=ContentStatus.FAILED.value,
            approval_status=ApprovalStatus.APPROVED.value,
        )
        return {
            "status": "failed",
            "processed": 1,
            "content_id": content.content_id,
            "attempts": [],
            "failures": failures,
            "error": failures[0]["error"] if failures else "publish failed",
        }

    def _record_failure(self, content_id: str, step_name: str, message: str) -> None:
        self.notion.save_failure(
            FailureRecord(
                failure_id=new_id("failure"),
                content_id=content_id,
                scope="publish",
                step_name=step_name,
                error_type="RuntimeError",
                message=message,
                retry_count=0,
            )
        )
