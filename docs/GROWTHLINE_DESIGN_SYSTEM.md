# Growthline Design System

## Brand direction

`growthline` is positioned as a consulting company for branding, marketing, and growth operations.

The visual system should feel:

- strategic, not trendy
- sharp, not cold
- premium, not luxurious
- practical, not decorative
- structured, not minimal for its own sake

The core impression is:

`clear thinking that leads to commercial movement`

## Visual keywords

- editorial consulting
- decision support
- strategic audit
- grounded confidence
- warm authority
- modern Korean B2B

## Tone

- Speak like a firm that diagnoses and improves systems.
- Avoid startup neon aesthetics, crypto aesthetics, and generic SaaS gradients.
- Avoid influencer-style glam visuals.
- Prefer layouts that look reviewed, deliberate, and presentation-ready.

## Color system

Primary tokens:

- `Graphite`: `#12161c`
- `Ivory`: `#f7f3eb`
- `Copper`: `#b86b3e`
- `Sage`: `#6d7c68`
- `Slate`: `#31424f`
- `Mist`: `#ece5d7`
- `Charcoal`: `#201c18`

Usage rules:

- Graphite and charcoal anchor trust and consulting weight.
- Copper is the growth signal, not the whole brand.
- Sage supports “system” and “stability”.
- Backgrounds should stay warm and paper-like instead of pure white.

## Typography

Display:

- `MaruBuri`
- fallback: `Noto Serif KR`, `Georgia`, `serif`

UI / body:

- `Pretendard Variable`
- fallback: `Pretendard`, `SUIT Variable`, `SUIT`, `Noto Sans KR`, `sans-serif`

Rules:

- Headlines should feel editorial and intentional.
- Body text should be highly readable and operational.
- Labels and metadata should use tighter tracking and smaller caps.

## Layout principles

### Website

- Feels like a strategic memo or consulting note.
- Use strong headline blocks, audit cards, and decision panels.
- Sections should look like modular review cards, not blog paragraphs on white.

### LinkedIn

- Feels like a compressed boardroom note.
- Use strong hierarchy, short cards, and visible rhythm.
- The layout should communicate “distilled strategic viewpoint”.

### Instagram

- Feels like a premium diagnostic carousel.
- Each slide should be legible at a glance.
- Use large headlines, high contrast, and one clear point per card.
- Avoid clutter and cute illustration bias.

### Threads

- Feels like sharp public thinking.
- Darker, denser, cleaner.
- Cards should look like compact argument units.

### LINE

- Feels direct and useful.
- Compact, readable, message-first.

## Component language

Preferred components:

- hero note
- signal ribbon
- audit card
- proof card
- checklist block
- action rail
- CTA panel

Avoid:

- glassmorphism-heavy decoration
- soft pastel startup look
- abstract blobs without information purpose
- overly playful iconography

## Motion guidance

- Motion should be minimal and purposeful.
- Use reveal and emphasis, not delight for its own sake.
- Most exported HTML should remain static-first.

## Content styling rules

- Important sentences should read like diagnostic conclusions.
- Lists should look like evaluation criteria, not casual bullets.
- CTA sections should feel like a next decision, not a marketing shout.

## Implementation note

Renderer outputs should share the same brand tokens, while each channel gets its own composition rules.

That means:

- one content source
- one Growthline identity
- different channel-specific layouts
