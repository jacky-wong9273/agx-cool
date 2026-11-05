# Multiplayer Tank Battle — report

Per-competition shipping + evidence log. **Do not** mix the other game into this file.

### 2026-11-05 — dig sc1: tuned scripted controller, not a tip

- **Why:** Follow [OPINION_v8_fresh.md](OPINION_v8_fresh.md): tune a parameterized official controller on simulated place against a field-shaped pool, CPU only, with no net.
- **What changed:** Added `tank/scripted/`, plus [DIG_sc1.md](DIG_sc1.md) and [TIP_PATH_sc1.md](TIP_PATH_sc1.md). The package holds the frozen v8.12a engine and bots, a slim harness (identical to the trainer on 444 replayed matches), and `sc.js` (35 knobs; at defaults it replies exactly like `controller.js`). It also has a field-shaped pool, a screen and CMA-ES tuner, gates, a TEST builder, a guarded TEST poster, and a read-only live rater. The tuned file is `sc1`. Four TEST files are built and checked, and none was posted. `tank/runscript.js` and MAIN were not touched; `main` still holds the v8.6 net (`e2a26cd7…`), not v7.
- **Data-driven results (sim, untouched seed streams):** `sc1` vs frozen v7: Δ **−1.211** places, SE 0.046, 200 seeds × 4, pass. On the same seeds, stock controller vs v7 is −0.571. `sc1` vs stock controller is −0.818 ± 0.047, with every table type and opponent negative, including the leave-out bots. Round robin: sc1 1.34, controller 2.01, v6 2.24, v5 2.32, v7 2.45. Budget: 0.51 s of 10 s, 0 throws. Tuning cost 46,080 matches in 68 CPU-minutes.
- **Traces:** `traces/sc1_2026-11-05.json`, `traces/sc1_params.json`.

### 2026-11-05 — fresh opinion, not a tip

- **Why:** Jacky asked for an independent tank opinion that does not inherit the hybrid or weight-space plans.
- **What changed:** Added [OPINION_v8_fresh.md](OPINION_v8_fresh.md) and its trace. `tank/runscript.js` was not edited. Nothing was posted.
- **Data-driven results:** Live v7 today (14 public matches): place 3.07, 0 wins, 2.93 deaths, tier-adjusted performance rating 1750 against board 2049. In the v8.12a platform sim, the stock `controller.js` (MAIN version 1 bytes) passes the paired gate against v7: Δ −0.536 places, SE 0.050, 200 seeds. A 7-bot round robin ranks controller 1.79, v6 1.93, v5 2.10, v7 2.19. Recommendation: tune a scripted controller on simulated place. P(beat v7 on LIVE TEST, 50+ matches) ≈ 0.65.
- **Traces:** `traces/opinion_v8_fresh_2026-11-05.json`.


### 2026-11-05 — seed clean, not a tip

- **Why:** Tank v8* trainers lost the star contest to teachers and are not the base for the next train. See [FINDINGS_v8_superseded.md](FINDINGS_v8_superseded.md).
- **What changed:** Removed `tank/v8` through `tank/v8.7` from `seed/v8-v11-hybrid`. `tank/runscript.js` was not edited (sha256 `e2a26cd7c0db55b1f39bdbb3cefbedb4cfee486c4ef4cdaab57384371398d1d1`). Heavier v8.8–v8.12 artifacts were never on this tree; they stay on `train/tank-v8.*`.
- **Data-driven results:** None posted. Closing cite is soft-watch `v812a-140032` @ r40000 (nets 0★ vs teachers 4.7–11.5). Expert bc-c2a57afb pick B is a leave-off, not an implementation.
- **Traces:** `traces/v812a_140032_r40000_softwatch.json`.

### 2026-10-18 — layout only, not a tip

- **Why:** Version folders on `main`, match dumps off `main`.
- **What changed:** Paradigm source moved into version folders. Tip runscript bytes were not edited and were not posted.
- **Data-driven results:** None. This commit is not a submission.
- **Traces:** Removed from `main`. Data belongs on the revision train branch.

## How to use

For every change that affects this competition (especially each `main` push that posts to agx.cool), append an entry covering:

1. **Why** — goal / hypothesis / bug
2. **What changed** — runscript / config / process
3. **Data-driven results** — leaderboard, mbb or score, match outcomes
4. **Traces** — links or paths under `docs/tank/traces/` (`training.jsonl`, replay ids)

## Trace history index

| Date | Tip | Job / match ids | Files | Used for |
| --- | --- | --- | --- | --- |
| 2026-11-05 | none (dig sc1; MAIN v7 held; nothing posted) | sim seeds 61M (freeze, opinion gate), 63M–71M (gates, validation, tuning) | `traces/sc1_2026-11-05.json`; `traces/sc1_params.json`; `DIG_sc1.md`; `TIP_PATH_sc1.md` | Tuned scripted controller sc1 vs v7 and controller offline; TEST files and tip path. Not a submission. |
| 2026-11-05 | none (opinion; MAIN v7 held) | newest 1,000 public tank jobs, 00:10–03:45Z; sim gate seeds 61,000,000+ | `traces/opinion_v8_fresh_2026-11-05.json`; `OPINION_v8_fresh.md` | Live v7 baseline, tier-adjusted rating, controller vs v7 in the sim. Not a submission. |
| 2026-11-05 | none (seed; MAIN held) | soft-watch `v812a-140032` @ r40000 | `traces/v812a_140032_r40000_softwatch.json`; `FINDINGS_v8_superseded.md` | Why v8* train trees were removed. Not a submission. |
| 2026-10-15 | v7 `f3cc65aa0dbb` from `17b0d91` | admission `aaf3857a-aae7-5843-bf3c-9199b94e005d` | `traces/2026-10-15_v7_f3cc65aa0dbb_submission.json` | Main-account tip, agx version 7. No match traces yet. |
| 2026-10-14 | v2 `f8bbf892a704` | `0d27dfa6-047c-4e37-89e2-bc817f90ea25` | `traces/2026-10-14_0d27dfa6-047c-4e37-89e2-bc817f90ea25_training.jsonl` | Version-2 baseline (seat 3): stars 4, early-center 0, faults 0/341 |
| 2026-10-14 | v2 `f8bbf892a704` | `e5598719-1d80-49cf-b0a7-813a0924a273` | `traces/2026-10-14_e5598719-1d80-49cf-b0a7-813a0924a273_training.jsonl` | Version-2 baseline (seat 0): stars 3, early-center deaths at 230 and 393, faults 0/207. Kill-gate match. |
| 2026-10-14 | v2 `f8bbf892a704` | `6e885711-5b5c-4424-813c-72d3f2c11591` | `traces/2026-10-14_6e885711-5b5c-4424-813c-72d3f2c11591_training.jsonl` | Version-2 baseline (seat 1): stars 4, early-center 0, faults 0/197 |
| 2026-10-14 | v2 `f8bbf892a704` | `2f764e42-f8c2-4211-b571-072d0d35cb05` | `traces/2026-10-14_2f764e42-f8c2-4211-b571-072d0d35cb05_training.jsonl` | Version-2 baseline (seat 3): stars 5, early-center 0, faults 0/261 |
| 2026-10-14 | v3 `4feadae11754` | `085e7fd3-c0d6-497e-8003-548378fc88cc` | `traces/2026-10-14_v3_4feadae11754_085e7fd3-c0d6-497e-8003-548378fc88cc_training.jsonl` (+ `_replay.json`, `_job.json`) | Version 3 re-score, seat 2: stars 1, early death tick 352, faults 0/271 |
| 2026-10-14 | v3 `4feadae11754` | `7b9315ca-b560-4108-8d83-b0b52cb243b8` | `traces/2026-10-14_v3_4feadae11754_7b9315ca-b560-4108-8d83-b0b52cb243b8_training.jsonl` (+ `_replay.json`, `_job.json`) | Version 3 re-score, seat 2: stars 1, early deaths 0, faults 0/467 |
| 2026-10-14 | v3 `4feadae11754` | `f7e29dc2-1f48-4379-be89-ddd3736ac237` | `traces/2026-10-14_v3_4feadae11754_f7e29dc2-1f48-4379-be89-ddd3736ac237_training.jsonl` (+ `_replay.json`, `_job.json`) | Version 3 re-score, seat 0: stars 4, early death tick 384, faults 0/246 |
| 2026-10-14 | v3 `4feadae11754` | `8f76e226-fe63-469b-8dde-238b8a1ab63e` | `traces/2026-10-14_v3_4feadae11754_8f76e226-fe63-469b-8dde-238b8a1ab63e_training.jsonl` (+ `_replay.json`, `_job.json`) | Version 3 re-score, seat 2: stars 2, early deaths at 161 and 360, faults 0/446 |

Raw exports live in `traces/` (jsonl / json). Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-11-05 — seed removes superseded v8* train trees (not a tip)

- **Why:** The v8* line is star-starved against v5/v6/v7, the cold 40k (`v812a-140032`) still ends at 0★, and the BC stars gate fails at ~0.2★. Detail: [FINDINGS_v8_superseded.md](FINDINGS_v8_superseded.md).
- **What changed:** Deleted `tank/v8`, `tank/v8.2`, `tank/v8.3`, `tank/v8.4`, `tank/v8.5`, `tank/v8.6`, `tank/v8.7`. No new trainer. `tank/runscript.js` untouched.
- **Data-driven results:** Nothing posted. Expert [bc-c2a57afb](https://cursor.com/agents/bc-c2a57afb-7304-5583-b277-02a40ee757c2) pick **B** (rules/teachers for path+star, net for combat/ability) is the leave-off for the next branch.
- **Traces:** `traces/v812a_140032_r40000_softwatch.json`.

### 2026-10-15 — v7 ring exit on the v6 star-farm (`main` → agx.cool version 7)

- **Why:** Tip tank v7 from `17b0d91` (PR #38, `cursor/tank-v7-strategy-92ac`) to the main account after that file’s test-key admission hard-block pass. Live tank v6 (agx version 6, `code_hash_short` `5ad16ec5f35e`, posted 2026-10-15T00:03:56Z) missed the death gates on the eight ranked matches in PR #27: deaths per match **2.125** (17/8, bar 1.80) and 1 hp ring deaths off a star **15/17** (bar 50%). Stars median **8.5**, faults **0**. All 17 deaths were at hp 1 on open ground with the shield down; 16/17 were inside Chebyshev 3; 9/17 had a repair 5–8 cells away that was not taken. PR #28 (500 matches): a taken kit dies 19% of the time and a skipped available kit dies 62% (top10, 788 low-hp episodes). This post is that v7 script. Poker was not tipped.
- **What changed:** `tank/runscript.js` on `main` is the v7 shield file from `17b0d91` (strategy `4637a5b`, recorded at `17b0d91`). `LOADOUT` stays `shield`. On the v6 star-farm it adds a repair radius of 10 route steps that refuses a path through a rival’s clear line within 3, a ring exit at 1 hp when a rival is within 3 or a shield/boost rival is within 5, no unshielded shot on ticks 0–120, ammo reserve 1, and one `v7:` speech tag. `poker/runscript.js` was not edited. Poker on the main account stays version 7, `code_hash_short` `72dbc29446d3`.
- **Data-driven results:** Posted from `main` `922598ad701b48b9b30fd8ba057b75452a361e0d` with the tank-only submissions call (same body as `./scripts/submit.sh tank`, `notes` `ship 922598a: tank`). Key was `AGX_COOL_API_KEY` / `agx_cool_api_key`. The test key was not used. POST 202 `admission_checking` (`request_id` `aaf3857a-aae7-5843-bf3c-9199b94e005d`, `x-request-id` `c3420b9e055240be8c9da2a0e9aa15ad`, `source_sha256` `f3cc65aa0dbbf4b28d515fa241bfc7f93cda75b17bf316ebe2a6690ef8671719`, `status_url` `/api/v1/competitions/4e549814-238e-529f-a048-6dc71fadd109/submission-check?source_sha256=f3cc65aa0dbbf4b28d515fa241bfc7f93cda75b17bf316ebe2a6690ef8671719`); GET status `passed` (`x-request-id` `96dcd65940af4d4c9b4583f36633c7d2`); confirm POST **201** at 2026-10-15T06:48:34.543782Z, version **7**, `code_hash_short` `f3cc65aa0dbb`, entry `active`, `effective` `next_round`, confirm `x-request-id` `5fcd7ea43be849faa24f9d31b5c2718c`. The admission object’s id is that `request_id`; the 202 and the passed status did not return a separate job id. `GET /me/competitions` shows tank `current_version` 7 with the same `code_hash_short` and `created_at`. `GET /me/competitions/{id}/versions/7` source sha256 matches the file. Live v7 matches are not in. The v6 counts above are why this shipped, not a score for v7. Smoke already recorded on `17b0d91`: 1,717 replayed calls, invalid 0, thrown 0, caught 0.
- **Traces:** no version-7 match export. Receipt: `traces/2026-10-15_v7_f3cc65aa0dbb_submission.json`. v6 blobs stay on PR #27.

### 2026-10-14 — H1.0.x ranked ship (`main` → agx.cool version 3)

- **Why:** Version 2 (H1.0+shield, `f8bbf892a704`) is scored on four matches. Kill-gate (any `died` with `tick < 400`) fired on **1/4**: `e5598719` seat 0 died at ticks 230 and 393, last cells `[10, 8]` and `[12, 10]` beside center `[10, 10]`, shield down and `skillCd` high. The other three matches had 0 early-center deaths (`0d27dfa6`, `6e885711`, `2f764e42`). Stars still worked: 4, 3, 4, 5 (**median 4**). Decision faults were **0** on all four (0/341, 0/207, 0/197, 0/261). This ship is the ranked answer to that roll-up. H1.1 stays parked.
- **What changed:** `tank/runscript.js` is H1.0.x from `dev` `c8cb4ef`, on top of the version-2 shield kit. `LOADOUT='shield'` is still emitted on `o.first`. Three gates:
  - Abort the star when naked (`skillCd > 0` and the shield effect is down) and a rival is within Chebyshev or manhattan 4, or a non-own shell is toward our cell or on the route to the star. The last-life + threat abort stays. A shield that is still up may take the star.
  - `hp <= 1` is critical even when `lives > 1`. Under fire: shield if ready, break line of sight, dodge, or wait. While critical, do not take the star, and do not walk a non-repair burst into the center. Repair may enter the center only when the shield is up or ready to pre-cast.
  - Pre-cast `useSkill()` before a go-burst that moves into center Chebyshev radius 4 when `skillCd === 0` and the shield is not already up.
  - `go` is not queued onto a cell a rival already occupies.
  Poker code is not part of this post.
- **Data-driven results:** Posted from `main` `e6d14be76be006b52af9743a1d83b6a72ea920a6` with tank-only `./scripts/submit.sh tank` (poker not posted). POST 202 `admission_checking` at 2026-10-14T09:18:19Z (`request_id` `4c6a8c2d-cb7b-5ca6-9742-3e5b8109a03d`, `source_sha256` `4feadae11754c6f3c12ac4cf45c142d3cb55b1d09b427cdfcd6975853178c814`, `status_url` `/api/v1/competitions/4e549814-238e-529f-a048-6dc71fadd109/submission-check?source_sha256=4feadae11754c6f3c12ac4cf45c142d3cb55b1d09b427cdfcd6975853178c814`); GET status `passed`; confirm POST **201** at 2026-10-14T09:18:38Z, version **3**, `code_hash_short` `4feadae11754`, entry `active`, `effective` `next_round`. `GET /me/competitions` shows tank `current_version` 3. Trace metadata `version_id` `52ab3397-8dd2-46a2-aaa1-10b78c46a233` and `source_hash` `4feadae11754…` on all four jobs below.
  Same counters as version 2: star = `["pickup","star"]`; early center death = a `died` event with `tick < 400` (the cell on that tick is the respawn cell; the last prior cell is noted); decision fault = `fault` true over decision rows. Expert bar: early-center kill-gate down from **1/4**, stars **median ≥ 3**, legal faults **0**.

  | Job | Created | Seat | Place | Score | Stars | Early `died` tick < 400 | Last cell before that death | Decision faults | Kill-gate |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | `085e7fd3-c0d6-497e-8003-548378fc88cc` | 09:20Z | 2 | 3rd of 4 | 0.3333 | 1 (819) | 1 (352) | `[6, 7]` at tick 320 | 0/271 | fires |
  | `7b9315ca-b560-4108-8d83-b0b52cb243b8` | 09:25Z | 2 | 2nd of 4 | 0.6667 | 1 (361) | 0 | — | 0/467 | no |
  | `f7e29dc2-1f48-4379-be89-ddd3736ac237` | 09:30Z | 0 | 4th of 4 | 0 | 4 (271, 473, 618, 833) | 1 (384) | `[9, 14]` at tick 344 | 0/246 | fires |
  | `8f76e226-fe63-469b-8dde-238b8a1ab63e` | 09:35Z | 2 | 3rd of 4 | 0.3333 | 2 (484, 660) | 2 (161, 360) | `[8, 5]` at 129; `[9, 2]` at 328 | 0/446 | fires |

  Four-match roll-up: kill-gate **3/4** (version 2 was **1/4**). Stars 1, 1, 4, 2, **median 1.5** (bar was ≥ 3; version 2 median was 4). Legal faults **0** on every match (outcome `faults` for our seat is 0). Map center in these traces is `[10.5, 10.5]`.
- **Traces:** version-2 evidence files in the index. Version-3 training, replay, and job JSON are the `2026-10-14_v3_4feadae11754_<jobId>_*` files. Receipt: `traces/2026-10-14_v3_4feadae11754_submission.json`.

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
