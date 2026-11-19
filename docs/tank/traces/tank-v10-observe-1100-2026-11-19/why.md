# Why this TEST observe post

This is a mid-run Stage 2 snapshot of tank v10, iteration 1100. It is not a finished G2 candidate and it is not a Stage 4 candidate. Official TEST windows after this post are for observation only. This receipt does not claim MAIN-eligibility, recipe success, or a learning-bar pass.

Jacky authorized a TEST-slot-only tip after the official export time projections failed. He understood the risks: the 5 second seat bar is missed on the projection, the live seat can time out or forfeit, and this post replaces live TEST sc51. MAIN stays untouched.

The saved check records `gates_passed` false. The official projections, and the limits that stay written, are:

| Projection | Value | Limit that stays written |
| --- | --- | --- |
| `projected_seat_cpu_s` | 7.591 | 5.0 |
| `projected_worst_call_ms` | 56.327 | 50.0 |
| `projected_init_s` | 1.532 | 1.0 |

`planning_factor` is 4.8 and `calls_assumed` is 600. Local QuickJS time was mean 2.104 ms per call, max 11.7347 ms, and `local_init_s_max` 0.3191. Jacky explicitly waived these failed official time projections for this TEST observe post only. The waiver is not a recipe change. The 5.0 s `seat_cpu`, 50.0 ms worst-call, and 1.0 s init limits were not loosened and were not rewritten in the export or in any recipe. The bars stay as written in `tank_v10_export_observe.js.check.json`. This post is an authorized exception for TEST observation.

Behavior checks in that same file passed: size true, training front end 10224/10224 equal, QuickJS 10224/10224 equal, 0 throws, fault injection true (1486 cases), cold start true (30 cases). `packet_faults` 0 and `forfeits` 0 in the check. Those passes do not make the time gates pass, and they do not make this snapshot a completed Stage 2 eval.

This replaces live TEST sc51 version 7, `code_hash` `60632ebb03a05551d06412022a629cc1e3f6b667d641f2257db9f34e68d5dc3f`, created `2026-11-12T08:45:18.286467+00:00`, notes `TEST sc51 60632ebb03a0 (tank/scripted)`. That entry had two official G0–G3 PASS windows (the 2026-11-13 00:00 HKT window, n = 88, and the 2026-11-13 08:00 HKT window, n = 96). A third official window was still pending. A pre-post read still showed that version 7 source. Replacing it ends that pending third window.

Live MAIN must remain sc45 version 9, `code_hash` `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, created `2026-11-11T01:42:29.949634+00:00`. A pre-post read of MAIN tank version 9 still matched that source, 17,631 bytes, notes `ship 3f6fb66: tank`. This work does not post to MAIN and does not change `poker/runscript.js`.
