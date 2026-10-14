# Multiplayer Tank Battle — report

Per-competition shipping + evidence log. **Do not** mix the other game into this file.

## How to use

For every change that affects this competition (especially each `main` push that posts to agx.cool), append an entry covering:

1. **Why** — goal / hypothesis / bug
2. **What changed** — runscript / config / process
3. **Data-driven results** — leaderboard, mbb or score, match outcomes
4. **Traces** — links or paths under `docs/tank/traces/` (`training.jsonl`, replay ids)

## Trace history index

| Date | Job / match ids | Files | Used for |
| --- | --- | --- | --- |
| — | — | — | — |

Raw exports live in `traces/` (jsonl / json). Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-10-14 — H1.0+shield feedback ship (`main` → agx.cool)

- **Why:** Jacky/PA asked to post the H1.0+shield kit so agx.cool returns traces. The v0 controller walked onto the center and held it. This hypothesis is that answering the last life and incoming shells before a free shot, then taking the star in a burst of at most 4 goes and aborting that burst when the last life is under threat, cuts early center deaths without giving up star pickups, and that shield casts line up with `hit_taken` instead of eating the hit. Label: **H1.0 feedback ship**, not a final ranked claim. H1.1 (hold-fire / shieldUp gate) is not in this post.
- **What changed:** `tank/runscript.js` is the H1.0-shield kit from `dev` `7d8d1feb`. The official kit stays, so `LOADOUT='shield'` is still emitted on `o.first` via `onIdle(me, rivals, game)`. Gates: `BURST ≤ 4` go commands per decision; abort the star when lives left are ≤ 1 and a shell is incoming; passable tiles are only `.` and `g`; shells use `game.headings[dir]` (0..7) as `[dx, dy]`; hull movement is `me.face(0..3)` + `me.go(n)` from `me.hull` (0..3) and the hull cell; aim is `me.aimAt(x, y)`; idle is `me.wait(n)`; `me.useSkill()` only when `skillCd === 0` and the shield effect is not already up. A rival with no cell and no finite `x`/`y` stays unknown — that cell is not invented. Poker is not part of this post.
- **Data-driven results:** Posted from `main` `027db0bfd14a1b2c268b42bd5df2695864fb85c3` with tank-only `./scripts/submit.sh tank` (poker not posted). POST 202 `admission_checking` (`request_id` `63efe1d3-c3b9-508e-8fa2-f425fa7bbb37`, `source_sha256` `f8bbf892a70497348fd9b50378c350ab9c131c22acb40eff491a7a99f7a41865`); GET status `passed`; confirm POST 201 at 2026-10-14T08:39:13Z, version `2`, `code_hash_short` `f8bbf892a704`, entry `active`, `effective` `next_round`. Live match score is not in yet. This is not a ranked claim. When traces arrive, score them on:
  - star pickups
  - early center deaths
  - shield vs `hit_taken`
  - reject rate
- **Traces:** none yet (`docs/tank/traces/`).

### 2026-10-14 — v0 template bootstrap

- **Why:** Seed repo with official template runscript so `dev`/`main` workflow can start.
- **What changed:** Added `tank/runscript.js` from platform `example_code` (baselines under `tank/baselines/` for study).
- **Data-driven results:** Posted from `main` `7b461ec` as agx.cool tank version 1 (`request_id` `a61d1b64-c836-5a12-bc0b-7a471161ca0f`, admission `passed`). See `docs/MAINLOG.md`.
- **Traces:** none
