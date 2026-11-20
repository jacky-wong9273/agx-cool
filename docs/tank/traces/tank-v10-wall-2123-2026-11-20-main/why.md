# Why this MAIN wall post

This is the 48-hour wall checkpoint of Stage 2 job 141395, tipped to official MAIN because Jacky authorized the tip and the seat-bar waiver. It is a time-limit checkpoint. `runs/main1/val_boost.json` was not written, because the time limit killed the post-train evaluate. This receipt records no scored G2 result and no Stage 4 result. It records no scored beat of MAIN.

Jacky's exact words, in the AGX Cool PA 1:1 at 11:42 HKT Asia/Hong_Kong on 20 Nov 2026, were: "Yes, tip MAIN with the waiver recorded" and "I have transferred the local file, tip main now".

The file posted here is the transferred export `tank_v10_export_wall.js`. It was not re-exported. `export.py` was not run. The iteration-1100 observe export (`sha256` `26869856d763549bfe6ea1bb8dc88bab213441c35bca3a1a475a36b1eb26ea9a`, 487,859 bytes) was not used. The iteration-2120 checkpoint (`sha256` `d686320213fb3e5141c829d4da706e7e425b895a0beab747a26be28500cd69a4`, 575,226,214 decisions) was not used. This branch starts at `main` `bf7f57c370a27b06306fcccabb8b688919493db5`. It does not start from unmerged PR 224, PR 228, or PR 229.

## What the checkpoint is

Job 141395 ran on gpu-4080-401 from the clean PR 224 tree `12d0e9feedf6a933bb88efd27bb3378d138ab6c7`. The job was cancelled at 10:20:55 HKT Asia/Hong_Kong on 20 Nov 2026 because it hit the 48-hour time limit. The last completed iteration is 2123. Host-verified `trained_decisions` is 576,038,551. Host-verified training-run matches are 515,936. That match count is the training-run count from the host log. The 24 matches inside the check file are the equality-check matches.

The pin is `runs/main1/weights/latest_wall_20261120_102055.bin`, copied from `current_002123.bin`. Weights sha256 `786d222c945927ebb19e209f52bb9058275ed3314955d879dd98d6bac675fdbe` (84,226 float32). The export JS header names that same weights hash. `V10_OPTS` is `{"loadout": "boost", "mode": "argmax"}`. The saved check file records the same weights hash, the same byte length 487,868, and the same export sha256.

The last 10-iteration checkpoint still stored in `run.json` / `latest.bin` is iteration 2120. This tip uses the wall pin at iteration 2123.

## Exporter strings that are ignored

The export header says `UNTRAINED OR UNKNOWN TRAINING STATE: do not submit.` The check file left `trained_decisions` null, `stage` null, and submit text `these weights are untrained`. Those strings are the exporter not reading the fields off the pin path. These weights are trained. The receipt uses the host-verified iteration 2123 / 576,038,551 / 515,936 figures. The JS file was not edited to remove the header.

## Seat and worst-call projections, waived for this post only

`gates_passed` is false. Init passes. Seat CPU and worst call miss the written bars. Jacky waived that miss for this MAIN post and asked for the waiver to be recorded. The waiver is an authorized exception for this post. The documented limits stay 5.0 s, 50.0 ms, and 1.0 s. They were not loosened and were not rewritten in the export or in any recipe.

| Projection | Value | Limit that stays written | Result |
| --- | --- | --- | --- |
| `projected_seat_cpu_s` | 5.338 | 5.0 | fail |
| `projected_worst_call_ms` | 52.313 | 50.0 | fail |
| `projected_init_s` | 0.817 | 1.0 | pass |

`planning_factor` is 4.8 and `calls_assumed` is 600. Local QuickJS time was mean 1.57 ms per call (p50 1.4899, p99 3.2297, max 10.8986) and `local_init_s_max` 0.1701 s. The previous official MAIN file, the iteration-1100 observe export, projected 7.591 s / 56.327 ms / 1.532 s. This wall file is the file Jacky transferred for the replacement.

## Behavior checks that passed

In the same check file: size passed, training front end 9985/9985 equal, QuickJS 9985/9985 equal, 0 throws, fault injection passed (1486 cases, 0 illegal packets), cold start passed (30 cases, 26 with rivals in view, 0 timeouts or throws, 0 illegal packets). `packet_faults` 0, `forfeits` 0, `exceptions_caught_by_agent` 0. Those passes leave `gates_passed` false. They are not a scored G2 and they are not a Stage 4 validation.

## What this post replaces, and what it leaves alone

This post replaces official MAIN tank version 10, the iteration-1100 observe file. A MAIN read before this branch was cut (`GET /me/competitions/.../versions/10`, `x-request-id` `144c84bf6cf248c18d1b5ce6053c070d`) returned source sha256 `26869856d763549bfe6ea1bb8dc88bab213441c35bca3a1a475a36b1eb26ea9a`, 487,859 bytes, notes `229`, created `2026-11-19T04:42:47.283723+00:00`. That replacement is intended. The observe receipt is open PR 229. This branch does not contain that PR's tree.

Official TEST stays the existing v8 observe file of that same iteration-1100 export. This work does not tip TEST and does not use `agx_cool_test_api_key`.

`poker/runscript.js` is not changed. Poker is not posted. Locked `sc45.js` and `sc51.js` are not overwritten. No PR is merged. `VALIDATED.json` is not stamped. No GPU job is started. Job 141395 is not restarted.
