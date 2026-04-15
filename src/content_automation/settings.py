from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import os

from .paths import RuntimePaths, build_paths


def load_env_file(path: Path) -> None:
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, value = stripped.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip())


@dataclass(frozen=True)
class Settings:
    app_env: str
    timezone: str
    notion_token: str
    notion_parent_page_id: str
    notion_version: str
    notion_source_items_data_source_id: str
    notion_briefs_data_source_id: str
    notion_content_items_data_source_id: str
    notion_assets_data_source_id: str
    notion_publish_attempts_data_source_id: str
    notion_failures_data_source_id: str
    notion_experiments_data_source_id: str
    discord_bot_token: str
    discord_application_id: str
    discord_public_key: str
    discord_guild_id: str
    discord_approval_channel_id: str
    discord_approval_channel_name: str
    discord_interactions_host: str
    discord_interactions_port: int
    discord_interactions_path: str
    codex_cli_mode: str
    codex_cli_command: str
    codex_cli_timeout_seconds: int
    chrome_user_data_dir: Path
    chrome_profile_directory_name: str
    chrome_remote_debug_port: int
    chrome_profile_dir: Path
    chrome_download_dir: Path
    asset_hosting_provider: str
    asset_hosting_bucket: str
    asset_hosting_base_url: str
    instagram_access_token: str
    threads_access_token: str
    linkedin_access_token: str
    line_access_token: str
    website_publish_endpoint: str
    harness_fail_codex: bool
    harness_fail_browser: bool
    harness_fail_discord: bool
    harness_fail_publish: str
    paths: RuntimePaths


def env_flag(name: str, default: str = "0") -> bool:
    return os.getenv(name, default).strip().lower() in {"1", "true", "yes", "on"}


def load_settings(root: Path) -> Settings:
    load_env_file(root / "config" / ".env")
    paths = build_paths(root)
    return Settings(
        app_env=os.getenv("APP_ENV", "local"),
        timezone=os.getenv("APP_TIMEZONE", "Asia/Seoul"),
        notion_token=os.getenv("NOTION_TOKEN", ""),
        notion_parent_page_id=os.getenv("NOTION_PARENT_PAGE_ID", ""),
        notion_version=os.getenv("NOTION_VERSION", "2026-03-11"),
        notion_source_items_data_source_id=os.getenv("NOTION_SOURCE_ITEMS_DATA_SOURCE_ID", ""),
        notion_briefs_data_source_id=os.getenv("NOTION_BRIEFS_DATA_SOURCE_ID", ""),
        notion_content_items_data_source_id=os.getenv("NOTION_CONTENT_ITEMS_DATA_SOURCE_ID", ""),
        notion_assets_data_source_id=os.getenv("NOTION_ASSETS_DATA_SOURCE_ID", ""),
        notion_publish_attempts_data_source_id=os.getenv("NOTION_PUBLISH_ATTEMPTS_DATA_SOURCE_ID", ""),
        notion_failures_data_source_id=os.getenv("NOTION_FAILURES_DATA_SOURCE_ID", ""),
        notion_experiments_data_source_id=os.getenv("NOTION_EXPERIMENTS_DATA_SOURCE_ID", ""),
        discord_bot_token=os.getenv("DISCORD_BOT_TOKEN", ""),
        discord_application_id=os.getenv("DISCORD_APPLICATION_ID", ""),
        discord_public_key=os.getenv("DISCORD_PUBLIC_KEY", ""),
        discord_guild_id=os.getenv("DISCORD_GUILD_ID", ""),
        discord_approval_channel_id=os.getenv("DISCORD_APPROVAL_CHANNEL_ID", ""),
        discord_approval_channel_name=os.getenv("DISCORD_APPROVAL_CHANNEL_NAME", ""),
        discord_interactions_host=os.getenv("DISCORD_INTERACTIONS_HOST", "0.0.0.0"),
        discord_interactions_port=int(os.getenv("PORT", os.getenv("DISCORD_INTERACTIONS_PORT", "8787"))),
        discord_interactions_path=os.getenv("DISCORD_INTERACTIONS_PATH", "/discord/interactions"),
        codex_cli_mode=os.getenv("CODEX_CLI_MODE", "stub"),
        codex_cli_command=os.getenv("CODEX_CLI_COMMAND", "codex"),
        codex_cli_timeout_seconds=int(os.getenv("CODEX_CLI_TIMEOUT_SECONDS", "180")),
        chrome_user_data_dir=Path(
            os.getenv(
                "CHROME_USER_DATA_DIR",
                str(Path.home() / "AppData" / "Local" / "Google" / "Chrome" / "User Data"),
            )
        ),
        chrome_profile_directory_name=os.getenv("CHROME_PROFILE_DIRECTORY_NAME", "Default"),
        chrome_remote_debug_port=int(os.getenv("CHROME_REMOTE_DEBUG_PORT", "9222")),
        chrome_profile_dir=Path(os.getenv("CHROME_PROFILE_DIR", str(paths.browser_profile))),
        chrome_download_dir=Path(os.getenv("CHROME_DOWNLOAD_DIR", str(paths.downloads))),
        asset_hosting_provider=os.getenv("ASSET_HOSTING_PROVIDER", ""),
        asset_hosting_bucket=os.getenv("ASSET_HOSTING_BUCKET", ""),
        asset_hosting_base_url=os.getenv("ASSET_HOSTING_BASE_URL", ""),
        instagram_access_token=os.getenv("INSTAGRAM_ACCESS_TOKEN", ""),
        threads_access_token=os.getenv("THREADS_ACCESS_TOKEN", ""),
        linkedin_access_token=os.getenv("LINKEDIN_ACCESS_TOKEN", ""),
        line_access_token=os.getenv("LINE_ACCESS_TOKEN", ""),
        website_publish_endpoint=os.getenv("WEBSITE_PUBLISH_ENDPOINT", ""),
        harness_fail_codex=env_flag("HARNESS_FAIL_CODEX"),
        harness_fail_browser=env_flag("HARNESS_FAIL_BROWSER"),
        harness_fail_discord=env_flag("HARNESS_FAIL_DISCORD"),
        harness_fail_publish=os.getenv("HARNESS_FAIL_PUBLISH", ""),
        paths=paths,
    )
