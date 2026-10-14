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
| 2026-10-14 | v6 `20c1914c63ea` | `7a873244-d5c5-44cc-8274-27ce7334c137` | `traces/2026-10-14_v6_7a873244-d5c5-44cc-8274-27ce7334c137_*` | Version 5 gate pass, seat 2: stars 8, place 1st, kills 5, hit 19/45, early death tick 242, wait 21.0%, faults 0/214 |
| 2026-10-14 | v6 `20c1914c63ea` | `0fb4a326-a14e-443e-a250-7975a4b1c5fb` | `traces/2026-10-14_v6_0fb4a326-a14e-443e-a250-7975a4b1c5fb_*` | Version 5 gate pass, seat 2: stars 13, place 1st, kills 6, hit 15/39, early death tick 299, wait 14.0%, faults 0/200 |
| 2026-10-14 | v6 `20c1914c63ea` | `5763ebf1-4f56-43c0-b438-3e9057a0ca9d` | `traces/2026-10-14_v6_5763ebf1-4f56-43c0-b438-3e9057a0ca9d_*` | Version 5 gate pass, seat 2: stars 5, place 1st, kills 2, hit 9/45, early `died` 0, wait 34.9%, faults 0/241 |
| 2026-10-14 | v3 `4feadae11754` | `085e7fd3-c0d6-497e-8003-548378fc88cc` | `traces/2026-10-14_v3_4feadae11754_085e7fd3-c0d6-497e-8003-548378fc88cc_*` | Version 3 gate miss, seat 2: stars 1, early death tick 352, faults 0/271 |
| 2026-10-14 | v3 `4feadae11754` | `7b9315ca-b560-4108-8d83-b0b52cb243b8` | `traces/2026-10-14_v3_4feadae11754_7b9315ca-b560-4108-8d83-b0b52cb243b8_*` | Version 3 gate miss, seat 2: stars 1, early deaths 0, wait-only 86%, idle t596–1200 at `[4,17]`, faults 0/467 |
| 2026-10-14 | v3 `4feadae11754` | `f7e29dc2-1f48-4379-be89-ddd3736ac237` | `traces/2026-10-14_v3_4feadae11754_f7e29dc2-1f48-4379-be89-ddd3736ac237_*` | Version 3 gate miss, seat 0: stars 4, early death tick 384, faults 0/246 |
| 2026-10-14 | v3 `4feadae11754` | `8f76e226-fe63-469b-8dde-238b8a1ab63e` | `traces/2026-10-14_v3_4feadae11754_8f76e226-fe63-469b-8dde-238b8a1ab63e_*` | Version 3 gate miss, seat 2: stars 2, early deaths at 161 and 360, fire at t121 with `skillCd === 0` and `hp === 1`, faults 0/446 |

Version-6 training, replay, job JSON, and the submission receipt are in this cut under `traces/2026-10-14_v6_*`. Version-3 raw exports live on `main`. Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-10-14 — v6 shield star-farm (agx version 5, SHA `a8f39f5`, git `main` not updated)

- **Why:** Version 4 cloak (`21f256bdaac2`) missed the bar that was locked for that tip: one shot in four matches, 0 kills, stars median 0.5, place 4, 4, 4, 2, wait 72.3%, idle ≥ 50 ticks with lives on 3/4. Across 22 replays the field is 78/88 shield, about 23 stars spawn per match, and winners take a median of 10.5 while firing 25–74 shots. The Tank Expert + AD retired cloak and approved a shield star-farm (`docs/tank/PLAN_v6.md` on PR #19): stage at Chebyshev 2–3, drive through stars, fire at full-hp rivals when `ammo ≥ 2`, boost tag at 0.40 cells per tick or `effects.boost`, no bombs. Early deaths are a warning. The pre-tip local engine on that SHA (96 matches, seed 31) had place median 2 against the official baselines and against v4 + v3 + controller, and sat at parity against three controllers and in the four-way mirror.
- **What changed:** Posted `tank/runscript.js` only, the bytes of `a8f39f54b89b13abf9d84cfbb7949ffca04092fa`. That file is byte-identical to `a724e25f771563fefe360e0ef0ba4116740a83a7` (git blob `847ca076f91201ce2d027fda0edeefc7f5dca1af`, 24,681 bytes, sha256 `20c1914c63ead5647cc2fddb1b4077055036f2e8e5d3aec9ee81e45dee365257`), the cut the Expert and AD passed. `LOADOUT = 'shield'`. This PR does not edit the runscript. Poker was not posted: `GET /me/competitions` still shows poker version **5**, `4a0008f6fca3`, created `2026-10-14T09:59:23.503990+00:00` (`x-request-id` `5d4eb89eb6d6427b97fb3cac91b92f91`). Git `main` was not updated. `scripts/submit.sh` posts once and does not poll, so this tip used `POST /api/v1/competitions/4e549814-238e-529f-a048-6dc71fadd109/submissions` with the admission poll and a second POST of the same source. Notes: `v6 shield star-farm from a8f39f5 (Opus plan; Expert+AD pass)`.
- **Live tip:** version **5**, `request_id` `a0b5a142-0ff6-55d4-a10b-de649dede7ee`, `code_hash` `20c1914c63ead5647cc2fddb1b4077055036f2e8e5d3aec9ee81e45dee365257` (`20c1914c63ea`), `version_id` `919100d1-db56-426f-9aa9-2bb51194528a`, `created_at` `2026-10-14T11:45:02.583713+00:00`. POST **202** `admission_checking` (`x-request-id` `b3bfc65f5a9e4ab48e44c729fbe4eb65`, `source_sha256` matches the file). Status GET `passed` (`x-request-id` `0e4bf2482aac43a482776fb9ee39303c`). Confirm POST **201** with the same Idempotency-Key (`x-request-id` `aeef6e47fd78437184f1a5e8b3ef9d7f`), entry `active`, `effective` `next_round`. `GET /me/competitions/.../versions` shows version 5 current (`x-request-id` `41942a0c2f444847be20bb737876a6b4`). `version_id` is the id on `GET /api/v1/agents/a17b3d83-12be-4896-8bbb-685bc3bb939c/versions` (`x-request-id` `9ecfe18a92c34b66b4344c9db214aea2`). The 11:45 UTC round was still version 4 (job created `11:45:00`, this version created `11:45:02`). The first version-5 rounds are 11:50, 11:55, and 12:00 UTC.
- **Data-driven results:** The first three ranked rounds assigned version 5. Training `source_hash` and `version_id` match on every job. `me.skill` is `shield`. Counters follow the version-4 method: star = `["pickup","star"]`; early death = a `died` event with `tick < 400`; wait = a decision whose commands are all `wait`; idle = the same cell for ≥ 50 ticks while `lives ≥ 1`; place is 1-best from `ranks[seat]`; fault = `fault: true` over decision rows (engine `faults` is `[0,0,0,0]` on every job). Kills and the cell where we died come from replay `kill` events. Hit rate is replay `hit` events with `shooter` = our seat, over replay `shot` events with `seat` = our seat. The last training snapshot lags the standings when the last kill or death lands after the last decision: job 1 kill tick 730 vs call 727 (`me.kills` 4, standings 5); job 2 kill tick 791 vs call 790 (`me.kills` 5, standings 6); job 3 death tick 858 vs call 855 (last decision still had 1 life and 2 deaths; standings are 0 lives and 3 deaths).

  | Job | Created | Seat | Place | Score | Points | Stars | Kills | Shots | Hits | Hit rate | Fire cmds | Early `died` tick < 400 | Wait | Idle ≥ 50t with lives | Faults |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | `7a873244-d5c5-44cc-8274-27ce7334c137` | 11:50Z | 2 | 1st of 4 | 1.0 | 33 | 8 (70, 119, 171, 309, 520, 570, 623, 714) | 5 | 45 | 19 | 42.2% | 52 | 1 (242) | 21.0% (45/214) | none (longest 24t, `[9, 7]` g, 350–374) | 0/214 |
  | `0fb4a326-a14e-443e-a250-7975a4b1c5fb` | 11:55Z | 2 | 1st of 4 | 1.0 | 46 | 13 | 6 | 39 | 15 | 38.5% | 41 | 1 (299) | 14.0% (28/200) | none (longest 21t, `[8, 10]` `.`, 371–392) | 0/200 |
| `5763ebf1-4f56-43c0-b438-3e9057a0ca9d` | 12:00Z | 2 | 1st of 4 | 1.0 | 16 | 5 (128, 164, 312, 707, 847) | 2 | 45 | 9 | 20.0% | 50 | 0 | 34.9% (84/241) | none (longest 30t, `[9, 7]` g, 194–224) | 0/241 |

  Points match `3 × kills + 2 × stars + 2 × lives left` (lives left 1, 1, and 0). On `5763ebf1` that is `3×2 + 2×5 + 2×0 = 16`, and 1st place with 0 lives left, ahead of a shield seat on 13. Fire commands above the shot count are `fire_cooldown` rejects: 7, 2, and 5. `5763ebf1` also logged 3 `go` rejects for `blocked_tank`; those rows are `fault: false`.

  Deaths, from the replay `kill` event. The cell is the floored kill coordinate. The `died` observation tick is the next decision, already back on the spawn.

  | Job | Kill tick | Cell | Killer | Loadout | `died` obs tick | Early |
  | --- | --- | --- | --- | --- | --- | --- |
  | `7a873244` | 211 | `[10, 9]` | seat 1 PigTester002 | cloak | 242 | yes |
  | `7a873244` | 396 | `[10, 5]` | seat 3 丫够潮的 | cloak | 427 | no |
  | `0fb4a326` | 268 | `[13, 10]` | seat 0 testing_account_1 | boost | 299 | yes |
  | `0fb4a326` | 453 | `[7, 14]` | seat 3 testaccount02 | pierce | 484 | no |
| `5763ebf1` | 381 | `[7, 12]` | seat 3 Qfwfq | shield | 412 | no (kill tick is 381) |
| `5763ebf1` | 597 | `[11, 10]` | seat 1 超哥最棒 | shield | 628 | no |
| `5763ebf1` | 858 | `[8, 10]` | seat 1 超哥最棒 | shield | — (last call 855) | no |

  Our kills: `7a873244` tick 77 `[9, 8]` seat 1, 256 `[19, 4]` seat 0, 338 `[9, 13]` seat 0, 508 `[12, 10]` seat 1, 730 `[10, 18]` seat 0. `0fb4a326` tick 93 `[15, 9]` seat 1, 198 `[13, 10]` seat 0, 269 `[12, 8]` seat 1, 382 `[8, 5]` seat 1, 611 `[7, 8]` seat 3, 791 `[9, 7]` seat 3. `5763ebf1` tick 128 `[7, 11]` seat 3, 579 `[19, 8]` seat 0. Mean Chebyshev distance to center on alive decisions is 2.53, 2.58, and 3.15. Grass is not a gate: 57.5% (123/214), 7.0% (14/200), and 38.2% (92/241). On `7a873244` every wait sat on grass, and the longest of those sits is 24 ticks.

  `7a873244` standings: us 33, PigTester002 (cloak) 13, tankking (shield) 7, 丫够潮的 (cloak) 6. `0fb4a326`: us 46, testaccount02 (pierce) 11, testing_account_1 (boost) 6, li xintong (boost) 0. `5763ebf1` is the shield-heavy lobby: us 16 with 0 lives left, 超哥最棒 (shield) 13, Qfwfq (shield) 12, efradfm (boost) 9.

  | Gate | Bar | Result | Call |
  | --- | --- | --- | --- |
  | Stars | median ≥ 3, stretch ≥ 6 | 8, 13, 5 → **median 8** | PASS (stretch) |
  | Place | median ≤ 2 | 1st, 1st, 1st → **median 1** | PASS |
  | Wait | ≤ 45% | 21.0%, 14.0%, 34.9% (median 21.0); decisions **157/655 = 24.0%** | PASS |
  | Idle ≥ 50t with lives | none | none; longest 24t, 21t, 30t | PASS |
  | Faults | 0 | **0/655** decisions; outcome faults 0 on every seat | PASS |
  | Fire actions | > 0 in every replay | **52**, **41**, and **50** | PASS |
  | Early `died` | warning, target ≤ 1/4 | **2/3** (obs ticks 242 and 299; `5763ebf1` obs ticks 412 and 628) | WARNING |

  **GATE PASS** on the hard gates for these three rounds. The early-death warning is on. Two matches have a `died` observation before tick 400 (`[10, 9]` to a cloak, `[13, 10]` to a boost on a star site). `5763ebf1` has no `died` observation before 400; the kill that produced the tick-412 observation landed at tick 381 on `[7, 12]`. Counting that kill tick would make the warning 3/3. Either reading is above the 1/4 target, and neither reading is a hard gate.
- **Traces:** `traces/2026-10-14_v6_<jobId>_{training.jsonl,replay.json,job.json}` and receipt `traces/2026-10-14_v6_20c1914c63ea_submission.json`.

### 2026-10-14 — H1.0.z cloak Ambush (`dev` only, tip-v4 candidate)

- **Why:** Expert locked Ambush v4 after the version-3 shield tip missed. Roll-up of the four `2026-10-14_v3_4feadae11754_*` matches: kill-gate **3/4** (version 2 was **1/4**), stars **1, 1, 4, 2 median 1.5** (bar was ≥ 3), faults **0**, wait **~71%**, grass **≤ 2.2%**. `7b9315ca` still had 3 lives and spent ticks 596–1200 waiting on open `[4, 17]`. `8f76e226` tick 121 fired while cloak was ready and the hull was at 1 hp. H1.0.x range-4 naked abort plus critical waits produced that miss. Jacky’s override drops shield. The platform axis is Ambusher (grass and cloak); `tank/baselines/ambusher.js` is the in-repo pattern. The live rules panel supplies the star ring, stationary pickups, arena symmetry, fire reveal, and the supply orbit. H1.1 stays parked.
- **What changed:** `tank/runscript.js` loadout is `cloak`. The kit still emits it on `o.first`. Shield pre-cast, `effects.shield`, and critical-shield center entry are gone. Decision order is survive, cloak, star, one shot, hide, supply, `wait(1)`.
  - Cloak when `skillCd === 0` before a star, when `dC ≤ 5`, when a rival within 6 has a clear shot in the open, or when a shell is incoming. No fire in that same decision.
  - Stars come from global `pickups`. With no pickup for 50 ticks, path to one free cell of the five (floored center plus axial ring 3). Stand still to collect. Naked paths do not enter `dC ≤ 4`.
  - Chebyshev-1 contact aborts a cloaked star only if that rival has line of sight. Opaque `b` / `m` / `s` still hides.
  - The shot is the lowest visible hp, angled when a brick sits on the cardinal ray. `hp ≤ 1` cloaks or breaks line of sight and does not star, center, or snipe.
  - After fire, move to mid-ring grass or behind cover. Grass does not hide a clear shot for 5 ticks.
  - Home is passable `g` at `dC` 3–7 (5–7 while naked). Eight waits, or 50 idle ticks with lives left, forces a den or a star.
  - Supply crates at `tick % 150 === 75` (ammo, then repair). Stand still on the crate.
  - Map dens and star cells are rebuilt from `o.map` each match. Passable tiles stay `.` and `g`. `BURST ≤ 4`. No `go` onto a rival or a bomb. Poker is untouched.
- **Data-driven results:** This paragraph is the pre-tip candidate. The cloak bytes were later posted as agx version 4 (`21f256bdaac2`) and missed (early 3/4, stars median 0.5, wait 72.3%, place median 4, faults 0). That miss is the reason for the v6 entry above. Version 3 above is the evidence that prompted the cloak change.
- **Traces:** version-3 training, replay, job, and `2026-10-14_v3_4feadae11754_submission.json` on `main`. No new cloak export.

### 2026-10-14 — H1.0.x (`dev`, later shipped on `main` as version 3)

- **Why:** Expert call from 4 v2 traces. Kill-gate fired 1/4 on match `e5598719` seat 0: early center deaths while `skillCd` was high, naked at or near the center with rivals. Stars still worked under H1.0-shield. H1.1 (shield-dump fire) stays parked. These three gates were the shield response to that roll-up. The version-3 post then missed; see the H1.0.z entry.
- **What changed:** `tank/runscript.js` policy was H1.0.x on top of H1.0-shield. `LOADOUT='shield'`. Abort the star when naked and a rival is within 4, or a shell is on the route. `hp ≤ 1` will not take the star or walk a non-repair burst into the center. Pre-cast `useSkill()` before a burst into center radius 4.
- **Data-driven results:** Posted from `main` as agx.cool version **3**, `code_hash_short` `4feadae11754`. Four-match roll-up: kill-gate **3/4**, stars median **1.5**, faults **0**, wait **~71%**, grass **≤ 2.2%**. Not a passing tip.
- **Traces:** `traces/2026-10-14_v3_4feadae11754_*` on `main`.

### 2026-10-14 — H1.0-shield (`dev`, version 2 on `main`)

- **Why:** Short bursts plus a last-life abort, instead of camping the center. Shield casts were meant to line up with `hit_taken`.
- **What changed:** Shield loadout, `BURST ≤ 4`, star abort on last life under threat, passable `.` and `g`, `me.face` + `me.go`, `me.aimAt` then `me.fire()`.
- **Data-driven results:** Version 2 (`f8bbf892a704`): stars 4, 3, 4, 5 (median 4); kill-gate 1/4 on `e5598719`; faults 0.
- **Traces:** version-2 training files indexed on `main`.

### 2026-10-14 — v0 template bootstrap

- **Why:** Seed repo with official template runscript so `dev`/`main` workflow can start.
- **What changed:** Added `tank/runscript.js` from platform `example_code` (baselines under `tank/baselines/` for study).
- **Data-driven results:** Posted from `main` as agx.cool tank version 1.
- **Traces:** none
