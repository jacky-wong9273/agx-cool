# Multiplayer Tank Battle — report

Per-competition shipping + evidence log. **Do not** mix the other game into this file.

### 2026-11-07 12:40 HKT — sc1 kept after the post-50 check (no new tip)

- **Why:** The first-50 keep left 36 later matches unverified, and every sc1 match since `a43808fe` needed a hash check plus a fresh `live.py rate` before any tip change.
- **What changed:** Nothing in `tank/runscript.js`. Nothing was posted. Poker files were not edited. Decision **KEEP**.
- **Data-driven results:** 283 succeeded rated MAIN matches from `a43808fe` (`2026-11-06T05:05:03Z`) through `ca4c09bc-c56a-43e9-a2aa-0523e5d1ac47` (`2026-11-07T04:35:10Z`) all carry source hash `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`, version id `d7d4a927-d205-4c3b-a7f6-eb753309e16d`, and speech `sc1`. Decision faults 0 and outcome faults 0. The first 50 export sha256 values match the previous cycle. The old post-50 block of 36 is inside this set. `tank.scripted.live.rate` from `33e31710`, seed 7, 300 bootstraps, board fetched `2026-11-07T03:55:13Z`, scale s = 1000 on 399 career jobs: v7 rating **2130** (90% interval 1760–2490, mean place 2.38) and the 274-match sc1 window **2540** (2390–2670, mean place 2.325). Difference **+410**, one-sided 90% lower bound **+100**. Fresh seed 11 gives the same point ratings and a lower bound of **+90**. The 224 matches after the first 50 rate **2390**, difference +260, lower bound −50 (seed 11: −90). Blocks of 50 after the first sit at 2430, 2380, 2340, and 2350, each with a negative lower bound. At s = 925 the point ratings are v7 2120 and sc1 2520. Live tank at `2026-11-07T04:40:29Z` is still version **8** (`x-request-id` `69e41eb98670458abe2cda48e01a7afa`), rank 120, rating 2409.05, 6,864 games. Version-8 source sha256 matches `tank/runscript.js` (`x-request-id` `3203c06822df4c1aab888cf0ee90db3f`).
- **Traces:** `traces/2026-11-07_12hkt_keep.json`, `traces/2026-11-07_12hkt_sc1_matches.jsonl`, `traces/2026-11-07_12hkt_rate_jobs.json`, `traces/2026-11-07_12hkt_board.json`, `traces/2026-11-07_12hkt_weak_rounds.md`.

### 2026-11-06 20:32 HKT — sc1 first 50 KEEP (no new tip)

- **Why:** The pre-registered gate in `traces/2026-11-06_sc1_ea180f6d482e_tip.json` is due. Keep sc1 if, at 50 rated succeeded MAIN matches, its `live.py rate` point rating on `jacky-wong9273` is above v7’s last 50 before the switch.
- **What changed:** Nothing in `tank/runscript.js`. Nothing was posted. Poker was not edited. Decision **KEEP**.
- **Data-driven results:** Both blocks are 50 rated succeeded MAIN matches. v7 is `b2f7cad3` `2026-11-06T00:55:03.223805Z` through `6d317fa3` `2026-11-06T05:00:03.028690Z`, source hash `f3cc65aa0dbbf4b28d515fa241bfc7f93cda75b17bf316ebe2a6690ef8671719` on every match, and it matches the frozen list (0 id/place/seat mismatches). sc1 is `a43808fe` `2026-11-06T05:05:03.030117Z` through `5f5aaa58` `2026-11-06T09:10:09.769174Z` (window end `2026-11-06T09:15:06.802403Z`), source hash `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` on every match. Decision faults 0 and outcome faults 0 on both blocks. `tank.scripted.live.rate` from `33e31710`, seed 7, 300 bootstraps, board fetched `2026-11-06T12:14:38Z`: scale s = 925 on 200 career jobs, **v7 rating 2120** (90% interval 1750–2490, mean place 2.38), **sc1 rating 3200** (2850–3540, mean place 1.74). Difference **+1080**, one-sided 90% lower bound +680. The keep rule is the point rating. A scale fit on the 100 window jobs only (s = 600) gives v7 2070 and sc1 2840, difference +770. Live tank at `2026-11-06T12:32:16Z` is still version **8**, `ea180f6d482e` (`x-request-id` `27909031e3e64d3ebfbf1dc13a0cd8db`), rank 138, rating 2276.72, 6,671 games. Version-8 source sha256 matches `tank/runscript.js`.
- **Traces:** `traces/2026-11-06_20hkt_sc1_first50_keep.json`, `traces/2026-11-06_20hkt_sc1_first50_matches.jsonl`, `traces/2026-11-06_20hkt_rate_jobs.json`, `traces/2026-11-06_20hkt_board.json`, `traces/2026-11-06_20hkt_weak_rounds.md`.

### 2026-11-06 — MAIN tip sc1, tuned scripted controller (skip TEST)

- **Why:** Jacky tip-go 2026-11-06: put sc1 on MAIN and skip TEST blocks A–B–C–A′. The candidate is the tuned scripted controller from [PR #122](https://github.com/jacky-wong9273/agx-cool/pull/122) @ `33e31710` (`docs/tank/DIG_sc1.md`). On the simulator, against frozen MAIN v7, sc1’s place delta was **−1.211** (SE 0.046, upper bound −1.136, 200 paired seeds × 4 rotations, stream 63,000,000). Against stock `controller.js` on mixture tables the delta was **−0.818** (upper bound −0.740). The worst table type versus v7 was field at −0.906. QuickJS budget projection was 0.51 s in the worst recorded seat, 0 throws. Those are simulator numbers. The TEST transfer blocks were the planned live check. Jacky asked to skip them and tip MAIN.
- **What changed:** `tank/runscript.js` replaced with the exact `sc1.js` bytes. sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`, 17,027 bytes. Confirmed before overwrite: the file on `main` `1c8454a` was the v8.6 `net_08` TEST net, sha256 `e2a26cd7c0db55b1f39bdbb3cefbedb4cfee486c4ef4cdaab57384371398d1d1`, 777,605 bytes (`82cbdcb`), not MAIN v7. Live MAIN tank at the pre-check was still version **7**, `code_hash_short` `f3cc65aa0dbb` (`GET /me/competitions`, `x-request-id` `23b5633d371143909b7f45f4836aff57`; version 7 source sha256 `f3cc65aa0dbbf4b28d515fa241bfc7f93cda75b17bf316ebe2a6690ef8671719`, `x-request-id` `58ecd8939c0540f4b08b80610cfdf1da`). Shield loadout. Speech tag `sc1`. Entrypoint `act` → kit `onIdle`. It does not walk onto a rival’s firing line, holds within 6 of center on a covered cell, fires when `fireCd <= 2` out to `fireRange` 8.353, and shields on a 14-step look at radius 0.449. Full `P` and the keep-or-rollback rule are in the tip trace. `tank/v7_control.js` is on this branch only as the rollback blob (sha256 `2ed1c7b4cbe94a9be677246ef62ac90d67b5102578cef0376e99a5cce9d5fa11`): MAIN v7 behaviour, one header line, so a later post is not an HTTP 409 duplicate of `f3cc65aa…`. `tank/scripted/` was not added. Poker was not edited (`poker/runscript.js` sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`).
- **Keep or rollback (pre-registered, not decided):** After 50 rated succeeded MAIN matches of sc1, keep it only if the sc1 block’s `live.py rate` rating is above the rating of v7’s last 50 MAIN matches before the switch. The account name is `jacky-wong9273`. The sc1 window starts at the first round assigned this version (`effective: next_round`; drop the in-flight v7 round). The comparison is the point rating, not the TEST one-sided lower bound. If sc1 is not above v7, replace `tank/runscript.js` with `tank/v7_control.js` and post that file the same way. Do not decide before 50 sc1 matches. Command and windows: `traces/2026-11-06_sc1_ea180f6d482e_tip.json`.
- **Data-driven results:** Pre-tip live standing for version 7 was rank 202, rating 2000.14, 6,579 games. After confirm, tank `current_version` is **8**. The round in flight at confirm stayed v7. The first version-8 match is job `a43808fe-c163-434e-9aea-5317b17b9e72` (created `2026-11-06T05:05:03.030117+00:00`, place 2). That single place is not a rating. v7’s last 50 rated matches before that created_at run from `b2f7cad3` (`2026-11-06T00:55:03Z`) through `6d317fa3` (`2026-11-06T05:00:03Z`). Their mean place is 2.38, which is a description of the set, not the keep metric. Keep or rollback still waits for 50 rated sc1 matches and one `live.py rate` of both blocks.
- **What posted:** From `main` `dca7e2cf10f32eb409fcf2118df2a07fcaaa8fa3` ([PR #123](https://github.com/jacky-wong9273/agx-cool/pull/123)), `./scripts/submit.sh tank` with MAIN `AGX_COOL_API_KEY` (`notes` `ship dca7e2c: tank`). The test key was not used. Poker was not posted. POST **202** `admission_checking` (`request_id` `262cddd7-b8e4-5c8b-8e6c-d6807541c91b`, `source_sha256` `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`, `status_url` `/api/v1/competitions/4e549814-238e-529f-a048-6dc71fadd109/submission-check?source_sha256=ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`). `submit.sh` does not print the POST `x-request-id`. GET status **200** `passed` (`x-request-id` `d9d7f5333f6449e7a06c0c791f9426de`). Confirm POST **201** at `2026-11-06T05:01:05.564344+00:00`, version **8**, platform `code_hash` `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`, `code_hash_short` `ea180f6d482e`, entry `active`, `effective` `next_round`. `GET /me/competitions` tank `current_version` 8 (`x-request-id` `ae55262fc9854805b9295321659f0738`). `GET .../versions/8` source sha256 matches the file (`x-request-id` `361c05b80b3347f5b640d0b2207d26ae`). Poker on that read was still version 10, `9fb1d1cdee0b`.
- **Traces:** `traces/2026-11-06_sc1_ea180f6d482e_tip.json`.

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
| 2026-11-06 20:32 HKT | sc1 `ea180f6d482e` kept | v7 `b2f7cad3`…`6d317fa3`; sc1 `a43808fe`…`5f5aaa58` | `traces/2026-11-06_20hkt_sc1_first50_keep.json` and the matches, rate-jobs, and board files beside it | First-50 gate. `live.py rate` 3200 > 2120. KEEP. No new tip. |
| 2026-11-06 | sc1 `ea180f6d482e` from `33e31710` | version 8, admission `262cddd7-b8e4-5c8b-8e6c-d6807541c91b`; first match `a43808fe-c163-434e-9aea-5317b17b9e72` | `traces/2026-11-06_sc1_ea180f6d482e_tip.json` | MAIN tip of the tuned scripted controller. v7’s previous 50 matches are frozen there. The 20:32 HKT entry above is the gate. |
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

### 2026-11-06 20:32 HKT — KEEP sc1 after 50 rated MAIN matches

The gate entry at the top of this file is the record. `tank/runscript.js` stays sc1. `tank/v7_control.js` was not posted. After the 50th sc1 match, 36 further rated matches through `2026-11-06T12:10:28Z` have mean place 2.50 and, at the same scale s = 925, point rating 2250 against v7’s 2120 (difference +130, one-sided 90% lower bound −300). That later block is outside the pre-registered gate.

### 2026-11-06 — MAIN tip sc1 (`tank/runscript.js` → agx.cool)

The full why / what / receipt is at the top of this file. agx.cool tank version **8**, `code_hash` `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. Trace: `traces/2026-11-06_sc1_ea180f6d482e_tip.json`.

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
