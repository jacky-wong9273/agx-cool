# Why this MAIN observe post

This is a mid-run Stage 2 snapshot of tank v10, iteration 1100, tipped to official MAIN because Jacky said to. It is not a finished G2 candidate and it is not a Stage 4 candidate. There is no scored official TEST window for this export, and there is no G2 or Stage 4 validation. This receipt does not claim a scored beat of MAIN, recipe success, a learning-bar pass, or MAIN-eligibility from a completed validation.

Jacky's exact words, independently verified in the Tank Game Expert 1:1 at 12:30 HKT Asia/Hong_Kong on 19 Nov 2026, were: "I think we can directly tip on main. GO".

The file posted here is the already-posted TEST v8 export. It was not re-exported. `export.py` was not run. The older iteration-1090 pin (`sha256` `dc06b0a466df5b85de8c2ac5396d154a4741c0e532cf4d291e36f0f2dab89892`) was not used.

## What the snapshot is

The export JS header says `tank-v10.0` and `trained on 297636126 decisions`. The weights line in that header is `sha256` `243461ee7b12de926a94a6cf02d6dcd193c77dce997df673588a0a19b330797c`. `V10_OPTS` is `{"loadout": "boost", "mode": "argmax"}`. The saved check file records the same weights hash, the same decision count, `stage` `main`, and `version` `tank-v10.0`.

Iteration 1100 and the training-run match count 288,240 come from the host pin `runs/main1/weights/latest_observe_20261119_113413.bin` on gpu2gate1, copied from the live `latest.bin` of job 141395. This receipt did not read or modify that job. The 24 matches inside `tank_v10_export_observe.js.check.json` are the equality-check matches (`recorded.matches`), not the training-run match count.

## Failed time gates, waived for this post only

`gates_passed` is false. That failure is the official time projection. Jacky explicitly waived it for this MAIN post. The waiver is an authorized exception for this post. It is not a recipe change.

| Projection | Value | Limit that stays written |
| --- | --- | --- |
| `projected_seat_cpu_s` | 7.591 | 5.0 |
| `projected_worst_call_ms` | 56.327 | 50.0 |
| `projected_init_s` | 1.532 | 1.0 |

`planning_factor` is 4.8 and `calls_assumed` is 600. Local QuickJS time was mean 2.104 ms per call, max 11.7347 ms, and `local_init_s_max` 0.3191. The 5.0 s `seat_cpu`, 50.0 ms worst-call, and 1.0 s init limits were not loosened and were not rewritten in the export or in any recipe. The bars stay as written in the saved check file.

## Behavior checks that passed

In the same check file: size true, training front end 10224/10224 equal, QuickJS 10224/10224 equal, 0 throws, fault injection true (1486 cases), cold start true (30 cases). `packet_faults` 0 and `forfeits` 0. Those passes do not make the time gates pass, and they do not make this snapshot a completed Stage 2 eval.

## Visual lead only

Jacky reported, from watching official TEST, that the tip did not run out of CPU, visually looked not bad, and appeared to be beating the live MAIN tip. That report is a visual lead only. It is not a scored beat of MAIN.

## What this post replaces, and what it leaves alone

This post replaces live MAIN sc45 version 9, `code_hash` `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, 17,631 bytes, created `2026-11-11T01:42:29.949634+00:00`, notes `ship 3f6fb66: tank`. That replacement is intended.

Official TEST is already tank version 8 with this same file: `code_hash` `26869856d763549bfe6ea1bb8dc88bab213441c35bca3a1a475a36b1eb26ea9a`, `request_id` `65c64487-5033-55e7-aa9a-b1e251f21863`, created `2026-11-19T03:57:14.169165+00:00` (11:57 HKT), notes `228` only, entry active, effective `next_round` from `2026-11-19T04:00:00+00:00` (12:00 HKT). The TEST receipt is PR 228. This work does not post to TEST again and does not change that entry.

`poker/runscript.js` is not changed. Poker is not posted. Locked `sc45.js` and `sc51.js` are not overwritten. No PR is merged. `VALIDATED.json` is not stamped. Job 141395 is not started, stopped, or otherwise touched.
