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

### 2026-10-14 — T30 blindfold 30% split → main (landed)

- **Why:** Jacky override — try trivial winprob split live on agx.cool before H1; future H1 builds on probabilistic all-in by strength/street.
- **What changed:** `poker/runscript.js` on `main` (`23e4a71ce4b3c50243f163160753fb516a0d0336`). Proxy winprob `p` (O(1), no Monte-Carlo): preflop = p4Preflop-style score/20; postflop = p4Strength-style made+draw. `p <= 0.30` → fold or check only (never call/bet/raise/allin); `p > 0.30` → `{type:'allin'}` if `allin` is legal, else safeLegal. Locks: always `{type}`; emit `allin` (not `all_in`); empty `legal` → check/fold/call/allin else `{type:'check'}`; no cross-rotation memory.
- **Data-driven results:** Landed on `main` in `23e4a71ce4b3c50243f163160753fb516a0d0336` (docs `0a768a5a66a2e4b94d1061970e73712d838488cd`). POST 202 `admission_checking` (`request_id` `a25a08d1-dc90-5c17-b7cc-92c5fa5447c5`, `source_sha256` `e963c3bb47f82adb8648b33ea97525a0f3bf4d4e08de324b7c3493038d5fe4e7`); status `passed`; confirm POST 201 at 2026-10-14T08:24:08Z, version `2`, `code_hash_short` `e963c3bb47f8`, entry `active`, `effective` `next_round`. Live match score still pending.
- **Traces:** none yet (pending live score)

### 2026-10-14 — H1 deterministic TAG shell on `dev`

- **Why:** First Jacky green-light experiment — Probabilistic TAG path; ship preflop chart first, get clamp/legal feedback before mix freqs.
- **What changed:** `poker/runscript.js` on `dev` at `00c5991` (tight/wide charts, premium 3bet, postflop passive). Label: **deterministic TAG shell**. Connectors one-liner: `rLo>=2` (`84f2a33`). Left on `dev` only; not copied onto this `main` ship.
- **Data-driven results:** Pending — await `dev` match / JSONL. Kill thresholds: legal failures >0 on happy path; clamp rate >5% on raise acts → fix sizing before strategy claims.
- **Traces:** none yet (`docs/poker/traces/`)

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
