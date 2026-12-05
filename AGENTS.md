# AI Builder Brief

- Shares this repo between the written Daily AI Brief (`ai-builder-brief journal`) and the CastForge review/podcast pipeline (`ai-builder-brief run`).
- Background `launchd` daemons are retired — never start background services for this repo.
- Route local LLM, image, and TTS calls strictly through the loopback Quotaswitch gateway (`OPENAI_BASE_URL=http://127.0.0.1:18455/v1`, `OPENAI_API_KEY=quotaswitch-local`), never raw `sk-*` keys.
- Treat committed editions under `history/` as immutable records, and enforce `SOURCE_POLICY.md` (metadata-only storage; Reddit, social posts, and newsletters are discovery leads, never sole factual evidence).
