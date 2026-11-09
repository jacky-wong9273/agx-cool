# Tank sc44 — route planner turnAware 0

The measurement on stream `79_000_000` is in this commit. The bytes and the stopping rule were locked by `docs/tank/traces/sc44_2026-11-09/prereg.json` (sha256 `4f5ccd63b8c639c1a8d603e18644a7c220c4ce51051682e603aecce41f21db02`) in commit `3affda464ba129e3d7fbc902a56a589c3101885b` before any match on that stream. The candidate, the scorer, and the route counters were pushed in `7f85b0d2ed0fc0a1cf7ee086fbb3d48b22853aa8` before any `79_000_000` output existed.

`closes_family` is false. This dig does not tip MAIN or TEST. The verdict is **NO-GO_HARM**. MAIN stays sc1 version 8. TEST stays sc43 version 5.

## Why

sc40 on stream `75_000_000` was NO-GO_HARM: place label I versus sc1 and H versus sc35. sc41 on stream `76_000_000` was I (delta +0.002384259259259259, upper bound +0.010364193633300812). sc42 on stream `77_000_000` was I (delta −0.0005092592592592592, upper bound +0.0044049585779227015). Those three stay open. sc43 on stream `78_000_000` was PASS S+ with `repairSteps` 8 (delta −0.03546296296296296, upper bound −0.02724572431212415) and was later posted as TEST version 5. This dig does not stack that kit cap, does not reopen `aimedOn`, `exitAimed`, or the banked suppress, and does not replay those streams.

sc44 is the sc1 bytes with one parameter change. `turnAware` goes from 1 to 0. `route` then returns the BFS step-shortest path instead of the Dijkstra turn-cost path. Dijkstra still charges 3 per cell and 1 per 90-degree turn, and both planners report step distance. `repairSteps` stays 16. `ammoSteps` stays 999. The file is not sc43 and it is not sc35.

## What

`tank/scripted/candidates/sc44.js` is `tank/scripted/candidates/sc1.js` with two `P` edits. Speech is `sc44`. `turnAware` is 0. The body after `// @@P_END` is the sc1 body. `repairSteps` stays 16, `ammoSteps` stays 999, `repairFirstHp` stays 1, `repairHp` stays 2, `ammoAt` stays 1, and `lineStep` stays 1. The fire, skill, star, dodge, and wait keys stay at the sc1 values.

The file is 17,461 bytes, sha256 `8f8c96599af00b3aa072991140da62d5df23eb1cbd67f58d5bd570f1189458a2`. It contains no aim helper and no counter. The route counts live in the bridge. The wrapper calls the planner `turnAware` selects, then the other planner, and returns the selected route. The second call queues nothing. A BFS selection increments `route_bfs`. A Dijkstra selection increments `route_dijkstra`. A disagreement on existence, first direction, or step distance increments `route_split`. A first-direction disagreement increments `route_dir_split`. A missing route counts as direction −1.

## Hypothesis

The place effect of step-shortest routes versus turn-cost routes, against sc1, is the question. A null file, a place label H, or an inconclusive interval does not tip. A place upper bound below 0, with faults at 0, the early-naked flag down, and a non-null command-hash lever, would be a PASS. Stars, kills, and deaths are descriptive and do not change that label. Route splits are soft and do not replace the command-hash lever.

## Protocol

Stream `79_000_000`, 5400 seeds, four rotations, seed-clustered SE, z = 1.645. The planning SD is the same 0.44138757910420257 used by sc40 through sc43. At a smallest effect of 0.015 place, one-sided 5%, and 80% power, that SD asks for 5353.89137966444 seeds. The lock is 5400. One primary test, sc44 against sc1, scored by `labels.decide` with `confirmatory=True`. An upper bound of exactly 0 is not a pass. sc35 and sc43 are not run. sc40, sc41, and sc42 are not played on this stream. Early-naked uses the existing 1.0 percentage-point flag and does not rewrite the place label. Identical command hashes are STOPPED-as-null. A command-hash difference is a non-null lever. sc44 Dijkstra selections, a zero sc44 BFS count, sc1 BFS selections, or a zero sc1 Dijkstra count block an otherwise passing place result. The runner is `run.sh`.

A QuickJS budget on seed base `91_000_000` is in `budget.json`, sha256 `c030ffdd77e0c68f2b514c1f797bca45918e4bca26924d400ec55d40183d5901`. Twenty-four matches, 7,924 calls, 0 throws, `checks.ok` true. Max act time is 2.3278040000001 ms. Seat time at 600 calls is 0.38671564036263395 s.

Parent at the cut: `c8703be1463786c5cc7a072364429f5d54aa1cc1`.

## Result

The preregistration commit is `3affda464ba129e3d7fbc902a56a589c3101885b`. The alignment commit is `7f85b0d2ed0fc0a1cf7ee086fbb3d48b22853aa8`. The preregistration sha256 is `4f5ccd63b8c639c1a8d603e18644a7c220c4ce51051682e603aecce41f21db02`. The run started at `2026-11-09T20:27:22Z` and the shell recorded the process exit at `2026-11-09T22:55:32Z`. The evaluate progress clock at 43200 of 43200 tasks is 4540 seconds. The harness exit code is 1 because the place upper bound is not below 0.

The comparison used seeds `79000000` through `79005399`, four rotations, four workers, and the default holdout mixture. It has 43,200 compact rows. The scorer recomputed the place mean, SE, and upper bound from the JSONL shards and matched the harness fields. A separate script that does not import the scorer reproduced the place mean, SE, lower bound, and upper bound exactly, and the early-naked seed mean, SE, and upper bound exactly. The candidate's place mean is 1.5636805555555555. sc1's is 1.4766898148148149.

| Comparison | Place means | Delta | SE | Lower bound | Upper bound | Label |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| sc44 − sc1 | 1.5636805555555555 − 1.4766898148148149 | +0.08699074074074074 | 0.007104639752732129 | +0.07530360834749639 | +0.0986778731339851 | H |

The primary label is **H**. The lower bound is above 0 at z = 1.645 and at the one-test Bonferroni z of 1.6448536269514715, so the label strength is fw and that comparison's `retire_setting` flag is true. `closes_family` is false. Release status is **NO-GO_HARM**. Nothing is tipped. MAIN stays sc1 version 8 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. TEST stays sc43 version 5 `7696c1ab49949aea930efa65d36ecfc3da9e61e1ac09a73f47874f8746f9c50a`.

Errors are 0 and fallbacks are 0 on both sides. Command hashes differ from sc1 on 21,597 of 21,600 paired rows, and outcome rows differ on 21,509. The lever is not null. The 21,597 command-hash rows are the same rows on which both sides recorded a route split. Three rows match sc1 on the command hash and record no split.

| Count | sc44 | sc1 |
| --- | ---: | ---: |
| Planner calls | 3,352,448 | 3,369,246 |
| BFS selections | 3,352,448 | 0 |
| Dijkstra selections | 0 | 3,369,246 |
| Route splits | 521,331 (21,597 rows) | 627,659 (21,597 rows) |
| First-direction splits | 521,282 (21,597 rows) | 627,596 (21,597 rows) |

sc44 selected BFS on every route call. sc1 selected Dijkstra on every route call. The integrity counts do not fire. The place harm is the measurement of this switch.

The early-naked flag is up. The rate difference is +0.019166666666666665 (2,558 rows only on sc44, 2,144 only on sc1, McNemar p 1.6732171856720215e-09) and the upper bound is +0.024357183809763077, above the locked margin of 0.01. The flag does not change the place label. The place label is already H.

Stars, kills, and deaths are descriptive. Versus sc1, the seed-clustered star delta is −0.4327314814814815 (SE 0.026872853742159312, lower bound −0.47693732588733356, upper bound −0.3885256370756294). Means are 5.2380555555555555 versus 5.670787037037037. Kills are −0.06731481481481481 (SE 0.013448745302370127, upper bound −0.04519162879241595). Means are 3.931435185185185 versus 3.99875. Deaths are +0.06731481481481481 (SE 0.008055569354355951, lower bound +0.05406340322689927). Means are 1.4049537037037036 versus 1.3376388888888888. The lock does not use those counts as a pass bar.

sc35 and sc43 were not run. The line-exit family is not closed. Stream `79_000_000` is consumed. The harness summary still says `reserved_confirmatory` because that was the registry status when the run started. This commit marks the stream consumed. The full paired file is sha256 `abe40e33b3e95acd561d25f3a134e7a03dc75a41bda3077b44774173c27f077b` (153,350,442 bytes). The committed rows are the JSONL shards.

`tank/runscript.js` stays sc1 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. `poker/runscript.js` stays `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`. Nothing was posted. No follow-on design is opened here.
