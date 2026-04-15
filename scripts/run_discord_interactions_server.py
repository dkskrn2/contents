from __future__ import annotations

import os
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from content_automation.codex_runner import CodexRunner
from content_automation.discord_gate import DiscordApprovalGate
from content_automation.discord_interactions import run_discord_interaction_server
from content_automation.notion_store import NotionStore
from content_automation.paths import ensure_runtime_paths
from content_automation.settings import load_settings


def configure_utf8_stdio() -> None:
    os.environ.setdefault("PYTHONIOENCODING", "utf-8")
    for stream_name in ("stdout", "stderr"):
        stream = getattr(sys, stream_name, None)
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            reconfigure(encoding="utf-8", errors="replace")


def main() -> int:
    configure_utf8_stdio()
    settings = load_settings(ROOT)
    ensure_runtime_paths(settings.paths)
    notion = NotionStore(settings)
    codex = CodexRunner(settings)
    gate = DiscordApprovalGate(settings)
    run_discord_interaction_server(settings, notion, codex, gate)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
