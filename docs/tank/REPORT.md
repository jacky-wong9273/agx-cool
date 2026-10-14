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

### 2026-10-14 — H1.0-shield (`dev`)

- **Why:** Jacky green-lit H1.0-shield after the tank template smoke passed. Intent is survival on the last life, then an answer to an incoming shell, then a free shot, then the star in a short burst, then supply or wait. The v0 controller walked onto the center and held it; this hypothesis is that short bursts plus a last-life abort cut early center deaths without giving up star pickups, and that shield casts line up with `hit_taken` instead of eating the hit.
- **What changed:** `tank/runscript.js` policy is H1.0-shield. The official kit stays, so `LOADOUT='shield'` is still emitted on `o.first`. Gates: `BURST ≤ 4` go commands per decision; abort the star when the last life is under threat; passable tiles are only `.` and `g`; shells use `game.headings[dir]` (0..7) as `[dx, dy]`; `me.useSkill()` only when `skillCd === 0`. Hull movement is `me.face(0..3)` + `me.go(n)` from `me.hull` (0..3) and the hull cell. Aim is `me.aimAt(tgt.x, tgt.y)`; idle is `me.wait(n)`.
- **Data-driven results:** None — `dev` only, not posted to agx.cool. Next traces should be scored on:
  - star pickups
  - early center deaths
  - shield vs `hit_taken`
- **Traces:** none

### 2026-10-14 — v0 template bootstrap

- **Why:** Seed repo with official template runscript so `dev`/`main` workflow can start.
- **What changed:** Added `tank/runscript.js` from platform `example_code` (baselines under `tank/baselines/` for study).
- **Data-driven results:** None yet — not posted to agx.cool.
- **Traces:** none
