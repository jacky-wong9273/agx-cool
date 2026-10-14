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
| 2026-10-14 | `e5598719-1d80-49cf-b0a7-813a0924a273` (version 2, seat 0) | `traces/2026-10-14_e5598719-1d80-49cf-b0a7-813a0924a273_training.jsonl` | H1.0 follow-up: star pickups, early center deaths, shield vs `hit_taken`, faults, `blocked_tank` |
| 2026-10-14 | `6e885711-5b5c-4424-813c-72d3f2c11591` (version 2, seat 1) | `traces/2026-10-14_6e885711-5b5c-4424-813c-72d3f2c11591_training.jsonl` | H1.0 follow-up: same metrics |
| 2026-10-14 | `2f764e42-f8c2-4211-b571-072d0d35cb05` (version 2, seat 3) | `traces/2026-10-14_2f764e42-f8c2-4211-b571-072d0d35cb05_training.jsonl` | H1.0 follow-up: same metrics |

Raw exports live in `traces/` (jsonl / json). Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-10-14 — three more H1.0 version-2 traces

- **Why:** The first version-2 match (`0d27dfa6-047c-4e37-89e2-bc817f90ea25`) is already scored. These are the next finished matches on the same tip, for the H1.0.x / H1.1 read. No strategy change.
- **What changed:** This note and three training exports. `tank/runscript.js` and `poker/` were not edited.
- **Skipped:** `0d27dfa6-047c-4e37-89e2-bc817f90ea25` (created 08:40Z). Not re-exported here.
- **Tip check:** each export’s metadata `source_hash` is `f8bbf892a70497348fd9b50378c350ab9c131c22acb40eff491a7a99f7a41865` and `version_id` is `fd557b0e-523b-4e3c-a532-c87a53191626` (version 2). Counts use the same rules as that first match: star pickups are `["pickup","star"]`; an early center death is a `died` event with `tick < 400` (the cell on that tick is the respawn cell, so the last prior cell is noted); a shield cast is a `skill` command, matched to `hit_taken` within ±10 ticks; decision fault rate is `fault` true over decision rows; `blocked_tank` rejects are `["rejected","go","blocked_tank"]` events. **Kill-gate** here means that early-center count is greater than zero. This is not a ranked claim.

| Job | Created | Seat | Place | Score | Stars | Early center died (tick < 400) | Shield casts with `hit_taken` ±10 | Decision faults | `go` / `blocked_tank` | Kill-gate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `e5598719-1d80-49cf-b0a7-813a0924a273` | 08:45Z | 0 | 4th of 4 | 0 | 3 (488, 509, 581) | 2 (230, 393) | 3/4 | 0/207 | 3 events / 85 `go` | fires |
| `6e885711-5b5c-4424-813c-72d3f2c11591` | 08:50Z | 1 | 2nd of 4 | 0.6667 | 4 (220, 734, 792, 829) | 0 (death at 659) | 3/4 | 0/197 | 0 / 196 `go` | no |
| `2f764e42-f8c2-4211-b571-072d0d35cb05` | 08:55Z | 3 | 2nd of 4 | 0.6667 | 5 (438, 567, 615, 676, 725) | 0 (deaths at 494, 808) | 2/4 | 0/261 | 7 events / 147 `go` | no |

- **`e5598719`:** reason `last_standing`, 708 steps, winner seat 2. Last cells before the early deaths were `[10, 8]` at tick 199 and `[12, 10]` at tick 360 (center cell `[10, 10]`). Skill casts at 120, 310, 488, and 610. Hits inside ±10: tick 128 (shield up, cast 120), tick 302 (no shield, cast 310), tick 490 (shield up, cast 488). Cast 610 has none. 14 `hit_taken` events; 3 sit inside a cast window; 3/14 occurred with the shield effect already up (ticks 128, 324, 490). Issued commands 463, all equal to `applied_action`. `blocked_tank` ticks 120, 324, 568 (3/463 commands, 3/85 `go`). File sha256 `1d939ad7cb1276eecf00aa47e7fda7af643c852df602668d1b017526ab88ccb5` (162126 bytes). Export rows 207, decision-bytes sha256 `644a4a3fbab2f19d72fdbb6d55b6a594a6bf4c09ab1e5eb8b40a7ac549fd8888`.
- **`6e885711`:** reason `last_standing`, 910 steps, winner seat 2. The only death is tick 659; last cell before it was `[10, 14]` at tick 628. Skill casts at 151, 330, 531, and 829. Hits inside ±10: ticks 153 (shield up) and 157 (no shield) around cast 151, tick 321 (no shield, cast 330), tick 833 (shield up, cast 829). Cast 531 has none. 11 `hit_taken`; 4 sit inside a cast window; 2/11 occurred with the shield effect already up. Issued commands 517, all equal to `applied_action`. No `blocked_tank` rejects. File sha256 `c61172a379eafce8628b171422f25d72f98cffec2157e757a512ea1f4eb98060` (162816 bytes). Export rows 197, decision-bytes sha256 `0e529f604a51e1114a38a2309ff3bf851f6bfbc604bcd1d64ea893e8c179c411`.
- **`2f764e42`:** reason `last_standing`, 924 steps, winner seat 0. Deaths at 494 and 808; last cells before them were `[12, 9]` at tick 463 and `[14, 9]` at tick 765. Skill casts at 174, 360, 542, and 872. Hits inside ±10: tick 176 (shield up, cast 174) and tick 546 (shield up, cast 542). Casts 360 and 872 have none. 9 `hit_taken`; 2 sit inside a cast window; both of those, and 2/9 overall, occurred with the shield effect already up. Issued commands 613, all equal to `applied_action`. `blocked_tank` ticks 228, 456 (three), 461, and 761 (two): 7/613 commands, 7/147 `go`. File sha256 `3062145fdf3c7d15baf911806167f7cf337addb33ffc0b1ed6f58dd7f22ada7d` (215776 bytes). Export rows 261, decision-bytes sha256 `88926d1df00937801d474d188774a2f76c3032eeee8b065c67a34a7d436ab747`.
- **Traces:** the three files under `docs/tank/traces/` named above.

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
