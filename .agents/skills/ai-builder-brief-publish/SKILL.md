---
name: ai-builder-brief-publish
description: Prepare, publish (with explicit user approval), and verify Daily AI Builder Brief threads on X (@LifanBuilds) using render_x_thread.py and low-token fmu verification instead of repeated full DOM snapshot loops.
---

# AI Builder Brief Publishing (`@LifanBuilds`)

Standardizes daily X thread publishing and post-publish verification in `/Users/lfan/Project/ai-builder-brief` while cutting `x.com` browser token overhead.

## 1. Pre-Publish Preparation

1. Follow `AGENTS.md` and `SOURCE_POLICY.md` (metadata-only storage; treat `history/` editions as immutable; route local LLM/image/TTS calls strictly through Quotaswitch `http://127.0.0.1:18455/v1`).
2. Render and validate the thread & media assets locally (`scripts/render_x_thread.py`, `scripts/generate_media_pack.py`) before touching X.
3. Present the exact thread text, media attachments, and destination (`@LifanBuilds`) for explicit user approval before posting.

## 2. Publishing & Idempotent Resume

- Use one dedicated logged-in Chrome tab (`sessionLabel: "AI-Builder-Brief"`).
- Before posting or resuming after an error/timeout, check existing tweets on `@LifanBuilds` via **one compact read** (never repeated full-page DOM snapshots) so no post is duplicated.
- Never run background `launchd` daemons for `ai-builder-brief`.

## 3. Low-Token Verification Fast Path

Instead of polling `/LifanBuilds/status/<id>` via repeated DOM snapshots:

- Use a single targeted `tab.evalValue()` projection on the open `x.com` tab (extracting only `[href*="/LifanBuilds/status/"]` IDs, first 80 chars, and media attachment counts) or `tab.fetch()` (Tier 3 in-page authenticated request with `ct0` CSRF header).
- Record verified live permalinks, run `cua.closeMyTabs()` only after full verification is complete, and trigger `/Users/lfan/Project/self-promoting/metrics/bin/metrics sync --fast` if tracking post performance.
