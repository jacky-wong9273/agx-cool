# Tank sc51 — repairSteps 16 to 8 on live MAIN sc45

The bytes and the stopping rule are locked by `docs/tank/traces/sc51_2026-11-12/prereg.json` (sha256 `fe95d03c94c67431a08f0d850e5e9a8d476bc83e18f1f8e85ce06c5b7a4ad373`) before any match on stream `86_000_000`. This file is the preregistration. The match has not been run. No result is claimed here.

`closes_family` is false. This dig does not tip MAIN or TEST. MAIN stays sc45 version 9 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`. TEST stays sc45 version 6, the same hash. This file claims no live improvement.

## Why

The 08:00 HKT cycle kept live MAIN sc45 version 9. Rule B did not fire. That KEEP is not a gate for this cut and is not reopened. The mid-rank stall on that live file is context only. sc43 was the same `repairSteps` 16→8 cap against sc1 and was PASS S+ on consumed stream `78_000_000` (upper bound −0.02724572431212415). sc45 left `repairSteps` at 16 and is now the live file. This cut re-isolates that one cap against current MAIN. It does not close 8→4, aimed-line sc39–sc42, dodge, oneCast, turnAware, or the stopped leave, hold, no-fire, and line-avoid family.

## What

`tank/scripted/candidates/sc51.js` is `tank/scripted/candidates/sc45.js` with two `P` edits: speech `sc51`, `repairSteps` 8. The body after `@@P_END` is the sc45 body. `takeKit` still calls `goFor(me, game, avoid, atCell(kit.c), undefined, P.repairSteps)`. That `maxDist` is the only lever.

The file is 17,902 bytes, sha256 `60632ebb03a05551d06412022a629cc1e3f6b667d641f2257db9f34e68d5dc3f`. The reference is live MAIN sc45, sha256 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, 17,631 bytes, identical to `tank/runscript.js`. Held from that file: `dodge` 0, `turnAware` 1, `oneCast` 1, `repairFirstHp` 1, `repairHp` 2, `ammoSteps` 999, `starSteps` 27, `starRace` 0, `skillOnThreat` 1, `ammoAt` 1, `earlyNoTrade` 21, `holdR` 6, `coverWait` 1, `lineStep` 1, `lowRetreatHp` 0, `dodgeShielded` 1. `bankedCdLeave`, `earlyCdHold`, `nakedCdNoFire`, and `earlyCdLineAvoid` are absent and are not added as 1.

The kit-band counters are the sc43 bridge wrap, scored against sc45. A route in (8, 16] that sc51 refuses and sc45 takes is the lever. Short takes in [1, 8] remain. Candidate long takes in (8, 16] must be 0. Reference long refusals in that band must be 0. Band mismatches must be 0.

## Protocol

Stream `86_000_000`, 5400 seeds, four rotations, seed-clustered SE, z = 1.645. One primary test, sc51 against sc45, scored by `labels.decide` with `confirmatory=True`. Place delta is cand minus ref. Negative is better. An upper bound of exactly 0 is not a pass. The early-naked flag is the existing 1.0 percentage-point flag and does not rewrite the place label. A harmful breach under that rule is NO-GO_HARM. Stars, first-star tick, and stars at first death are descriptive and are not gates. Identical command hashes, or a command-hash split whose kit-band behaviour still matches, are STOPPED-as-null / II. A place pass with unmoved long-kit refusals is not this lever. The runner is `run.sh`. Evaluate exit 1, when the place upper bound is not below 0, is a measurement. The seed count stays 5400.

A QuickJS budget on seed base `91_000_000` is in `budget.json`, sha256 `c1538942e5284d119a06ae0dd8bb3ad47d7488713321adf6acf9d7e42e65891d`. Twenty-four matches, 7,742 calls, 0 throws, `checks.ok` true. Max act time is 2.3040480000000585 ms. Seat time at 600 calls is 0.49629204788261244 s. `91_000_000` is budget only. sc51 is not played there as a place measurement. `85_000_000` and `92_000_000` are not place measurements for this dig.

Parent: `ef6f6df6427bfed78125a5acbe8337a7d830fdaa`. That commit did not list `86_000_000`. Earlier registry rows are not rewritten.

## Result

Not run. Stream `86_000_000` is `reserved_confirmatory`. This commit does not consume it.

`tank/runscript.js` stays sc45 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`. `poker/runscript.js` stays `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`. Nothing was posted. No follow-on design is opened here.
