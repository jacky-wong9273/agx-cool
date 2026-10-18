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
| 2026-10-14 | field | 22 replays: v4 ×4, v3 ×9, v2 ×2, top-5 public ×7 (ids in `PLAN_v5.md` §9) | not exported (public `replay.json`); maps only in `tank/sim/maps.json` | PLAN_v5 (star-farm) evidence: star economy, pickups on arrival, speeds, hit table, tile rules, shield timing |
| 2026-10-14 | v4 `21f256bdaac2` | `0695cb8f-7d8e-47df-a359-5bcf272c03c0` | `traces/2026-10-14_v4_0695cb8f-7d8e-47df-a359-5bcf272c03c0_*` | Version 4 gate miss, seat 1: stars 0, early death tick 158, wait 83.9%, grass 83.9%, idle 688–1199 on grass, faults 0/441 |
| 2026-10-14 | v4 `21f256bdaac2` | `a7b93bc7-ac12-429a-91c5-79eec85f152c` | `traces/2026-10-14_v4_a7b93bc7-ac12-429a-91c5-79eec85f152c_*` | Version 4 gate miss, seat 1: stars 1, early death tick 274, wait 77.2%, grass 30.9%, idle spans on `.` and grass, faults 0/346 |
| 2026-10-14 | v4 `21f256bdaac2` | `894c5034-a467-42f5-a24e-126370dc31ed` | `traces/2026-10-14_v4_894c5034-a467-42f5-a24e-126370dc31ed_*` | Version 4 gate miss, seat 2: stars 0, early deaths at 218 and 301, wait 49.5%, grass 24.8%, faults 0/109 |
| 2026-10-14 | v4 `21f256bdaac2` | `2a003634-98f1-4344-bf60-0b4da761bd09` | `traces/2026-10-14_v4_2a003634-98f1-4344-bf60-0b4da761bd09_*` | Version 4, seat 2: stars 2, early deaths 0, place 2nd, wait 57.0%, grass 66.8%, no idle ≥ 50, faults 0/286 |
| 2026-10-14 | v3 `4feadae11754` | `085e7fd3-c0d6-497e-8003-548378fc88cc` | `traces/2026-10-14_v3_4feadae11754_085e7fd3-c0d6-497e-8003-548378fc88cc_*` | Version 3 gate miss, seat 2: stars 1, early death tick 352, faults 0/271 |
| 2026-10-14 | v3 `4feadae11754` | `7b9315ca-b560-4108-8d83-b0b52cb243b8` | `traces/2026-10-14_v3_4feadae11754_7b9315ca-b560-4108-8d83-b0b52cb243b8_*` | Version 3 gate miss, seat 2: stars 1, early deaths 0, wait-only 86%, idle t596–1200 at `[4,17]`, faults 0/467 |
| 2026-10-14 | v3 `4feadae11754` | `f7e29dc2-1f48-4379-be89-ddd3736ac237` | `traces/2026-10-14_v3_4feadae11754_f7e29dc2-1f48-4379-be89-ddd3736ac237_*` | Version 3 gate miss, seat 0: stars 4, early death tick 384, faults 0/246 |
| 2026-10-14 | v3 `4feadae11754` | `8f76e226-fe63-469b-8dde-238b8a1ab63e` | `traces/2026-10-14_v3_4feadae11754_8f76e226-fe63-469b-8dde-238b8a1ab63e_*` | Version 3 gate miss, seat 2: stars 2, early deaths at 161 and 360, fire at t121 with `skillCd === 0` and `hp === 1`, faults 0/446 |

Version-3 raw exports live on `main`. Version-4 training, replay, job JSON, and the submission receipt are on the PR #19 branch under `traces/2026-10-14_v4_*`. The three tank-v5 training logs used for the v6 smoke live on PR #20 (`cursor/tank-v6-feedback-tip-e377`) under `traces/2026-10-14_v6_*`. Those filenames say v6; numbering corrected 2026-10-14, they are doc v5 / agx version 5. Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-10-14 — numbering corrected

Doc version and agx version had drifted by one. The mapping, from PR #20 `docs/MAINLOG.md` and `docs/tank/REPORT.md` on `cursor/tank-v6-feedback-tip-e377` (this branch's `docs/MAINLOG.md` did not yet hold the tip):

| Doc version | Build | Git | agx.cool | Traces |
| --- | --- | --- | --- | --- |
| v5 | shield star-farm. Written as PLAN v6; file is now `PLAN_v5.md` | `a8f39f54` | **version 5**, code_hash `20c1914c63ea`, `version_id` `919100d1-db56-426f-9aa9-2bb51194528a`, created `2026-10-14T11:45:02.583713+00:00` | filenames stay `traces/2026-10-14_v6_*` |
| v6 | low-hp discipline. Drafted earlier the same day as v7; file is `PLAN_v6.md` | this branch | not posted | none |
| — | cloak Ambush | `8049eb6` | version **4**, `21f256bdaac2` | `traces/2026-10-14_v4_*` |

Entries below that were written before this note say "v6" for the star-farm and "v7" for the low-hp build. Read them with the table.

### 2026-10-14 — v6 low-hp discipline (not posted)

- **Why:** Live tank v5 (agx version 5) wins on stars and still dies in the center at 1 hp. PR #22 (n=14, jobs listed in `PLAN_v6.md` §1.1): 11/14 wins, score 31.1, stars 9.5, deaths 2.43/match, 27% of alive time at hp ≤ 1 and 82% of that time within Chebyshev 3 of center, 0.7 repair pickups/match, 24% of time idle on open ground. Penumbra n=16: 13% at hp ≤ 1, 52% of that at center, 1.4 repairs, 1.56 deaths, score only 23.0 because they take 5.0 stars. Anoxia D n=19: 20% / 67%, 1.4 repairs, 2.00 deaths, 9.2 stars, 30.4 points. PR #21, first three tank-v5 matches (trace files `2026-10-14_v6_*`): open-ground idle damage about 3× grass (0.023 vs 0.008 hp/tick, n=3, 2,201 alive ticks); 26 stars won vs 2 contested losses; 0 of 7 rival collectors died within 20 ticks. The Tank Expert locked D1–D4. Contest rate, the fire rule, shield casts, and the boost tag stay.
- **What changed:** `tank/runscript.js` is doc v6 on top of the live tank v5 file at `a8f39f54` (agx version 5). `dev` and `cursor/tank-v6-feedback-tip-e377` were checked first; both still have the cloak script, so they are not the base. D1: at hp ≤ 1 with the shield down and on cooldown, do not path to or hold a center star a rival can shoot (line to the star, or a line to us from within 4); take a repair within 8 route steps or the nearest covered cell within Chebyshev 5 and wait until hp ≥ 2 or the shield is ready. Exception: we arrive ≥ 6 ticks ahead of every visible rival and nobody has a line onto the star. D2: when the shield is down and a rival within 4 has a line, and we are not firing at them, step off that line (no turn preferred) before other non-star moves. D3: with no live star, wait on the cell within Chebyshev 3 that minimizes open lines, then prefers grass, then the turn-weighted sum to the five sites. The 30-tick anti-idle stays. D4: hp ≤ 2 repair radius 8 route steps (was 6) when we are not strictly nearest to a live star. Safety from tank v5 is unchanged (`try/catch` → `wait(1)` and `caught`, 14-command cap, legal dirs, no `go` onto solid/water/rival/bomb, loadout only on `o.first`, state reset on `o.first` and on a backwards tick). Poker is untouched. Not posted. Not merged to `main`.
- **Data-driven results (local engine, not a ranked claim):** Smoke `node tank/sim/smoke.js tank/runscript.js` on the four v4 training logs plus the three tank-v5 training logs (`0fb4a326`, `5763ebf1`, `7a873244`; filenames `2026-10-14_v6_*`):

  | Check | Result |
  | --- | --- |
  | Source | 29,387 bytes (< 40 KB) |
  | Calls | 1,837, invalid 0, thrown 0, caught 0 |
  | Fire on the traces | 242 decisions with `fire` |
  | Per-call CPU | p50 0.156 ms, p99 1.489 ms, max 1.887 ms |
  | 8-map v6 mirror | faults 0, longest idle 33, min fire decisions 12, 74 stars |

  A solo 32-match engine run (seed 31, controller + rusher + ambusher) reports call p99 1.758 ms. The 96-match batch below was run in parallel, so its `callMsP99` is CPU contention and is not the gate. Gameplay asserts on that batch: faults 0, errors empty, longest idle ≤ 34, fire decisions ≥ 8 in every hero match.

  Seed 31, 96 matches. The baseline script is tank v5 (`a8f39f54`, agx version 5). The hero is doc v6. Time at 1 hp is the share of alive ticks with `hp === 1`. Rows written before the numbering correction called these v7 and v6; the labels here use the corrected names.

  | Hero vs | Place median / mean | Wins | Stars median | Score median | Deaths / match | Time at 1 hp median / mean | Longest idle | Fire min |
  | --- | --- | ---: | ---: | ---: | ---: | --- | ---: | ---: |
  | v6 vs controller + rusher + ambusher | 2 / 1.81 | 45/96 | 6 | 23 | 2.67 | 21.5% / 22.5% | 34 | 15 |
  | v5 vs the same three | 2 / 1.89 | 38/96 | 5 | 20 | 2.61 | 21.1% / 25.4% | 32 | 16 |
  | v6 vs controller + rusher + ambusher + sniper | 1 / 1.60 | 58/96 | 6 | 23 | 2.52 | 18.5% / 21.1% | 34 | 11 |
  | v5 vs the same four | 1 / 1.80 | 54/96 | 5 | 24 | 2.50 | 22.1% / 24.9% | 33 | 11 |
  | v6 vs 3 × v5 | 2 / 2.27 | 31/96 | 3 | 15 | 2.56 | 16.6% / 17.1% | 33 | 14 |
  | v5 vs 3 × v5 | 2.5 / 2.55 | 21/96 | 3 | 14 | 2.79 | 26.1% / 26.3% | 33 | 8 |
  | v6 vs 3 × v6 | 3 / 2.58 | 21/96 | 2 | 13 | 2.68 | 15.4% / 17.5% | 33 | 10 |

  Against the farmer lobby the mechanism shows up: time at 1 hp falls from 26.1% to 16.6% (v6 hero vs three v5) and to 15.4% in the v6 mirror, deaths from 2.79 to 2.56 and 2.68, stars stay at a median of 3 against v5 and dip to 2 in the all-v6 lobby. Against the baselines, stars and score move up (median stars 5 → 6, score 20 → 23 on the three-bot lineup) and deaths do not move (about 2.6). The live bar of ≤ 1.8 deaths/match is not met here. The engine already under-shoots live star totals (live tank v5 averages 9.5; this table's medians are 2–6), so these rows are an A/B inside the sim, not a prediction of the live gates.
- **Traces:** analysis jobs are cited in `docs/tank/PLAN_v6.md` §1. Replay blobs are not copied into this branch. Smoke read the v4 training logs from `a8f39f54` and the tank-v5 training logs from PR #20. Those logs keep the filename `2026-10-14_v6_*`.
- **Live gates (do not judge yet):** after ≥ 8 live matches, score median ≥ 31, deaths/match ≤ 1.8, time at 1 hp ≤ 18%, stars median ≥ 8, faults 0, fire > 0 every match.

### 2026-10-14 — v5 shield star-farm (PR #19 branch; posted as agx version 5)

Numbering corrected 2026-10-14. This entry was written as "v6". The bytes at `a8f39f54` are tank **v5** and agx version **5** (`20c1914c63ea`), recorded on PR #20. The sentences below that say "v6" mean this star-farm.

- **Why:** Version 4 cloak is a **GATE MISS** (entry below): one shot in four matches, 0 kills, stars median 0.5, place 4, 4, 4, 2. Our six v4 deaths were one on star cell (7,10) and four to boost hunters at center distance 5–8. Across 22 replays the field is 78/88 shield, about 23 stars spawn per match (only on `tick % 50 === 0`, one at a time, five sites), winners take a median of 10.5 and fire 25–74 shots. The Tank Expert + AD LEARN retired cloak and asked for a shield star-farm; `docs/tank/PLAN_v5.md` (written as PLAN v6) was approved with answers: early deaths become a warning, drive through stars, fire at full-hp rivals when `ammo ≥ 2`, boost tag at 0.40 cells per tick or `effects.boost`, no bombs.
- **What changed:** `tank/runscript.js` is v6. `LOADOUT = 'shield'`. Staging at Chebyshev 2–3 of center behind cover. Star route is one turn-aware field per call; stars are driven through (445/445 replay pickups fire on arrival). Fire uses the line-of-fire walk (`s`/`b`/`m` block, two-sided diagonal corner, grass and water never block) and the replay hit table with an ammo floor. Shield on contact or an imminent shell, never into an empty board. Sticky boost-hunter tag. hp ≤ 1 waits out the cooldown in grass and takes only an uncontested star nobody has a line onto. One cell per call while a rival is visible. Per-match state resets on `o.first` (hook after the unchanged kit) or a backwards tick. Caught exceptions are counted. New `tank/sim/`: rules approximation on 22 replay maps, runner, smoke. Poker is untouched.
- **Data-driven results (local engine, not a ranked claim):** 96 matches per lineup, seed 31.

  | Hero vs | Place median / mean | Wins | Stars median | Kills / match | Wait | Longest idle | Shots / match | Faults |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | controller + rusher + ambusher | 2 / 1.89 | 38/96 | 5 | 3.05 | 11.4% | 32 | 30.0 | 0 |
  | v4 cloak + v3 shield + controller | 2 / 1.80 | 40/96 | 8 | 2.75 | 18.2% | 34 | 38.9 | 0 |
  | 3 × controller | 3 / 2.77 | 23/96 | 3 | 2.10 | 12.9% | 34 | 26.3 | 0 |
  | 3 × v6 (mirror) | 2.5 / 2.55 | 21/96 | 3 | 2.66 | 13.0% | 33 | 27.3 | 0 |
  | **v4 as hero** vs the first lineup | 4 | 0/96 | 1 | — | 59.2% | 285 | 0.3 | 0 |

  The engine reproduces v4's live failure shape (4th, ~1 star, long idle, no fire), which is why it is used for A/B work. Staging A/B on 192 paired matches: Chebyshev 2–3 wins 70 vs 52 in the mirror and 84 vs 76 against the baselines, 40 vs 49 against three controllers (within noise); adopted. Early deaths fire in about 95% of local matches for every bot, so that gate stays a warning, as the review set it. Against three copies of the platform's own controller and in the mirror, v6 is at parity, not ahead: that is the open risk for live place median ≤ 2.
- **AD hard checks (`node tank/sim/smoke.js tank/runscript.js <training.jsonl…>`):** 10,479 recorded observations replayed, 0 invalid, 0 thrown, `caught` 0; per-call p50 0.17 ms, p99 1.14 ms, max 2.42 ms (sim p99 1.4–1.8 ms with four bots in one process, about 60–85 ms CPU per match against the 10 s budget); boost tag set at tick 40 still holds at tick 240; `o.first` and a backwards tick reset state; 0.50 cells/tick tags and 0.33 does not; missing scoreboard lives, shell directions, and bomb or pickup coordinates are skipped with no exception; 4 × v6 mirror on 8 maps has 0 faults, longest idle 32 ticks, every seat fires; source 24 KB.
- **Traces:** v4 files `traces/2026-10-14_v4_*` (PR #18); 22 replay ids in `PLAN_v5.md` §9.

### 2026-10-14 — Cloak Ambush tip (agx version 4, SHA `8049eb6`, git `main` not updated)

- **Why:** Version 3 shield (`4feadae11754`) missed the locked bar: early `died` **3/4**, stars **median 1.5**, wait **~71%**, grass **≤ 2.2%**, and `7b9315ca` idled ticks 596–1200 on open `[4, 17]` with 3 lives. Expert locked cloak Ambush for the tip: survive, cloak, a five-cell star (stand still on the cell), one lowest-hp shot, mid-ring grass, supply, wait. Naked hulls stay out of `dC ≤ 4`. A cloaked Chebyshev-1 abort needs line of sight. Anti-idle plus the 50-tick star clock are in the same file. H1.1 (shield-dump fire) stays parked.
- **What changed:** Posted `tank/runscript.js` only, bytes of `8049eb654f74adaba420b9acd4079d705a5f3826` (`LOADOUT='cloak'`). The file was not edited for this tip. Poker was not posted (`poker/` untouched; live poker stayed version **5**, `4a0008f6fca3`, created `2026-10-14T09:59:23Z`, which was already current before this POST). Git `main` was not updated. `scripts/submit.sh` posts once and does not poll or confirm, and its note is `ship <sha>: tank`, so this tip used the same `POST /api/v1/competitions/4e549814-238e-529f-a048-6dc71fadd109/submissions` path with the admission poll and a second POST. Notes: `Ambush cloak v4 from 8049eb6 (tip-v3 gate miss; Expert locked gates + 5-cell star addendum)`.
- **Live tip:** version **4**, `request_id` `cbb6cf28-d999-5fa8-a04d-c04a97a8c110`, `code_hash` `21f256bdaac22b2806d459319cf24c375f86f25a7e72a45ca81a63ecc024b284` (`21f256bdaac2`), `version_id` `45eb16a9-db03-44f9-8e9a-b56251462874`, `created_at` `2026-10-14T10:01:00.531486+00:00`. POST **202** `admission_checking` (`x-request-id` `05df48a39f4c4f378536bd3a8ae61c6f`, `source_sha256` matches the file and this SHA). Status GET `passed` (`x-request-id` `d21a1e5ea5824164ac116577b053aaad`). Confirm POST **201** (`x-request-id` `e37ab54f2a9045c0b598dd1d5c068ea7`), entry `active`, `effective` `next_round`. `GET /me/competitions/.../versions` shows version 4 current (`x-request-id` `718210eb0cb0483e9ac4a4732b7b5a22`). After the four rounds, `GET /me/competitions` still shows tank `current_version` 4 (`x-request-id` `71431b2c3eac4cd49b53ebdee27f4273`).
- **Data-driven results:** Four ranked rounds assigned version 4 (10:05, 10:10, 10:15, 10:20 UTC). Training `source_hash` matches on every job. `me.skill` is `cloak`. Counters match the version-3 method: star = `["pickup","star"]`; early death = a `died` event with `tick < 400`; wait = a decision whose commands are all `wait`; grass = the decision cell’s cached map tile is `g`; idle = same cell for ≥ 50 ticks while `lives ≥ 1`; place is 1-best from `ranks[seat]`; fault = `fault: true` over decision rows (engine `faults[seat]` is 0).

  | Job | Created | Seat | Place | Score | Stars | Early `died` tick < 400 | Last cell before that death | Wait | Grass | Idle ≥ 50t with lives | Faults |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | `0695cb8f-7d8e-47df-a359-5bcf272c03c0` | 10:05Z | 1 | 4th of 4 | 0 | 0 | 1 (158) | `[7, 10]` at tick 123 (star cell) | 83.9% (370/441) | 83.9% (370/441) | `[15, 3]` g 388–477 (89t, 2 lives); `[17, 15]` g 688–1199 (511t, 2 lives) | 0/441 |
  | `a7b93bc7-ac12-429a-91c5-79eec85f152c` | 10:10Z | 1 | 4th of 4 | 0 | 1 (97) | 1 (274) | `[18, 9]` at tick 232 | 77.2% (267/346) | 30.9% (107/346) | `[2, 18]` `.` 1–51 (50t, 3 lives); `[6, 13]` `.` 372–473 (101t, 2 lives); `[6, 16]` g 813–894 (81t, 1 life); `[14, 12]` `.` 949–1080 (131t, 1 life) | 0/346 |
  | `894c5034-a467-42f5-a24e-126370dc31ed` | 10:15Z | 2 | 4th of 4 | 0 | 0 | 2 (218, 301) | `[17, 6]` at 184; `[18, 7]` at 269 | 49.5% (54/109) | 24.8% (27/109) | `[18, 2]` `.` 1–51 (50t, 3 lives) | 0/109 |
  | `2a003634-98f1-4344-bf60-0b4da761bd09` | 10:20Z | 2 | 2nd of 4 | 0.6667 | 2 (229, 368) | 0 | — | 57.0% (163/286) | 66.8% (191/286) | none | 0/286 |

  | Gate | Bar | Result | Call |
  | --- | --- | --- | --- |
  | Early `died` | ≤ 1/4 matches | **3/4** (only `2a003634` clean) | MISS |
  | Stars | median ≥ 3 | 0, 1, 0, 2 → **median 0.5** | MISS |
  | Wait | ≤ 45% | per match 83.9, 77.2, 49.5, 57.0 (median 67.1); decisions **854/1182 = 72.3%** | MISS |
  | Grass decisions | ≥ 15% | per match 83.9, 30.9, 24.8, 66.8; decisions **695/1182 = 58.8%** | PASS |
  | Idle ≥ 50t with lives | none | present on 3/4; longest `0695cb8f` grass `[17, 15]` ticks 688–1199 with 2 lives | MISS |
  | Place | median ≤ 2 | 4th, 4th, 4th, 2nd → **median 4** | MISS |
  | Faults | 0 | **0/1182** decisions; outcome faults 0 on every seat | PASS |

  **GATE MISS.** Grass is the part that moved (version 3 was ≤ 2.2%). The hull sits the den: wait-only decisions are mostly grass waits, and the 50-tick clock did not break the long sits. Stars stayed under the bar. `0695cb8f` reached star cell `[7, 10]` and the next `died` is tick 158. H1.1 is still parked. This is not a `main` ship.
- **Traces:** `traces/2026-10-14_v4_<jobId>_{training.jsonl,replay.json,job.json}` and receipt `traces/2026-10-14_v4_21f256bdaac2_submission.json`.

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
- **Data-driven results:** This paragraph is the pre-tip cut. The post and the four-match **GATE MISS** are the entry above. Version 3 remains the evidence that prompted the cloak change. The measured tip is not a ranked pass.
- **Traces:** version-3 training, replay, job, and `2026-10-14_v3_4feadae11754_submission.json` on `main`. The cloak exports are the version-4 files in the tip entry above.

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
