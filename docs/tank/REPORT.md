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
| 2026-10-14 | `e5598719` (expert 4-match v2 roll-up; kill-gate 1/4, seat 0) | not stored in `traces/` | H1.0.x naked-center gates |

Raw exports live in `traces/` (jsonl / json). Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-10-14 — H1.0.x (`dev`)

- **Why:** Expert call from 4 v2 traces. Kill-gate fired 1/4 on match `e5598719` seat 0: early center deaths while `skillCd` was high, naked at or near the center with rivals. Stars still worked under H1.0-shield. H1.1 (shield-dump fire) stays parked. These three gates are the `dev` response to that roll-up.
- **What changed:** `tank/runscript.js` policy is H1.0.x on top of H1.0-shield. The official kit is unchanged, so `LOADOUT='shield'` is still emitted on `o.first`. Still `me.face(0..3)` + `me.go(n)`, `BURST ≤ 4`, passable `.` and `g`, shells via `game.headings[dir]` as `[dx, dy]`, `me.aimAt` then `me.fire()`, `me.useSkill()` only when `skillCd === 0`.
  - Abort the star when naked (`skillCd > 0` and the shield effect is down) and a rival is within Chebyshev or manhattan 4, or a non-own shell is toward our cell or on the route to the star. The last-life + threat abort stays. A shield that is still up may take the star.
  - `hp <= 1` is critical even when `lives > 1`. Under fire: shield if ready, break line of sight, dodge, or wait. While critical, do not take the star, and do not walk a non-repair burst into the center. Repair may enter the center only when the shield is up or ready to pre-cast.
  - Pre-cast `useSkill()` before a go-burst that moves into center Chebyshev radius 4 when `skillCd === 0` and the shield is not already up.
  - `go` is not queued onto a cell a rival already occupies (`cell` and floored `x,y`).
- **Data-driven results:** No new posting. This is not on `main`, not sent to agx.cool, and not a ranked result. The evidence for the change is the expert 4-match roll-up (kill-gate 1/4 on match `e5598719` seat 0; stars still worked). Next traces should still be scored on star pickups, early center deaths, and shield vs `hit_taken`.
- **Traces:** match `e5598719` cited from the expert roll-up. No new export under `docs/tank/traces/`.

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
