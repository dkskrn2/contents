# Instagram Watchlist Policy

## Purpose

Instagram is the primary discovery channel.
The watchlist is used to:

- collect high-signal caption and carousel sources
- extract hook, CTA, and layout patterns
- prioritize accounts with reusable educational content
- avoid low-signal vanity accounts

This watchlist is not for copying posts.
It is for signal extraction only.

## Selection Rules

Use a watcher if it satisfies most of the following:

- active in the last 14 to 30 days
- focused on marketing, branding, content, social media, business education, or growth
- has strong audience scale or strong engagement
- publishes captions or carousels that can be converted into structured text signals
- has enough public metadata to support repeat collection

Reject or demote a watcher when:

- the recent content mix is mostly reels or videos
- captions are too short to carry useful structure
- the account is mostly entertainment or reposted ad curation rather than reusable educational framing
- first-card OCR is weak or inconsistent

## Scoring Model

Watcher priority is determined by:

- `authority_score`
  - follower scale
  - brand or creator trust
  - repeated appearance in public rankings
- `engagement_score`
  - engagement rate where available
  - likes/comments where available
- `activity_score`
  - recent publishing cadence
- `relevance_score`
  - fit with branding, marketing, content systems, automation, growth
- `reusability_score`
  - how easily posts become briefs, blog drafts, Threads posts, LinkedIn posts, or LINE outputs

Recommended weighting:

- `0.30 relevance`
- `0.25 authority`
- `0.20 engagement`
- `0.15 activity`
- `0.10 reusability`

## Tiering

- `tier_1`
  - high authority and high engagement
  - scanned every run
- `tier_2`
  - useful niche specialists
  - scanned on a slower rotation
- `search_pool`
  - dynamic candidates from keyword or ranking discovery
  - promoted only after repeated quality checks

## Collection Policy

Instagram collection should be text-first and reference-first.

Collect:

- handle
- post URL
- post timestamp
- caption text
- hashtag block
- first-card or cover image URL
- carousel or reel type
- likes/comments if visible

Do not treat original media as reusable assets.
Media is collected only as:

- OCR input
- visual structure reference
- cover-text signal

Default media policy:

- `ocr_first_card`
- do not bulk-download all carousel slides by default

Preferred Instagram watcher profile:

- photo or carousel heavy
- clear first-card headline
- educational or framework-style posts
- caption text that still adds context

Avoid using video-first accounts as primary Instagram watchers unless a separate reel transcript or speech-to-text path is implemented.

## Recommended Initial Seeds

Seed file:

- [instagram_watchers.seed.json](c:/Users/dkskr/OneDrive/111/contents/config/watchlists/instagram_watchers.seed.json)

Initial sources used for seed selection:

- Hafi top Instagram marketing accounts, updated March 31, 2026
- Favikon top content marketing influencers, updated February 9, 2026
- Favikon top business influencers on Instagram, updated March 10, 2026

## Runtime Contract

The watchlist seed is configuration, not runtime state.

Expected path:

- `config/watchlists/instagram_watchers.seed.json`

Expected schema:

- [watcher_profile.schema.json](c:/Users/dkskr/OneDrive/111/contents/schemas/watcher_profile.schema.json)

Future collector flow:

1. load watchlist seeds
2. fetch recent public posts for each watcher
3. normalize to `SourceItem`
4. dedupe by URL and similarity
5. score sources
6. send top sources to pattern extraction

## Notes

- Instagram should not be the only source.
- YouTube transcript-first and website/RSS collectors remain valuable support channels.
- If Instagram access becomes unstable, keep the watchlist but fall back to ranking pages, public web pages, and manual capture.

Related watchlist files:

- [youtube_watchers.seed.json](c:/Users/dkskr/OneDrive/111/contents/config/watchlists/youtube_watchers.seed.json)
- [linkedin_watchers.seed.json](c:/Users/dkskr/OneDrive/111/contents/config/watchlists/linkedin_watchers.seed.json)
- [website_watchers.seed.json](c:/Users/dkskr/OneDrive/111/contents/config/watchlists/website_watchers.seed.json)
- [instagram_business_reel_watchers.seed.json](c:/Users/dkskr/OneDrive/111/contents/config/watchlists/instagram_business_reel_watchers.seed.json)
- [threads_watchers.seed.json](c:/Users/dkskr/OneDrive/111/contents/config/watchlists/threads_watchers.seed.json)
- [line_watchers.seed.json](c:/Users/dkskr/OneDrive/111/contents/config/watchlists/line_watchers.seed.json)
- [watchlist_registry.json](c:/Users/dkskr/OneDrive/111/contents/config/watchlists/watchlist_registry.json)

## Business Reel Watchers

Some Instagram accounts are valuable specifically because they match the target founder or solo-business education style, even when they are reel-first.

Those accounts should be tracked separately from static carousel and text-card watchers.

Use the dedicated seed file:

- [instagram_business_reel_watchers.seed.json](c:/Users/dkskr/OneDrive/111/contents/config/watchlists/instagram_business_reel_watchers.seed.json)

Important limitation:

- reel-first accounts are useful for idea sourcing and positioning patterns
- they are not fully processable by the current caption-first collector
- full value requires a future speech-to-text path for reel audio
