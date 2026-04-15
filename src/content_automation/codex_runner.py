from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
import subprocess
from typing import Any

from .logging_utils import append_jsonl, write_json
from .models import new_id
from .settings import Settings


@dataclass
class CodexTask:
    job_id: str
    content_id: str
    step_name: str
    prompt: str
    payload: dict[str, Any]
    schema_name: str = "codex_task_result.schema.json"
    result_hint: str = "draft"


class CodexExecutionError(RuntimeError):
    pass


class CodexRunner:
    """Creates task contracts and runs Codex in stub or exec mode."""

    LOG_PREVIEW_LIMIT = 12000

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.log_path = settings.paths.logs_codex / "codex_runner.jsonl"

    def prepare_task_files(self, task: CodexTask) -> tuple[Path, Path]:
        base_name = f"{task.job_id}_{task.step_name}"
        input_path = self.settings.paths.work_codex_input / f"{base_name}.json"
        output_path = self.settings.paths.work_codex_output / f"{base_name}.json"
        output_path.parent.mkdir(parents=True, exist_ok=True)
        write_json(
            input_path,
            {
                "job_id": task.job_id,
                "content_id": task.content_id,
                "step_name": task.step_name,
                "prompt": task.prompt,
                "payload": task.payload,
            },
        )
        return input_path, output_path

    def run_task(self, task: CodexTask) -> dict[str, Any]:
        if self.settings.codex_cli_mode.strip().lower() == "exec":
            return self.run_exec(task)
        return self.run_stub(task)

    def run_stub(self, task: CodexTask) -> dict[str, Any]:
        input_path, output_path = self.prepare_task_files(task)
        return self._write_stub_result(task, input_path, output_path, event_name="stub_run")

    def _write_stub_result(
        self,
        task: CodexTask,
        input_path: Path,
        output_path: Path,
        *,
        event_name: str,
        reason: str | None = None,
    ) -> dict[str, Any]:
        if self.settings.harness_fail_codex:
            append_jsonl(
                self.log_path,
                {
                    "event": "injected_failure",
                    "input_file": str(input_path),
                    "output_file": str(output_path),
                    "reason": "HARNESS_FAIL_CODEX",
                },
            )
            raise RuntimeError("Injected codex failure for harness")
        result = self._build_stub_result(task)
        write_json(output_path, result)
        payload = {"event": event_name, "input_file": str(input_path), "output_file": str(output_path)}
        if reason:
            payload["reason"] = reason
        append_jsonl(self.log_path, payload)
        return result

    def run_exec(self, task: CodexTask) -> dict[str, Any]:
        input_path, output_path = self.prepare_task_files(task)
        if self.settings.harness_fail_codex:
            append_jsonl(
                self.log_path,
                {
                    "event": "injected_failure",
                    "input_file": str(input_path),
                    "output_file": str(output_path),
                    "reason": "HARNESS_FAIL_CODEX",
                },
            )
            raise RuntimeError("Injected codex failure for harness")

        prompt_text = self._build_exec_prompt(task, input_path)
        command = [
            self.settings.codex_cli_command,
            "exec",
            "--disable",
            "plugins",
            "--cd",
            str(self.settings.paths.root),
            "--skip-git-repo-check",
            "--sandbox",
            "workspace-write",
            "--color",
            "never",
            "--output-schema",
            str(self._resolve_schema_path(task)),
            "--output-last-message",
            str(output_path),
            "-",
        ]

        append_jsonl(
            self.log_path,
            {
                "event": "exec_started",
                "input_file": str(input_path),
                "output_file": str(output_path),
                "command": command,
                "mode": self.settings.codex_cli_mode,
            },
        )

        try:
            completed = subprocess.run(
                command,
                input=prompt_text,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=self.settings.codex_cli_timeout_seconds,
                check=False,
                cwd=str(self.settings.paths.root),
            )
        except Exception as exc:
            append_jsonl(
                self.log_path,
                {
                    "event": "exec_failed",
                    "input_file": str(input_path),
                    "output_file": str(output_path),
                    "error": str(exc),
                },
            )
            raise CodexExecutionError(f"Codex exec invocation failed: {exc}") from exc

        if completed.returncode != 0:
            stderr_preview = completed.stderr[: self.LOG_PREVIEW_LIMIT]
            stdout_preview = completed.stdout[: self.LOG_PREVIEW_LIMIT]
            append_jsonl(
                self.log_path,
                {
                    "event": "exec_nonzero_exit",
                    "input_file": str(input_path),
                    "output_file": str(output_path),
                    "returncode": completed.returncode,
                    "stdout": stdout_preview,
                    "stderr": stderr_preview,
                },
            )
            fallback_reason = self._classify_fallback_reason(stderr_preview, stdout_preview)
            if fallback_reason:
                return self._write_stub_result(
                    task,
                    input_path,
                    output_path,
                    event_name="stub_fallback",
                    reason=fallback_reason,
                )
            raise CodexExecutionError(
                f"Codex exec failed with return code {completed.returncode}: {completed.stderr[:500] or completed.stdout[:500]}"
            )

        if not output_path.exists():
            append_jsonl(
                self.log_path,
                {
                    "event": "exec_missing_output",
                    "input_file": str(input_path),
                    "output_file": str(output_path),
                    "stdout": completed.stdout[: self.LOG_PREVIEW_LIMIT],
                    "stderr": completed.stderr[: self.LOG_PREVIEW_LIMIT],
                },
            )
            raise CodexExecutionError("Codex exec completed without writing the output contract file")

        raw_output = output_path.read_text(encoding="utf-8").strip()
        try:
            result = json.loads(raw_output)
        except json.JSONDecodeError as exc:
            append_jsonl(
                self.log_path,
                {
                    "event": "exec_invalid_json",
                    "input_file": str(input_path),
                    "output_file": str(output_path),
                    "raw_output": raw_output[: self.LOG_PREVIEW_LIMIT],
                },
            )
            raise CodexExecutionError(f"Codex exec output is not valid JSON: {exc}") from exc

        append_jsonl(
            self.log_path,
            {
                "event": "exec_succeeded",
                "input_file": str(input_path),
                "output_file": str(output_path),
                "returncode": completed.returncode,
                "stdout": completed.stdout[: self.LOG_PREVIEW_LIMIT],
                "stderr": completed.stderr[: self.LOG_PREVIEW_LIMIT],
            },
        )
        return result

    def _build_exec_prompt(self, task: CodexTask, input_path: Path) -> str:
        contract_json = json.dumps(
            {
                "job_id": task.job_id,
                "content_id": task.content_id,
                "step_name": task.step_name,
                "prompt": task.prompt,
                "payload": task.payload,
            },
            ensure_ascii=False,
            indent=2,
        )
        return (
            "You are the Codex CLI reasoning worker inside a local content automation runtime.\n"
            "Return exactly one JSON object that matches the provided output schema.\n"
            "Do not wrap the JSON in markdown fences.\n"
            "Do not omit required keys.\n"
            "Prefer producing a useful draft over explaining process.\n"
            "\n"
            "Task instructions:\n"
            f"{task.prompt}\n"
            "\n"
            f"Task contract file path: {input_path}\n"
            "Task contract JSON:\n"
            f"{contract_json}\n"
            "\n"
            f"{self._build_result_guidelines(task)}\n"
        )

    def _resolve_schema_path(self, task: CodexTask) -> Path:
        return self.settings.paths.schemas / task.schema_name

    def _build_result_guidelines(self, task: CodexTask) -> str:
        if task.result_hint == "pattern_signal":
            return (
                "Expected result guidelines:\n"
                "- Return the source analysis directly in the schema fields.\n"
                "- source_id must match the input source_id.\n"
                "- hook_type should be one of: question, claim, checklist, story, data.\n"
                "- format_type should describe the dominant format such as blog, thread, carousel, article, or video_script.\n"
                "- evidence_type should capture what kind of proof appears.\n"
                "- channel_fit should list the best target channels.\n"
                "- confidence should be a number between 0 and 1.\n"
            )
        if task.result_hint == "brief":
            return (
                "Expected result guidelines:\n"
                "- Return the content brief directly in the schema fields.\n"
                "- brief_id may be omitted and will be assigned locally if missing.\n"
                "- goal must be one of: lead, reach, save, click.\n"
                "- audience should be a compact list such as operator, marketer, founder, designer.\n"
                "- format_family should be one of: insight_post, carousel, short_text, article.\n"
                "- channel_plan should only contain: website, linkedin, threads, instagram, line.\n"
                "- topic, angle, hook, core_message, and cta must be written in Korean.\n"
                "- score should be between 0 and 1.\n"
            )
        return (
            "Expected result guidelines:\n"
            "- status should be 'success' unless the task cannot be completed.\n"
            "- result.mode should be 'exec'.\n"
            "- result.summary should briefly describe what was generated in Korean.\n"
            "- result.headline should be a refined headline for the content in Korean.\n"
            "- result.body_markdown should contain the generated draft in markdown and in Korean.\n"
            "- result.cta should contain a concise CTA in Korean.\n"
            "- result.notes should be a short array of editorial notes.\n"
            "- warnings can be empty when not needed.\n"
            "- error should be null on success.\n"
        )

    def _build_stub_result(self, task: CodexTask) -> dict[str, Any]:
        if task.result_hint == "pattern_signal":
            source = task.payload.get("source", {})
            excerpt = source.get("raw_excerpt", "")
            topic_hint = source.get("topic_hint", [])
            platform_hint = source.get("platform_hint", [])
            return {
                "source_id": source.get("source_id", task.content_id),
                "topic": topic_hint[0] if topic_hint else "content",
                "angle": "manual stub extraction from source input",
                "hook_type": "claim",
                "format_type": source.get("source_type", "blog"),
                "evidence_type": "insight",
                "tone": "practical",
                "visual_style": "text-led",
                "cta_type": "learn_more",
                "estimated_depth": "medium",
                "summary": excerpt[:280] or "No excerpt provided.",
                "channel_fit": platform_hint or ["website"],
                "confidence": 0.42,
            }
        if task.result_hint == "brief":
            signal = task.payload.get("signal", {})
            route = task.payload.get("router_suggestion", {})
            return {
                "brief_id": new_id("brief"),
                "goal": route.get("goal", "click"),
                "audience": route.get("audience", ["operator", "marketer"]),
                "topic": signal.get("topic", "content"),
                "angle": signal.get("angle", "수집한 소스를 실무 발행 관점으로 다시 정리합니다."),
                "hook": route.get("hook", signal.get("summary", "")[:120]),
                "core_message": signal.get("summary", "참고할 source 요약이 아직 없습니다."),
                "cta": route.get("cta", "이 구조를 초안 템플릿으로 사용해보세요."),
                "format_family": route.get("format_family", "insight_post"),
                "channel_plan": route.get("channel_plan", ["website"]),
                "score": route.get("score_hint", signal.get("confidence", 0.4)),
            }
        if task.step_name == "compose_draft":
            brief = task.payload.get("brief", {})
            topic = str(brief.get("topic", "콘텐츠 주제")).strip() or "콘텐츠 주제"
            hook = str(brief.get("hook", topic)).strip() or topic
            core_message = str(brief.get("core_message", topic)).strip() or topic
            cta = str(brief.get("cta", "저장해두고 다음 기획 전에 다시 보세요.")).strip()
            angle = str(brief.get("angle", "")).strip() or "이 주제를 실무 적용 관점으로 더 선명하게 정리합니다."
            audience = [str(item).strip() for item in brief.get("audience", []) if str(item).strip()]
            audience_text = ", ".join(audience)
            headline = hook[:120]
            why_now = core_message[:220]
            diagnosis = angle[:220]
            application = (
                "독자 문제를 먼저 꺼냅니다. "
                "사례를 나열하지 말고 해석으로 묶습니다. "
                "마지막 장에는 행동을 하나만 남깁니다."
            )
            if brief.get("format_family") == "carousel" or "instagram" in brief.get("channel_plan", []):
                body_markdown = (
                    f"# {headline}\n\n"
                    "## 문제는 더 많이 올리는 게 아니라 구조입니다\n"
                    f"{hook}\n\n"
                    "## 왜 지금 이걸 봐야 할까\n"
                    f"{why_now}\n\n"
                    "## 반응이 막히는 진짜 이유\n"
                    f"{diagnosis}\n\n"
                    "## 성과가 나는 흐름은 이렇게 다릅니다\n"
                    f"{application}\n\n"
                    "## 지금 바로 점검할 것\n"
                    f"{'이 포스트는 ' + audience_text + ' 관점에서 다시 읽어야 합니다. ' if audience_text else ''}"
                    "첫 장의 훅, 중간 장의 해석, 마지막 장의 CTA가 한 흐름으로 이어지는지 확인하세요.\n\n"
                    f"## CTA\n{cta}\n"
                )
                summary = "강한 첫 장, 명확한 해석, 단일 CTA 구조로 다시 짠 인스타그램 카드뉴스 초안입니다."
                notes = [
                    "Instagram carousel playbook 기준의 기본 초안입니다.",
                    "Hook -> Why now -> Diagnosis -> Application -> CTA 흐름으로 구성했습니다.",
                ]
            else:
                body_markdown = (
                    f"# {headline}\n\n"
                    "## 핵심 메시지\n"
                    f"{hook}\n\n"
                    "## 왜 중요한가\n"
                    f"{core_message}\n\n"
                    "## 실무 적용\n"
                    f"{angle}\n\n"
                    f"## CTA\n{cta}\n"
                )
                summary = "Brief 기반의 기본 초안입니다."
                notes = [
                    "Codex usage limit fallback으로 생성한 기본 초안입니다.",
                    "실행 전 채널별 길이와 문장 밀도를 한 번 더 다듬는 편이 좋습니다.",
                ]
            return {
                "job_id": task.job_id,
                "content_id": task.content_id,
                "step_name": task.step_name,
                "status": "success",
                "result": {
                    "mode": "stub",
                    "summary": summary,
                    "headline": headline,
                    "body_markdown": body_markdown,
                    "cta": cta,
                    "notes": notes,
                },
                "warnings": ["Codex usage limit fallback으로 생성한 기본 초안입니다."],
                "error": None,
            }
        if task.step_name == "compose_revision":
            content = task.payload.get("content", {})
            instruction = str(task.payload.get("revision_instruction", "")).strip()
            headline = str(content.get("headline", "")).strip() or str(content.get("title", "")).strip() or "수정 초안"
            updated_headline = f"{headline} | 수정 반영"
            current_body = str(content.get("body_markdown", "")).strip()
            revised_body = (
                f"# {updated_headline}\n\n"
                f"## 수정 요청 반영\n{instruction or '수정 지시를 반영해 문장과 구조를 다시 정리합니다.'}\n\n"
                f"## 수정 초안\n{current_body or str(content.get('summary', '')).strip()}\n\n"
                f"## CTA\n{str(content.get('cta', '')).strip()}\n"
            )
            return {
                "job_id": task.job_id,
                "content_id": task.content_id,
                "step_name": task.step_name,
                "status": "success",
                "result": {
                    "mode": "stub",
                    "summary": "수정 요청을 반영한 수정 초안입니다.",
                    "headline": updated_headline,
                    "body_markdown": revised_body,
                    "cta": str(content.get("cta", "")).strip(),
                    "notes": ["revision_reason 기준으로 수정 초안을 다시 정리했습니다."],
                },
                "warnings": [],
                "error": None,
            }
        return {
            "job_id": task.job_id,
            "content_id": task.content_id,
            "step_name": task.step_name,
            "status": "success",
            "result": {
                "mode": "stub",
                "summary": "Codex CLI 실행 없이 로컬 스텁 결과를 사용했습니다.",
                "headline": task.payload.get("content", {}).get("headline", ""),
                "body_markdown": "",
                "cta": task.payload.get("content", {}).get("cta", ""),
                "notes": ["Codex CLI가 아직 실행되지 않아 스텁 결과를 사용했습니다."],
            },
            "warnings": ["Codex CLI가 아직 실행되지 않아 스텁 결과를 사용했습니다."],
            "error": None,
        }

    def _classify_fallback_reason(self, stderr_preview: str, stdout_preview: str) -> str | None:
        combined = f"{stderr_preview}\n{stdout_preview}"
        fallback_markers = {
            "codex_usage_limit": (
                "You've hit your usage limit",
                "visit https://chatgpt.com/codex/settings/usage",
            ),
            "codex_network_failure": (
                "stream disconnected before completion",
                "failed to connect to websocket",
                "error sending request for url",
                "ConnectFailed",
                "서버 컴퓨터에 연결할 수 없습니다",
            ),
            "codex_state_db_failure": (
                "attempt to write a readonly database",
                "failed to open state db",
            ),
            "codex_tempdir_failure": (
                "failed to clean up stale arg0 temp dirs",
                "could not update PATH",
            ),
        }
        for reason, markers in fallback_markers.items():
            if any(marker in combined for marker in markers):
                return reason
        return None

    def run_command_probe(self) -> dict[str, Any]:
        try:
            completed = subprocess.run(
                [self.settings.codex_cli_command, "--help"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=min(self.settings.codex_cli_timeout_seconds, 30),
                check=False,
            )
            payload = {
                "event": "probe",
                "command": self.settings.codex_cli_command,
                "mode": self.settings.codex_cli_mode,
                "returncode": completed.returncode,
                "stdout": completed.stdout[:500],
                "stderr": completed.stderr[:500],
            }
        except Exception as exc:  # pragma: no cover - best effort probe
            payload = {"event": "probe_failed", "command": self.settings.codex_cli_command, "error": str(exc)}
        append_jsonl(self.log_path, payload)
        return payload
