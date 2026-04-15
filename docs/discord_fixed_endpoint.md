# Discord Fixed Endpoint

`trycloudflare.com` quick tunnel is temporary. For a fixed Discord Interactions endpoint, run the interaction server as a hosted web service.

## Render blueprint

This repository now includes [render.yaml](/c:/Users/dkskr/OneDrive/111/contents/render.yaml) and a dedicated entrypoint at [scripts/run_discord_interactions_server.py](/c:/Users/dkskr/OneDrive/111/contents/scripts/run_discord_interactions_server.py).

Deploy the web service, then set these environment variables in Render:

- `DISCORD_PUBLIC_KEY`
- `DISCORD_BOT_TOKEN`
- `DISCORD_APPLICATION_ID`
- `DISCORD_APPROVAL_CHANNEL_ID`
- `DISCORD_APPROVAL_CHANNEL_NAME`
- `NOTION_TOKEN`
- `NOTION_VERSION`
- `NOTION_CONTENT_ITEMS_DATA_SOURCE_ID`

Optional but recommended:

- `NOTION_SOURCE_ITEMS_DATA_SOURCE_ID`
- `NOTION_BRIEFS_DATA_SOURCE_ID`
- `NOTION_ASSETS_DATA_SOURCE_ID`
- `NOTION_PUBLISH_ATTEMPTS_DATA_SOURCE_ID`
- `NOTION_FAILURES_DATA_SOURCE_ID`
- `NOTION_EXPERIMENTS_DATA_SOURCE_ID`

After deployment:

1. Open the Render service URL.
2. Confirm `GET /healthz` returns `{"status":"ok",...}`.
3. In Discord Developer Portal, set `Interactions Endpoint URL` to:

`https://<your-render-domain>/discord/interactions`

## Why this works

- Render provides a stable HTTPS URL.
- The server now respects Render's `PORT` environment variable.
- Approval updates can recover the matching Notion page from the remote `Content Items` data source even if no local cache exists.
