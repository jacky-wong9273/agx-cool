# Multiplayer Texas Hold'em — report

Per-competition shipping + evidence log. **Do not** mix the other game into this file.

## How to use

For every change that affects this competition (especially each `main` push that posts to agx.cool), append an entry covering:

1. **Why** — goal / hypothesis / bug
2. **What changed** — runscript / config / process
3. **Data-driven results** — leaderboard, mbb or score, match outcomes
4. **Traces** — links or paths under `docs/poker/traces/` (`training.jsonl`, replay ids)

## Trace history index

| Date | Job / match ids | Files | Used for |
| --- | --- | --- | --- |
| — | — | — | — |

Raw exports live in `traces/` (jsonl / json). Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-10-14 — blindfold all-in TEST (not H1)

- **Why:** Probe deterministic opponents with a legal always-shove before any H1 ship.
- **What changed:** `poker/runscript.js` returns `{type:'allin'}` when `legal` contains `allin`; otherwise `safeLegal` uses `clampTo` / `canRaise` for a max bet or raise, and calls only if already committed or pot odds are trivial, else folds.
- **Data-driven results:** version 1 created. POST 202 `admission_checking` at 2026-10-14T07:55:14Z (`request_id` `fb46e3e7-ee8b-50ea-a44d-5ef5a08f0211`, `source_sha256` `21ab37b62bedc9f087dc65cc49379d7ad6c7658d3f78dc83aa7feb6767ae29c0`); status `passed`; confirm POST 201 at 2026-10-14T07:55:27Z, version `1`, `code_hash_short` `21ab37b62bed`, entry `active`, `effective` `next_round`. Match results not in yet.
- **Traces:** none yet

### 2026-10-14 — v0 template bootstrap

- **Why:** Seed repo with official template runscript so `dev`/`main` workflow can start.
- **What changed:** Added `poker/runscript.js` from platform `example_code` (baselines under `poker/baselines/` for study).
- **Data-driven results:** None yet — not posted to agx.cool.
- **Traces:** none
