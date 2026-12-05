---
name: ai-builder-brief-publish
description: Prepare, publish (with explicit user approval), and verify Daily AI Builder Brief threads on X (@LifanBuilds) using render_x_thread.py and low-token fmu verification instead of repeated full DOM snapshot loops.
---

# AI Builder Brief Publishing (`@LifanBuilds`)

1. **Prepare locally:** Render and validate thread copy and media assets (`scripts/render_x_thread.py`, `scripts/generate_media_pack.py`), then present the exact text, attachments, and destination (`@LifanBuilds`) for explicit user approval before touching X.
2. **Publish idempotently:** Use one dedicated logged-in Chrome tab (`sessionLabel: "AI-Builder-Brief"`). Before posting or resuming after an error/timeout, run **one compact read** on `@LifanBuilds` (never repeated full-page DOM snapshots) to avoid duplicates.
3. **Verify cheaply:** Use a single `tab.evalValue()` projection extracting `[href*="/LifanBuilds/status/"]` IDs, first 80 chars, and media counts — or `tab.fetch()` with `ct0` CSRF header — instead of polling status pages. Record verified permalinks, run `cua.closeMyTabs()` only after verification completes, and run `/Users/lfan/Project/self-promoting/metrics/bin/metrics sync --fast` if tracking performance.
