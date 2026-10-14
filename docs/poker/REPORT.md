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
- **Data-driven results:** pending the agx.cool version and the next poker round.
- **Traces:** none yet

### 2026-10-14 — v0 template bootstrap

- **Why:** Seed repo with official template runscript so `dev`/`main` workflow can start.
- **What changed:** Added `poker/runscript.js` from platform `example_code` (baselines under `poker/baselines/` for study).
- **Data-driven results:** None yet — not posted to agx.cool.
- **Traces:** none
