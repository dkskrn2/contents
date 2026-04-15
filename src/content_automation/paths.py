from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class RuntimePaths:
    root: Path
    config: Path
    docs: Path
    schemas: Path
    scripts: Path
    runtime: Path
    browser_profile: Path
    cache: Path
    downloads: Path
    exports: Path
    logs: Path
    logs_browser: Path
    logs_codex: Path
    logs_publish: Path
    logs_system: Path
    work: Path
    work_browser: Path
    work_codex_input: Path
    work_codex_output: Path
    work_drafts: Path
    work_publish: Path


def build_paths(root: Path) -> RuntimePaths:
    runtime = root / "runtime"
    logs = runtime / "logs"
    work = runtime / "work"
    return RuntimePaths(
        root=root,
        config=root / "config",
        docs=root / "docs",
        schemas=root / "schemas",
        scripts=root / "scripts",
        runtime=runtime,
        browser_profile=runtime / "browser-profile",
        cache=runtime / "cache",
        downloads=runtime / "downloads",
        exports=runtime / "exports",
        logs=logs,
        logs_browser=logs / "browser",
        logs_codex=logs / "codex",
        logs_publish=logs / "publish",
        logs_system=logs / "system",
        work=work,
        work_browser=work / "browser",
        work_codex_input=work / "codex-input",
        work_codex_output=work / "codex-output",
        work_drafts=work / "drafts",
        work_publish=work / "publish",
    )


def ensure_runtime_paths(paths: RuntimePaths) -> None:
    for path in (
        paths.config,
        paths.docs,
        paths.schemas,
        paths.scripts,
        paths.runtime,
        paths.browser_profile,
        paths.cache,
        paths.downloads,
        paths.exports,
        paths.logs,
        paths.logs_browser,
        paths.logs_codex,
        paths.logs_publish,
        paths.logs_system,
        paths.work,
        paths.work_browser,
        paths.work_codex_input,
        paths.work_codex_output,
        paths.work_drafts,
        paths.work_publish,
    ):
        path.mkdir(parents=True, exist_ok=True)
