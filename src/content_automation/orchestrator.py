from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .browser_worker import BrowserImageJob, BrowserImageWorker
from .codex_runner import CodexRunner, CodexTask
from .discord_gate import DiscordApprovalGate
from .logging_utils import append_jsonl
from .models import ApprovalStatus, Brief, Channel, ContentItem, ContentStatus, FailureRecord, new_id
from .notion_store import NotionStore
from .publishers import build_publishers
from .settings import Settings


@dataclass
class Orchestrator:
    settings: Settings
    notion: NotionStore
    codex: CodexRunner
    browser: BrowserImageWorker
    discord: DiscordApprovalGate

    def __post_init__(self) -> None:
        self.publishers = build_publishers(self.settings)
        self.log_path = self.settings.paths.logs_system / "orchestrator.jsonl"

    def _quarantine_failure(self, content: ContentItem, step_name: str, exc: Exception) -> dict[str, Any]:
        content.status = ContentStatus.QUARANTINED
        self.notion.save_content(content)
        failure = FailureRecord(
            failure_id=new_id("failure"),
            content_id=content.content_id,
            scope=step_name,
            step_name=step_name,
            error_type=type(exc).__name__,
            message=str(exc),
            retry_count=0,
        )
        self.notion.save_failure(failure)
        append_jsonl(
            self.log_path,
            {
                "event": "demo_run_quarantined",
                "content_id": content.content_id,
                "step_name": step_name,
                "error_type": type(exc).__name__,
                "message": str(exc),
            },
        )
        return {
            "content_id": content.content_id,
            "status": content.status.value,
            "approval_status": content.approval_status.value,
            "failed_stage": step_name,
            "error_type": type(exc).__name__,
            "message": str(exc),
        }

    def scaffold_demo_run(self) -> dict[str, Any]:
        brief = Brief(
            brief_id=new_id("brief"),
            goal="lead",
            audience=["operator", "marketer"],
            topic="content automation runtime draft",
            angle="local-first execution with an approval gate",
            hook="Why does automation break when the operating model comes last?",
            core_message="Channel rendering and approval flow should be separated before full automation.",
            cta="Build the approval-first publishing structure.",
            format_family="insight_post",
            channel_plan=[channel.value for channel in (Channel.THREADS, Channel.LINKEDIN, Channel.WEBSITE)],
            score=0.8,
        )
        content = ContentItem(
            content_id=new_id("content"),
            title="Local-first content automation operating model",
            headline="Automation without an approval gate breaks at the operating layer",
            summary="Separate Codex drafting, Discord approval, browser image generation, and channel publishers.",
            cta="Build the approval flow before scaling distribution.",
            primary_channel=Channel.WEBSITE,
            channel_targets=[Channel.WEBSITE, Channel.LINKEDIN, Channel.THREADS],
            format_family="insight_post",
        )
        self.notion.save_brief(brief)
        self.notion.save_content(content)

        try:
            codex_result = self.codex.run_task(
                CodexTask(
                    job_id=new_id("job"),
                    content_id=content.content_id,
                    step_name="compose_draft",
                    prompt="Generate a first-pass draft for the approved content brief.",
                    payload={"brief": brief.to_dict(), "content": content.to_dict()},
                )
            )
        except Exception as exc:
            return self._quarantine_failure(content, "codex", exc)

        try:
            browser_job = self.browser.create_generation_job(
                BrowserImageJob(
                    content_id=content.content_id,
                    provider="gemini",
                    prompt="Bold editorial social card for local-first content automation",
                )
            )
        except Exception as exc:
            return self._quarantine_failure(content, "browser", exc)

        try:
            approval = self.discord.send_approval_request(content)
        except Exception as exc:
            return self._quarantine_failure(content, "discord", exc)

        content.status = ContentStatus.AWAITING_APPROVAL
        content.approval_status = ApprovalStatus.PENDING
        self.notion.save_content(content)

        append_jsonl(
            self.log_path,
            {
                "event": "demo_run_scaffolded",
                "content_id": content.content_id,
                "codex_result": codex_result,
                "browser_job": browser_job,
                "approval": approval.__dict__,
            },
        )
        return {
            "brief_id": brief.brief_id,
            "content_id": content.content_id,
            "status": content.status.value,
            "approval_status": content.approval_status.value,
        }
