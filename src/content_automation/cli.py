from __future__ import annotations

import argparse
import json
from pathlib import Path

from .browser_worker import BrowserImageWorker
from .brief_generator import BriefGeneratorService
from .codex_runner import CodexRunner
from .draft_composer import DraftComposerService
from .discord_gate import DiscordApprovalGate
from .discord_interactions import run_discord_interaction_server
from .instagram_carousel_ingest import InstagramCarouselIngestService
from .instagram_post_ingest import InstagramPostIngestService
from .lilys_reel_ingest import LilysReelIngestService
from .lilys_url_ingest import LilysUrlIngestService
from .orchestrator import Orchestrator
from .pattern_extractor import PatternExtractorService
from .paths import ensure_runtime_paths
from .publish_runner import PublishRunnerService
from .revision_runner import RevisionRunnerService
from .notion_store import NotionStore
from .settings import load_settings
from .source_discovery import SourceDiscoveryService
from .source_pipeline import SourcePipelineService
from .watchlist_loader import WatchlistLoader
from .watchlist_collectors import InstagramWatchlistCollectorService, TextWatchlistCollectorService, YouTubeWatchlistCollectorService


def _attach_pipeline_result(
    result: dict,
    *,
    settings,
    notion,
    codex,
) -> dict:
    pipeline = SourcePipelineService(settings, notion, codex)
    pipeline_runs: list[dict] = []
    pipeline_errors: list[dict] = []

    def _run_pipeline(report_json_path: str) -> None:
        try:
            pipeline_runs.append(pipeline.run_from_report(Path(report_json_path)))
        except Exception as exc:
            pipeline_errors.append(
                {
                    "report_json_path": report_json_path,
                    "error": str(exc),
                }
            )

    direct_report_path = result.get("report_json_path")
    if direct_report_path:
        _run_pipeline(direct_report_path)

    export_path = result.get("export_path")
    if export_path:
        export_payload = json.loads(Path(export_path).read_text(encoding="utf-8-sig"))
        for item in export_payload.get("sources", []):
            report_json_path = item.get("report_json_path")
            status = item.get("status", "")
            if report_json_path and status == "stored":
                _run_pipeline(report_json_path)

    if pipeline_runs or pipeline_errors:
        result = dict(result)
        if pipeline_runs:
            result["pipeline_runs"] = pipeline_runs
        if pipeline_errors:
            result["pipeline_errors"] = pipeline_errors
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Local-first content automation runtime")
    parser.add_argument(
        "command",
        choices=[
            "bootstrap",
            "probe-codex",
            "probe-notion",
            "bootstrap-notion",
            "replay-notion-outbox",
            "probe-discord",
            "send-discord-test",
            "poll-discord-approvals",
            "run-discord-interactions-server",
            "run-publish-queue",
            "run-revisions",
            "set-revision-instruction",
            "discover-sources",
            "extract-patterns",
            "generate-briefs",
            "compose-drafts",
            "run-source-pipeline",
            "inspect-watchlist",
            "ingest-instagram-reel",
            "ingest-url-with-lilys",
            "collect-website-watchlist",
            "collect-linkedin-watchlist",
            "collect-youtube-watchlist",
            "collect-instagram-watchlist",
            "collect-website-url",
            "collect-linkedin-url",
            "collect-youtube-channel",
            "collect-instagram-profile",
            "ingest-instagram-carousel",
            "ingest-instagram-post",
            "demo-run",
        ],
        help="Command to execute",
    )
    parser.add_argument("--root", default=".", help="Workspace root")
    parser.add_argument("--input", default="", help="Input file or directory for discovery/extraction commands")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    root = Path(args.root).resolve()
    settings = load_settings(root)
    ensure_runtime_paths(settings.paths)

    if args.command == "bootstrap":
        print(f"Runtime bootstrap ready at {root}")
        return 0

    codex = CodexRunner(settings)
    if args.command == "probe-codex":
        print(codex.run_command_probe())
        return 0

    notion = NotionStore(settings)
    if args.command == "probe-notion":
        print(notion.probe())
        return 0
    if args.command == "bootstrap-notion":
        print(notion.bootstrap_schema())
        return 0
    if args.command == "replay-notion-outbox":
        print(notion.replay_outbox())
        return 0

    discord = DiscordApprovalGate(settings)
    if args.command == "probe-discord":
        print(discord.probe())
        return 0
    if args.command == "send-discord-test":
        print(discord.send_test_message())
        return 0
    if args.command == "poll-discord-approvals":
        decisions = discord.poll_decisions(limit=50)
        applied = [discord.apply_decision(notion, decision) for decision in decisions]
        print({"count": len(applied), "applied": applied})
        return 0
    if args.command == "run-discord-interactions-server":
        run_discord_interaction_server(settings, notion, codex, discord)
        return 0
    if args.command == "run-publish-queue":
        runner = PublishRunnerService(settings, notion)
        print(runner.run_once())
        return 0
    if args.command == "set-revision-instruction":
        if not args.input or "::" not in args.input:
            parser.error("--input must be 'content_id::revision instruction'")
        content_id, instruction = args.input.split("::", 1)
        print(notion.set_revision_instruction(content_id.strip(), instruction.strip()))
        return 0
    if args.command == "run-revisions":
        runner = RevisionRunnerService(settings, notion, codex, discord)
        print(runner.run(content_id=args.input.strip()))
        return 0

    if args.command == "discover-sources":
        input_path = Path(args.input).resolve() if args.input else root / "tests" / "fixtures" / "source" / "sample_source.json"
        discovery = SourceDiscoveryService(settings, notion)
        print(discovery.discover(input_path))
        return 0

    if args.command == "extract-patterns":
        input_path = Path(args.input).resolve() if args.input else root / "runtime" / "exports" / "discovered_sources.json"
        extractor = PatternExtractorService(settings, codex)
        print(extractor.extract(input_path))
        return 0

    if args.command == "generate-briefs":
        input_path = Path(args.input).resolve() if args.input else root / "runtime" / "exports" / "pattern_signals.json"
        generator = BriefGeneratorService(settings, codex, notion)
        print(generator.generate(input_path))
        return 0

    if args.command == "compose-drafts":
        input_path = Path(args.input).resolve() if args.input else root / "runtime" / "exports" / "briefs.json"
        composer = DraftComposerService(settings, codex, notion)
        print(composer.compose(input_path))
        return 0

    if args.command == "run-source-pipeline":
        if not args.input:
            parser.error("--input report JSON path is required for run-source-pipeline")
        input_path = Path(args.input).resolve()
        service = SourcePipelineService(settings, notion, codex)
        print(service.run_from_report(input_path))
        return 0

    if args.command == "inspect-watchlist":
        input_path = Path(args.input).resolve() if args.input else root / "config" / "watchlists" / "instagram_watchers.seed.json"
        loader = WatchlistLoader(settings)
        print(loader.inspect(input_path, channel="instagram"))
        return 0

    if args.command == "ingest-instagram-reel":
        if not args.input:
            parser.error("--input reel URL is required for ingest-instagram-reel")
        service = LilysReelIngestService(settings, notion)
        result = service.ingest(args.input)
        print(_attach_pipeline_result(result, settings=settings, notion=notion, codex=codex))
        return 0

    if args.command == "ingest-url-with-lilys":
        if not args.input:
            parser.error("--input source URL is required for ingest-url-with-lilys")
        service = LilysUrlIngestService(settings, notion)
        result = service.ingest_url(
            args.input,
            source_type="youtube",
            author="@unknown",
            topic_hint=["youtube"],
            platform_hint=["website", "linkedin", "threads", "instagram", "line"],
            collection_method="api",
        )
        print(_attach_pipeline_result(result, settings=settings, notion=notion, codex=codex))
        return 0

    if args.command == "collect-website-watchlist":
        input_path = Path(args.input).resolve() if args.input else root / "config" / "watchlists" / "website_watchers.seed.json"
        collector = TextWatchlistCollectorService(settings, notion)
        result = collector.collect(input_path, channel="website")
        print(_attach_pipeline_result(result, settings=settings, notion=notion, codex=codex))
        return 0

    if args.command == "collect-website-url":
        if not args.input:
            parser.error("--input website URL is required for collect-website-url")
        collector = TextWatchlistCollectorService(settings, notion)
        result = collector.collect_from_url(args.input, channel="website", max_links_per_watcher=1)
        print(_attach_pipeline_result(result, settings=settings, notion=notion, codex=codex))
        return 0

    if args.command == "collect-linkedin-watchlist":
        input_path = Path(args.input).resolve() if args.input else root / "config" / "watchlists" / "linkedin_watchers.seed.json"
        collector = TextWatchlistCollectorService(settings, notion)
        result = collector.collect(input_path, channel="linkedin")
        print(_attach_pipeline_result(result, settings=settings, notion=notion, codex=codex))
        return 0

    if args.command == "collect-linkedin-url":
        if not args.input:
            parser.error("--input linkedin/public page URL is required for collect-linkedin-url")
        collector = TextWatchlistCollectorService(settings, notion)
        result = collector.collect_from_url(args.input, channel="linkedin", max_links_per_watcher=1)
        print(_attach_pipeline_result(result, settings=settings, notion=notion, codex=codex))
        return 0

    if args.command == "collect-youtube-watchlist":
        input_path = Path(args.input).resolve() if args.input else root / "config" / "watchlists" / "youtube_watchers.seed.json"
        collector = YouTubeWatchlistCollectorService(settings, notion)
        result = collector.collect(input_path)
        print(_attach_pipeline_result(result, settings=settings, notion=notion, codex=codex))
        return 0

    if args.command == "collect-youtube-channel":
        if not args.input:
            parser.error("--input youtube channel URL is required for collect-youtube-channel")
        collector = YouTubeWatchlistCollectorService(settings, notion)
        result = collector.collect_from_channel_url(args.input, max_videos_per_watcher=1)
        print(_attach_pipeline_result(result, settings=settings, notion=notion, codex=codex))
        return 0

    if args.command == "collect-instagram-watchlist":
        input_path = Path(args.input).resolve() if args.input else root / "config" / "watchlists" / "instagram_business_reel_watchers.seed.json"
        collector = InstagramWatchlistCollectorService(settings, notion)
        result = collector.collect(input_path)
        print(_attach_pipeline_result(result, settings=settings, notion=notion, codex=codex))
        return 0

    if args.command == "collect-instagram-profile":
        if not args.input:
            parser.error("--input instagram profile URL is required for collect-instagram-profile")
        collector = InstagramWatchlistCollectorService(settings, notion)
        result = collector.collect_from_profile_url(args.input, max_posts_per_watcher=1, max_reels_per_watcher=1)
        print(_attach_pipeline_result(result, settings=settings, notion=notion, codex=codex))
        return 0

    if args.command == "ingest-instagram-post":
        if not args.input:
            parser.error("--input post URL is required for ingest-instagram-post")
        service = InstagramPostIngestService(settings, notion)
        result = service.ingest(args.input)
        print(_attach_pipeline_result(result, settings=settings, notion=notion, codex=codex))
        return 0

    if args.command == "ingest-instagram-carousel":
        if not args.input:
            parser.error("--input carousel post URL is required for ingest-instagram-carousel")
        service = InstagramCarouselIngestService(settings, notion)
        result = service.ingest(args.input)
        print(_attach_pipeline_result(result, settings=settings, notion=notion, codex=codex))
        return 0

    browser = BrowserImageWorker(settings)
    orchestrator = Orchestrator(settings=settings, notion=notion, codex=codex, browser=browser, discord=discord)

    if args.command == "demo-run":
        print(orchestrator.scaffold_demo_run())
        return 0

    parser.error("Unknown command")
    return 2
