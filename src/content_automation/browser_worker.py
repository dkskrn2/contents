from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .logging_utils import append_jsonl
from .settings import Settings


@dataclass
class BrowserImageJob:
    content_id: str
    provider: str
    prompt: str
    variant: str = "v1"


class BrowserImageWorker:
    """Initial browser generation stub with download-path contracts."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.log_path = settings.paths.logs_browser / "browser_worker.jsonl"

    def expected_download_path(self, job: BrowserImageJob, attempt: int = 1) -> Path:
        filename = f"00000000_{job.content_id}_{job.provider}_{job.variant}_a{attempt}.png"
        return self.settings.paths.downloads / filename

    def create_generation_job(self, job: BrowserImageJob) -> dict[str, str]:
        if self.settings.harness_fail_browser:
            append_jsonl(
                self.log_path,
                {
                    "event": "injected_failure",
                    "content_id": job.content_id,
                    "provider": job.provider,
                    "reason": "HARNESS_FAIL_BROWSER",
                },
            )
            raise RuntimeError("Injected browser failure for harness")
        payload = {
            "event": "image_generation_requested",
            "content_id": job.content_id,
            "provider": job.provider,
            "prompt": job.prompt,
            "download_path": str(self.expected_download_path(job)),
        }
        append_jsonl(self.log_path, payload)
        return payload
