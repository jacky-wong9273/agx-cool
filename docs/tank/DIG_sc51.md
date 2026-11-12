# Tank sc51 — repairSteps 16 to 8 on live MAIN sc45

The measurement on stream `86_000_000` is in this commit. The bytes and the stopping rule were locked by `docs/tank/traces/sc51_2026-11-12/prereg.json` (sha256 `fe95d03c94c67431a08f0d850e5e9a8d476bc83e18f1f8e85ce06c5b7a4ad373`) in commit `416705d1a48e843ca99e37ba57877d4118b9e487` before any match on that stream.

`closes_family` is false. The verdict is **PASS**. The place label is **S+**. This dig does not tip MAIN or TEST. MAIN stays sc45 version 9 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`. TEST stays sc45 version 6, the same hash. This file claims no live improvement.

## Why

The 08:00 HKT cycle kept live MAIN sc45 version 9. Rule B did not fire. That KEEP is not a gate for this cut and is not reopened. The mid-rank stall on that live file is context only. sc43 was the same `repairSteps` 16→8 cap against sc1 and was PASS S+ on consumed stream `78_000_000` (upper bound −0.02724572431212415). sc45 left `repairSteps` at 16 and is the live file. This cut re-isolates that one cap against current MAIN. It does not close 8→4, aimed-line sc39–sc42, dodge, oneCast, turnAware, or the stopped leave, hold, no-fire, and line-avoid family.

## What

`tank/scripted/candidates/sc51.js` is `tank/scripted/candidates/sc45.js` with two `P` edits: speech `sc51`, `repairSteps` 8. The body after `@@P_END` is the sc45 body. `takeKit` still calls `goFor(me, game, avoid, atCell(kit.c), undefined, P.repairSteps)`. That `maxDist` is the only lever.

The file is 17,902 bytes, sha256 `60632ebb03a05551d06412022a629cc1e3f6b667d641f2257db9f34e68d5dc3f`. The reference is live MAIN sc45, sha256 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, 17,631 bytes, identical to `tank/runscript.js`. Held from that file: `dodge` 0, `turnAware` 1, `oneCast` 1, `repairFirstHp` 1, `repairHp` 2, `ammoSteps` 999, `starSteps` 27, `starRace` 0, `skillOnThreat` 1, `ammoAt` 1, `earlyNoTrade` 21, `holdR` 6, `coverWait` 1, `lineStep` 1, `lowRetreatHp` 0, `dodgeShielded` 1. `bankedCdLeave`, `earlyCdHold`, `nakedCdNoFire`, and `earlyCdLineAvoid` are absent and are not added as 1.

The kit-band counters are the sc43 bridge wrap, scored against sc45. A route in (8, 16] that sc51 refuses and sc45 takes is the lever. Short takes in [1, 8] remain. Candidate long takes in (8, 16] must be 0. Reference long refusals in that band must be 0. Band mismatches must be 0.

## Protocol

Stream `86_000_000`, 5400 seeds, four rotations, seed-clustered SE, z = 1.645. One primary test, sc51 against sc45, scored by `labels.decide` with `confirmatory=True`. Place delta is cand minus ref. Negative is better. An upper bound of exactly 0 is not a pass. The early-naked flag is the existing 1.0 percentage-point flag and does not rewrite the place label. A harmful breach under that rule is NO-GO_HARM. Stars, first-star tick, and stars at first death are descriptive and are not gates. Identical command hashes, or a command-hash split whose kit-band behaviour still matches, are STOPPED-as-null / II. A place pass with unmoved long-kit refusals is not this lever. The runner is `run.sh`. The seed count was not resized after the run.

A QuickJS budget on seed base `91_000_000` is in `budget.json`, sha256 `c1538942e5284d119a06ae0dd8bb3ad47d7488713321adf6acf9d7e42e65891d`. Twenty-four matches, 7,742 calls, 0 throws, `checks.ok` true. Max act time is 2.3040480000000585 ms. Seat time at 600 calls is 0.49629204788261244 s. `91_000_000` is budget only. sc51 was not played there as a place measurement. `85_000_000` and `92_000_000` were not place measurements for this dig.

Parent at the preregistration: `ef6f6df6427bfed78125a5acbe8337a7d830fdaa`. That commit did not list `86_000_000`. Earlier registry rows were not rewritten.

## Result

The preregistration commit is `416705d1a48e843ca99e37ba57877d4118b9e487`. The preregistration sha256 is `fe95d03c94c67431a08f0d850e5e9a8d476bc83e18f1f8e85ce06c5b7a4ad373`. The run started at `2026-11-12T05:00:39Z` and the evaluate process ended at `2026-11-12T08:04:45Z`. The evaluate progress clock at 43200 of 43200 tasks is 4751 seconds. The harness exit code is 0. Archive finished at `2026-11-12T08:04:48Z` and the verdict was written at `2026-11-12T08:04:50Z`.

The comparison used seeds `86000000` through `86005399`, four rotations, four workers, and the default holdout mixture. It has 43,200 compact rows. The scorer recomputed the place mean, SE, and upper bound from the JSONL shards and matched the harness fields. A separate script that does not import the scorer reproduced the place mean, SE, lower bound, and upper bound exactly, and the early-naked seed mean, SE, lower bound, and upper bound exactly. The candidate's place mean is 1.3580555555555556. sc45's is 1.379375.

| Comparison | Place means | Delta | SE | Lower bound | Upper bound | Label |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| sc51 − sc45 | 1.3580555555555556 − 1.379375 | −0.021319444444444443 | 0.004488286864656945 | −0.02870267633680512 | −0.013936212552083767 | S+ |

The primary label is **S+**. The upper bound is strictly below 0. Release status is **PASS**. The lever is not null. Nothing is tipped. MAIN stays sc45 version 9. TEST stays sc45 version 6. `closes_family` is false. This is not a live-improvement claim.

Errors are 0 and fallbacks are 0 on both sides. Command hashes differ from sc45 on 15,921 of 21,600 paired rows. Outcome rows differ on 15,302.

| Count | sc51 | sc45 |
| --- | ---: | ---: |
| Long-kit refusals, dist in (8, 16] | 1,130,142 (16,380 rows) | 0 |
| Long-kit takes, dist in (8, 16] | 0 | 227,091 (16,380 rows) |
| Short-kit takes, dist in [1, 8] | 215,631 (15,526 rows) | 420,266 (20,071 rows) |
| Band mismatches | 0 | 0 |

Moved rows are 16,380. Rows whose long-band counters still match are 5,220. Those two partitions cover all 21,600 paired rows. sc51's long takes are 0, sc45's long refusals are 0, and both mismatch counts are 0, so the integrity checks do not fire. Short takes remain on both sides. The short-take totals are not equal: refusing the long route changes later kit chances, and sc51 records fewer short takes than sc45. The locked check is that both totals stay above 0. They do.

The early-naked flag is down. The rate difference is +0.005046296296296296 (291 rows only on sc51, 182 only on sc45, McNemar p 6.134144328225832e-07) and the upper bound is +0.006695392845992254, below the locked margin of 0.01. Row counts are 3,011 versus 2,902. The flag does not change the place label.

Stars, first-star tick, and stars at first death are descriptive. Versus sc45, the seed-clustered star delta is +0.6237037037037036 (SE 0.02342552642353119, lower bound +0.5851687127369949, upper bound +0.6622386946704124). Means are 6.618148148148149 versus 5.9944444444444445. First-star tick, on 21,244 rotations where both sides recorded a tick, has delta −5.935817901234568 (SE 0.3662249763874819, lower bound −6.538257987391976, upper bound −5.33337781507716). Marginal means are 201.110061275083 versus 206.8953308668571. Stars at first death, on 5,303 seeds with a paired death, have delta +0.0896033691621095 (SE 0.0107217280855808, lower bound +0.07196612646132908, upper bound +0.10724061186288991). Marginal means are 1.9724050095521122 versus 1.7646882852698336. Kills are +0.0022222222222222222 (SE 0.008188736100236979, lower bound −0.011248248662667607, upper bound +0.015692693107112052). Deaths are +0.25504629629629627 (SE 0.006499718044515385, lower bound +0.24435426011306846, upper bound +0.26573833247952405). The first-star upper bound is below 0. That does not change the place label and does not select the status. The lock does not use those counts as a pass bar.

sc1 and sc43 were not the primary comparison. sc35, sc44, sc46, sc47, sc48, and sc50 were not run on this stream. The line-exit family is not closed. Leave, hold, no-fire, and line-avoid are not closed. `dodge`, `oneCast`, and `turnAware` are not closed. `repairSteps` 8→4 is not closed. Stream `86_000_000` is consumed. The harness summary still says `reserved_confirmatory` because that was the registry status when the run started. This commit marks the stream consumed. The full paired file is sha256 `5956878976e4e79fcf4f1c3aa31d26abc66db9aab9069e2081058ae67b36bbe7` (204,646,959 bytes). The committed rows are the JSONL shards.

`tank/runscript.js` stays sc45 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`. `poker/runscript.js` stays `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`. Nothing was posted. No follow-on design is opened here.
