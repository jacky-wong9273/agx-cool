# Why this MAIN post

This is the finished Stage 2 tank v10 run, tipped to official MAIN because Jacky authorized the tip after training completed. The run reached the 2e9 decision cap. It was not cancelled by a Slurm time limit. Seat-bar projections pass the written limits. No seat-bar waiver is needed, and none is authorized for this export. The earlier waiver applied only to the iteration-2123 wall export.

Jacky's exact words, in the AGX Cool PA 1:1 at 11:06 HKT Asia/Hong_Kong on 30 Nov 2026, were: "The training is completed for the tank. Check the training results under C:\Users\jackywong\Projects\~\tank-v10-seat\. Tip it to main."

The file posted here is the transferred export `tank_v10_export.js`. It was not re-exported. `export.py` was not run. The iteration-1100 observe export (`sha256` `26869856d763549bfe6ea1bb8dc88bab213441c35bca3a1a475a36b1eb26ea9a`, 487,859 bytes) was not used. The iteration-2123 wall export (`sha256` `f597fd34ab5c361be54e17ff405deb2eb003d89cc36c535aea1a6f7a5b870c9a`, 487,868 bytes), which is current official MAIN tank version 11, was not used as the file to post. This tip replaces that version 11 entry. This branch starts at `main` `bf7f57c370a27b06306fcccabb8b688919493db5`. It does not start from unmerged PR 218, 224, 228, 229, 230, 231, 232, 235, 239, or any other open PR.

## What the finished run is

The training tree is PR 239 at `96f272dc3527da99982b35b051dcecf43c11fbe1`, the per-job 48-hour wall. This receipt branch is not that tree and does not merge PR 239.

Final job 144362 started at 09:27:56 HKT Asia/Hong_Kong on 28 Nov 2026 on gpu-4080-402 (RTX 4080 SUPER). It resumed at iteration 6581 / 1,792,538,802 decisions and finished the 2e9 cap. There was no Slurm time-limit cancel. Two earlier jobs on the same run hit the wall and were not the export:

- Job 142644 started 15:15:59 HKT on 23 Nov on gpu-4080-401 and was cancelled TIME LIMIT at 15:16:14 HKT on 25 Nov.
- Job 143289 started 16:25:35 HKT on 25 Nov on gpu-4080-402 at iteration 4321 / 1,175,446,472 decisions and was cancelled TIME LIMIT at 16:25:40 HKT on 27 Nov.

The finished run, from `run.json` and the job 144362 log, is version `tank-v10.0`, stage `main`, seed 1, loadout `boost`, mode `argmax`. Iteration 7340. `trained_decisions` 2,000,107,094. Matches 1,598,368. `train_seconds` 574697.4. `job_wall_s` 57463.3. Weights sha256 `a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4`. Preflight passed, and the preflight waiver set is empty.

The export JS header names that same weights hash and the same trained-decision count. The saved check file records the same weights hash, the same byte length 487,860, and the same export sha256 `0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe`. That hash was recomputed on this copy before the receipt was written.

## Seat bars pass, with no waiver

`gates_passed` is true. The documented limits stay 5.0 s, 50.0 ms, and 1.0 s. They were not loosened and were not rewritten in the export or in any recipe. No seat-bar waiver is recorded for this file.

| Projection | Value | Limit that stays written | Result |
| --- | --- | --- | --- |
| `projected_seat_cpu_s` | 2.316 | 5.0 | pass |
| `projected_worst_call_ms` | 25.858 | 50.0 | pass |
| `projected_init_s` | 0.284 | 1.0 | pass |

`planning_factor` is 4.8 and `calls_assumed` is 600. Local QuickJS time was mean 0.7056 ms per call (p50 0.7034, p99 0.9644, max 5.387) and `local_init_s_max` 0.0592 s. Size passed. The training front end is 11149/11149 equal. QuickJS is 11149/11149 equal, with 0 throws. Fault injection passed (1479 cases, 0 throws, 0 illegal packets). Cold start passed (30 cases, 26 with rivals in view, 0 timeouts or throws, 0 illegal packets). `packet_faults` 0, `exceptions_caught_by_agent` 0, `forfeits` 0. The equality-check match count in the check file is 24. That is not the training-run match count.

## Offline place reading, not a live G2 claim

`val_boost.json` was written. It is a 1200-seed validation of the candidate, loadout `boost` and mode `argmax`, against js sc45 sha256 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`. The candidate weights hash matches `run.json`. Delta is −0.5083333333333333 (candidate better). Standard error is 0.013472824681984855. Place is 1.1102083333333332 for the candidate and 1.6185416666666668 for the reference. Errors, faults, and forfeits are 0. The reading took 966.1 seconds. This is an offline calibration-pool place reading. It is not a live official G2 claim and it is not a Stage 4 claim.

## What this post replaces, and what it leaves alone

This post replaces official MAIN tank version 11, the iteration-2123 wall file. A MAIN read before this branch was cut (`GET /me/competitions`, `x-request-id` `460d67370a7347f28d2e342a3fd4c5eb`) showed tank current version 11, `code_hash_short` `f597fd34ab5c`, created `2026-11-20T03:56:25.125080+00:00`. `GET /me/competitions/.../versions/11` (`x-request-id` `40b401fefde14ec18a53de413f0c778d`) returned source sha256 `f597fd34ab5c361be54e17ff405deb2eb003d89cc36c535aea1a6f7a5b870c9a`, 487,868 bytes, notes `230`. The completed round on that read, job `d085ab77-f62a-4ec3-b549-278f3ecdc3a3`, from `2026-11-30T03:15:00+00:00` to `2026-11-30T03:20:00+00:00`, was still that version 11 hash. That replacement is intended. The wall receipt is open PR 230. This branch does not contain that PR's tree.

Official TEST stays the existing v8 observe file, the iteration-1100 export. This work does not tip TEST and does not use `agx_cool_test_api_key`.

`poker/runscript.js` is not changed. Poker is not posted. Locked `sc45.js` and `sc51.js` are not overwritten. No PR is merged. `VALIDATED.json` is not stamped. No GPU job is started.

## What the platform returned

The confirm POST returned 201 at `2026-11-30T03:22:33.382754+00:00` (11:22 HKT). The platform assigned tank version **12**. `code_hash` `0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe`, `request_id` `07641e74-cd08-59fa-a730-f0e4c13abcd9`, entry `active`, effective `next_round`, target round `2026-11-30T03:25:00+00:00` (11:25 HKT). Notes on that version are `241` only. The round already assigned, job `51d0d576-57ea-4cd5-9296-9bfb6a7c1544` from `2026-11-30T03:20:00+00:00`, stayed version 11. The call log is `tip.json`.
