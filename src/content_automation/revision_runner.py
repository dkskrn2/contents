from __future__ import annotations

from dataclasses import replace
from typing import Any

from .codex_runner import CodexRunner, CodexTask
from .discord_gate import DiscordApprovalGate
from .logging_utils import append_jsonl
from .models import ApprovalStatus, ContentItem, ContentStatus, new_id
from .notion_store import NotionStore
from .settings import Settings


class RevisionRunnerService:
    def __init__(self, settings: Settings, notion: NotionStore, codex: CodexRunner, discord: DiscordApprovalGate) -> None:
        self.settings = settings
        self.notion = notion
        self.codex = codex
        self.discord = discord
        self.log_path = settings.paths.logs_codex / "revision_runner.jsonl"

    def run(self, *, content_id: str = "") -> dict[str, Any]:
        candidates = self.notion.list_revision_candidates(sync_remote=True, content_id=content_id)
        results: list[dict[str, Any]] = []
        for content in candidates:
            revision_instruction = self.notion.content_cache.get(content.content_id, {}).get("revision_reason", "")
            draft_result = self.codex.run_task(
                CodexTask(
                    job_id=new_id("job"),
                    content_id=content.content_id,
                    step_name="compose_revision",
                    prompt=(
                        "Revise the existing approved draft according to the editor instruction. "
                        "Keep the tone and channel fit stable unless the instruction explicitly changes them. "
                        "Return the revised draft in Korean."
                    ),
                    payload={
                        "content": content.to_dict(),
                        "revision_instruction": revision_instruction,
                    },
                )
            )
            revised = self._build_revised_content(content, draft_result)
            self.notion.save_content(revised)
            approval = self.discord.send_approval_request(revised)
            result = {
                "content_id": revised.content_id,
                "revision_number": revised.revision_number,
                "approval_status": revised.approval_status.value,
                "status": revised.status.value,
                "approval": approval.__dict__,
            }
            results.append(result)
            append_jsonl(self.log_path, {"event": "revision_generated", "payload": result})
        return {"count": len(results), "results": results}

    def _build_revised_content(self, content: ContentItem, draft_result: dict[str, Any]) -> ContentItem:
        result = draft_result.get("result", {})
        revised = replace(content)
        revised.title = str(result.get("headline") or content.title)[:160]
        revised.headline = str(result.get("headline") or content.headline)[:240]
        revised.summary = str(result.get("summary") or content.summary)[:400]
        revised.cta = str(result.get("cta") or content.cta)[:240]
        revised.body_markdown = str(result.get("body_markdown") or content.body_markdown)[:5000]
        revised.status = ContentStatus.AWAITING_APPROVAL
        revised.approval_status = ApprovalStatus.PENDING
        revised.revision_number = int(content.revision_number) + 1
        return revised
