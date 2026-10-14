# Multiplayer Tank Battle — report

Per-competition shipping + evidence log. **Do not** mix the other game into this file.

## How to use

For every change that affects this competition (especially each `main` push that posts to agx.cool), append an entry covering:

1. **Why** — goal / hypothesis / bug
2. **What changed** — runscript / config / process
3. **Data-driven results** — leaderboard, mbb or score, match outcomes
4. **Traces** — links or paths under `docs/tank/traces/` (`training.jsonl`, replay ids)

## Trace history index

| Date | Tip | Job / match ids | Files | Used for |
| --- | --- | --- | --- | --- |
| 2026-10-14 | v2 `f8bbf892a704` | `0d27dfa6-047c-4e37-89e2-bc817f90ea25` | `traces/2026-10-14_0d27dfa6-047c-4e37-89e2-bc817f90ea25_training.jsonl` | Version-2 baseline (seat 3): stars 4, early-center 0, faults 0/341 |
| 2026-10-14 | v2 `f8bbf892a704` | `e5598719-1d80-49cf-b0a7-813a0924a273` | `traces/2026-10-14_e5598719-1d80-49cf-b0a7-813a0924a273_training.jsonl` | Version-2 baseline (seat 0): stars 3, early-center deaths at 230 and 393, faults 0/207. Kill-gate match. |
| 2026-10-14 | v2 `f8bbf892a704` | `6e885711-5b5c-4424-813c-72d3f2c11591` | `traces/2026-10-14_6e885711-5b5c-4424-813c-72d3f2c11591_training.jsonl` | Version-2 baseline (seat 1): stars 4, early-center 0, faults 0/197 |
| 2026-10-14 | v2 `f8bbf892a704` | `2f764e42-f8c2-4211-b571-072d0d35cb05` | `traces/2026-10-14_2f764e42-f8c2-4211-b571-072d0d35cb05_training.jsonl` | Version-2 baseline (seat 3): stars 5, early-center 0, faults 0/261 |
| 2026-10-14 | v3 (this ship) | filled when the version-3 match export lands | `traces/` named `2026-10-14_<jobId>_training.jsonl` | Expert re-score of H1.0.x: early-center kill-gate vs 1/4, stars median ≥ 3, legal faults 0 |

Raw exports live in `traces/` (jsonl / json). Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-10-14 — H1.0.x ranked ship (`main` → agx.cool version 3)

- **Why:** Version 2 (H1.0+shield, `f8bbf892a704`) is scored on four matches. Kill-gate (any `died` with `tick < 400`) fired on **1/4**: `e5598719` seat 0 died at ticks 230 and 393, last cells `[10, 8]` and `[12, 10]` beside center `[10, 10]`, shield down and `skillCd` high. The other three matches had 0 early-center deaths (`0d27dfa6`, `6e885711`, `2f764e42`). Stars still worked: 4, 3, 4, 5 (**median 4**). Decision faults were **0** on all four (0/341, 0/207, 0/197, 0/261). This ship is the ranked answer to that roll-up. H1.1 stays parked.
- **What changed:** `tank/runscript.js` is H1.0.x from `dev` `c8cb4ef`, on top of the version-2 shield kit. `LOADOUT='shield'` is still emitted on `o.first`. Three gates:
  - Abort the star when naked (`skillCd > 0` and the shield effect is down) and a rival is within Chebyshev or manhattan 4, or a non-own shell is toward our cell or on the route to the star. The last-life + threat abort stays. A shield that is still up may take the star.
  - `hp <= 1` is critical even when `lives > 1`. Under fire: shield if ready, break line of sight, dodge, or wait. While critical, do not take the star, and do not walk a non-repair burst into the center. Repair may enter the center only when the shield is up or ready to pre-cast.
  - Pre-cast `useSkill()` before a go-burst that moves into center Chebyshev radius 4 when `skillCd === 0` and the shield is not already up.
  - `go` is not queued onto a cell a rival already occupies.
  Poker code is not part of this post.
- **Data-driven results:** First ranked H1, posted from this `main` tip with tank-only `./scripts/submit.sh tank`. Receipt (version number, `code_hash`, request id) is written here as soon as the confirm POST returns. Expert gate on the version-3 traces: early-center kill-gate **down from 1/4**, stars **median ≥ 3**, legal faults **0**.
- **Traces:** version-2 evidence files listed above. Version-3 `training.jsonl` (and `replay.json` when the job export exists) is committed under `docs/tank/traces/` with the job id in the filename.

### 2026-10-14 — H1.0+shield feedback ship (`main` → agx.cool)

- **Why:** Jacky/PA asked to post the H1.0+shield kit so agx.cool returns traces. The v0 controller walked onto the center and held it. This hypothesis is that answering the last life and incoming shells before a free shot, then taking the star in a burst of at most 4 goes and aborting that burst when the last life is under threat, cuts early center deaths without giving up star pickups, and that shield casts line up with `hit_taken` instead of eating the hit. Label: **H1.0 feedback ship**, not a final ranked claim. H1.1 (hold-fire / shieldUp gate) is not in this post.
- **What changed:** `tank/runscript.js` is the H1.0-shield kit from `dev` `7d8d1feb`. The official kit stays, so `LOADOUT='shield'` is still emitted on `o.first` via `onIdle(me, rivals, game)`. Gates: `BURST ≤ 4` go commands per decision; abort the star when lives left are ≤ 1 and a shell is incoming; passable tiles are only `.` and `g`; shells use `game.headings[dir]` (0..7) as `[dx, dy]`; hull movement is `me.face(0..3)` + `me.go(n)` from `me.hull` (0..3) and the hull cell; aim is `me.aimAt(x, y)`; idle is `me.wait(n)`; `me.useSkill()` only when `skillCd === 0` and the shield effect is not already up. A rival with no cell and no finite `x`/`y` stays unknown — that cell is not invented. Poker is not part of this post.
- **Data-driven results:** Posted from `main` `027db0bfd14a1b2c268b42bd5df2695864fb85c3` with tank-only `./scripts/submit.sh tank` (poker not posted). POST 202 `admission_checking` (`request_id` `63efe1d3-c3b9-508e-8fa2-f425fa7bbb37`, `source_sha256` `f8bbf892a70497348fd9b50378c350ab9c131c22acb40eff491a7a99f7a41865`); GET status `passed`; confirm POST 201 at 2026-10-14T08:39:13Z, version `2`, `code_hash_short` `f8bbf892a704`, entry `active`, `effective` `next_round`. Live match score is not in yet. This is not a ranked claim. When traces arrive, score them on:
  - star pickups
  - early center deaths
  - shield vs `hit_taken`
  - reject rate
- **Traces:** the four version-2 files in the index above. Counts: stars 4 / 3 / 4 / 5 (median 4); early-center kill-gate 1/4 on `e5598719`; decision faults 0 on every match.

### 2026-10-14 — v0 template bootstrap

- **Why:** Seed repo with official template runscript so `dev`/`main` workflow can start.
- **What changed:** Added `tank/runscript.js` from platform `example_code` (baselines under `tank/baselines/` for study).
- **Data-driven results:** Posted from `main` `7b461ec` as agx.cool tank version 1 (`request_id` `a61d1b64-c836-5a12-bc0b-7a471161ca0f`, admission `passed`). See `docs/MAINLOG.md`.
- **Traces:** none
