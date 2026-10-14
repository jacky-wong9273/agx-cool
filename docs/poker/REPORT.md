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
| 2026-10-14 | `bbbcf543-8bab-4213-93d2-679e30149ace` | `traces/2026-10-14_bbbcf543-8bab-4213-93d2-679e30149ace_training.jsonl` | H1-v2 feedback tip vs T30 |

Raw exports live in `traces/` (jsonl / json). Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-10-14 — H1-v2 feedback tip (agx version 3, git `main` still T30)

- **Why:** Expert asked for a `dev` match of H1-v2. Gate: legal faults 0 and mbb ≫ T30 **−363.542** mbb/hand. Temporary live tip only — do not treat this as a `main` ship.
- **What changed:** Posted `poker/runscript.js` from `dev` @ `239956b` via `POST /competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/submissions` (202 `admission_checking` → passed → **201**). Notes: `H1-v2 feedback tip from 239956b (dev match; git main still T30)`. `tank/` untouched. Git `main` not updated.
- **Live tip:** version **3**, `request_id` `e5961160-277c-55db-900a-5038b3753e1b`, `code_hash` `f11ce8d102c512d43f44e526f69050cabf27e346823507e2cbed12dba58e5525` (`f11ce8d102c5`). `GET /me/competitions/.../versions` shows version 3 active (`current_version`).
- **Data-driven results:** Job `bbbcf543-8bab-4213-93d2-679e30149ace` succeeded 2026-10-14T08:50:34Z, seat 1, 240 hands. Trace: **0/252** legal faults (rate 0; engine `faults[1]=0`). **+258.333 mbb/hand** (net +6200; `6200/(240×100)×1000`). Rank 2/6. Delta vs T30: **+621.875** mbb/hand. Returned actions: fold 222, check 18, raise 8, allin 4 (shove ~1.6% vs T30 ~19%); 18 postflop decisions.
- **Gate:** **pass** — legal faults 0 and +258.333 ≫ −363.542. Still a temporary feedback tip; git `main` poker runscript remains T30 (`e963c3bb…` on `origin/main`).
- **Traces:** `docs/poker/traces/2026-10-14_bbbcf543-8bab-4213-93d2-679e30149ace_training.jsonl`

### 2026-10-14 — H1-v2 premium jam (`dev` only)

- **Why:** T30 scored **−363 mbb/hand** (0 legal faults) and shoved ~**19%**, including speculative 100bb jams. `p > 0.30` → jam is too loose. See `docs/poker/LEARN_T30.md` (match `22b9d6d5-69a6-4f9a-b683-28a7928e5660`).
- **What changed:** `poker/runscript.js` on `dev` is **H1-v2**. Premium jam only (QQ+/AK). Medium band (77–JJ, AQ, AJs+, KQs) opens `to=clamp(300)` and does not jam. Facing a raise: jam/call premium, else fold. Postflop all-in only trips+ or short-SPR top pair+; otherwise check/fold/call. `tank/` untouched. Not merged to `main`.
- **Smoke:** unopened AA/AK → `{type:'allin'}`; unopened JJ → `{type:'raise', to:300}`; 72o and JTo facing a raise → `{type:'fold'}`.
- **Gate:** no `main` ship until a `dev` match mbb is better than T30 (−363). Live `main` tip stays T30.
- **Data-driven results:** None yet — `dev` only, not posted to agx.cool.
- **Traces:** learn note cites `docs/poker/traces/2026-10-14_22b9d6d5-69a6-4f9a-b683-28a7928e5660_training.jsonl` (not on this branch).

### 2026-10-14 — H1 connector gate `rLo>=2` (`dev`)

- **Why:** Expert verified H1 on `dev` at `00c5991`. Suited connectors still used `rLo>=3`; patch to `rLo>=2` (54s+). Rest of Probabilistic TAG H1 stays.
- **What changed:** `poker/runscript.js` wide chart uses `rHi-rLo===1 && rLo>=2`. H1 = deterministic TAG shell; mix next after metrics; connectors gate is `rLo>=2` after this patch. Split poker/tank docs brought from `7b461ec`.
- **Data-driven results:** None — `dev` only, not posted to agx.cool.
- **Traces:** none

### 2026-10-14 — v0 template bootstrap

- **Why:** Seed repo with official template runscript so `dev`/`main` workflow can start.
- **What changed:** Added `poker/runscript.js` from platform `example_code` (baselines under `poker/baselines/` for study).
- **Data-driven results:** None yet — not posted to agx.cool.
- **Traces:** none
