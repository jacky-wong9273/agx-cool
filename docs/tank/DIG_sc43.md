# Tank sc43 — local kit path budget

The measurement on stream `78_000_000` is in this commit. The bytes and the stopping rule were locked by `docs/tank/traces/sc43_2026-11-09/prereg.json` (sha256 `8180d2f023a0dcf3aa456f4c0a4f28460ec5b61eade4e98795ca5d15cddadafa`) in commit `b164e47e34e6fa5ca61acc714088a885c4ef2a94` before any match on that stream. The candidate, the scorer, and the kit-band counters were pushed in `866e4d2d4f24bcd7a87978d04cb3a93f6e8b33ac` before any `78_000_000` output existed.

`closes_family` is false. This dig does not tip MAIN or TEST. The verdict is **PASS**. The later TEST tip is `docs/tank/traces/sc43_2026-11-09/tip.json`: TEST tank version 5, `code_hash` `7696c1ab49949aea930efa65d36ecfc3da9e61e1ac09a73f47874f8746f9c50a`, created `2026-11-09T20:08:16.177686+00:00`. MAIN stays sc1 version 8. This file claims no live MAIN improvement.

## Why

sc40 on stream `75_000_000` was NO-GO_HARM: place label I versus sc1 (delta +0.006342592592592592, upper bound +0.015313694008074641) and H versus sc35. sc41 on stream `76_000_000` was I (delta +0.002384259259259259, upper bound +0.010364193633300812). sc42 on stream `77_000_000` is I on open PR 183 (delta −0.0005092592592592592, upper bound +0.0044049585779227015). Those three stay open. This dig does not reopen `aimedOn`, `exitAimed`, or the banked suppress, and it does not replay those streams.

sc43 is the sc1 bytes with one parameter change. `repairSteps` goes from 16 to 8. A repair kit whose route is longer than 8 and at most 16 is left. A kit at distance 8 or less is still taken. `takeKit` still calls `goFor` with `P.repairSteps` as `maxDist`. `ammoSteps` stays 999. The file is not sc35, and it does not bundle the TEST ammo cap.

## What

`tank/scripted/candidates/sc43.js` is `tank/scripted/candidates/sc1.js` with two `P` edits. Speech is `sc43`. `repairSteps` is 8. The body after `// @@P_END` is the sc1 body. `repairFirstHp` stays 1, `repairHp` stays 2, `ammoAt` stays 1, `ammoSteps` stays 999, and `lineStep` stays 1. The fire, skill, star, dodge, and wait keys stay at the sc1 values.

The file is 17,524 bytes, sha256 `7696c1ab49949aea930efa65d36ecfc3da9e61e1ac09a73f47874f8746f9c50a`. It contains no aim helper and no counter. The kit-band counts live in the bridge. A path in `(8, 16]` that `goFor` accepts is a long take. The same path that `goFor` refuses is a long refusal. A true return with distance in `[1, 8]` is a short take. A positive distance that disagrees with `(dist <= repairSteps)` increments the mismatch count. The wrapper returns `goFor`'s boolean and queues nothing of its own.

## Hypothesis

Kit takes whose route sits in `(8, 16]` fall against sc1. Kit takes at distance 8 or less remain. The net place effect versus sc1 is the question. A null file, a place label H, or an inconclusive interval does not tip. A place upper bound below 0, with faults at 0, the early-naked flag down, and a non-null lever, is a PASS. Stars, kills, and deaths are descriptive and do not change that label.

## Protocol

Stream `78_000_000`, 5400 seeds, four rotations, seed-clustered SE, z = 1.645. The planning SD recomputed from `screen_D.json` is 0.44138757910420257. At a smallest effect of 0.015 place, one-sided 5%, and 80% power, that SD asks for 5353.89137966444 seeds. The lock is 5400. One primary test, sc43 against sc1, scored by `labels.decide` with `confirmatory=True`. An upper bound of exactly 0 is not a pass. sc35 is not run. sc40, sc41, and sc42 are not played on this stream. Early-naked uses the existing 1.0 percentage-point flag and does not rewrite the place label. Identical command hashes are implementation-null. A long refusal above 0, or any command-hash difference, is a non-null lever. sc43 long takes, sc1 long refusals, and either side's band mismatch block an otherwise passing place result. The runner is `run.sh`.

A QuickJS budget on seed base `91_000_000` is in `budget.json`, sha256 `b5cd629781ce0efe9644d4988160af4e9b45a12d62a52e11ffea068812099931`. Twenty-four matches, 8,126 calls, 0 throws, `checks.ok` true. Max act time is 2.042626999999797 ms. Seat time at 600 calls is 0.46032110712832197 s.

Parent at the cut: `501f2350fcc63978f64118bc47ef9728b8259772`.

## Result

The preregistration commit is `b164e47e34e6fa5ca61acc714088a885c4ef2a94`. The alignment commit is `866e4d2d4f24bcd7a87978d04cb3a93f6e8b33ac`. The preregistration sha256 is `8180d2f023a0dcf3aa456f4c0a4f28460ec5b61eade4e98795ca5d15cddadafa`. The run started at `2026-11-09T17:49:59Z` and the verdict was written at `2026-11-09T19:26:29Z`. The evaluate progress clock is 4327 seconds. The harness exit code is 0 because the place upper bound is below 0.

The comparison used seeds `78000000` through `78005399`, four rotations, four workers, and the default holdout mixture. It has 43,200 compact rows. The scorer recomputed the place mean, SE, and upper bound from the JSONL shards and matched the harness fields. A separate script that does not import the scorer reproduced the place mean, SE, lower bound, and upper bound exactly, and the early-naked seed mean, SE, and upper bound exactly. The candidate's place mean is 1.4445601851851853. sc1's is 1.480023148148148.

| Comparison | Place means | Delta | SE | Lower bound | Upper bound | Label |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| sc43 − sc1 | 1.4445601851851853 − 1.480023148148148 | −0.03546296296296296 | 0.004995281854613259 | −0.043680201613801775 | −0.02724572431212415 | S+ |

The primary label is **S+**. Release status is **PASS**. `closes_family` is false. This dig does not tip. The later TEST tip posted these bytes as version 5. MAIN stays sc1 version 8 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. Receipt: `docs/tank/traces/sc43_2026-11-09/tip.json`.

Errors are 0 and fallbacks are 0 on both sides. Command hashes differ from sc1 on 16,087 of 21,600 paired rows, and outcome rows differ on 15,436. The lever is not null.

| Count | sc43 | sc1 |
| --- | ---: | ---: |
| Long-kit refusals, path in (8, 16] | 1,113,139 (16,476 rows) | 0 |
| Long-kit takes, path in (8, 16] | 0 | 224,458 (16,476 rows) |
| Short-kit takes, path in [1, 8] | 209,518 (15,171 rows) | 410,832 (19,999 rows) |
| Band mismatches | 0 | 0 |

The 16,476 rows match on both sides of the long band. sc43 refuses that band and sc1 takes it. Short takes remain on sc43. The short-take totals differ because the matches diverge after the refusal. The mismatch count is 0, so the counter agrees with `goFor` on every positive distance it saw.

The early-naked flag is down. The rate difference is +0.007962962962962963 (340 rows only on sc43, 168 only on sc1, McNemar p 1.8543483255107772e-14) and the upper bound is +0.00972386399919946, under the locked margin of 0.01. Row counts are 3,507 versus 3,335. The point estimate is higher for sc43. The flag stays down because the upper bound is under the margin. The place label is unchanged.

Stars, kills, and deaths are descriptive. Versus sc1, the seed-clustered star delta is +0.6324074074074074 (SE 0.023841125851918853, lower bound +0.5931887553810009, upper bound +0.6716260594338139). Means are 6.241527777777778 versus 5.609120370370371. Kills are +0.018703703703703705 (SE 0.00842642316564097, lower bound +0.004842237596224309). Deaths are +0.24263888888888888 (SE 0.006568210372241901, lower bound +0.23183418282655094). Means are 1.5943981481481482 versus 1.3517592592592593. Deaths are higher, and that bound is above 0. The lock does not use that count as a pass bar.

sc35 was not run. The line-exit family is not closed. Stream `78_000_000` is consumed. The harness summary still says `reserved_confirmatory` because that was the registry status when the run started. This commit marks the stream consumed. The full paired file is sha256 `13b7be049da61a69f7ebadc474772b05ff8ec2a65601e94cedcfac6327439c7b` (145,205,156 bytes). The committed rows are the JSONL shards.

`tank/runscript.js` stays sc1 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. `poker/runscript.js` stays `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`. Nothing was posted. No follow-on design is opened here.
