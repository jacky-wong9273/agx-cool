# Tank sc49 — naked cooldown no-fire

The measurement on stream `84_000_000` is in this commit. The bytes and the stopping rule were locked by `docs/tank/traces/sc49_2026-11-10/prereg.json` (sha256 `87a31326de3efc64d47aa37d75f9817aefef1a4ca1c06afdacb5b802179598ba`) in commit `51a1ccc1754881ffb1ea724101fe21749c21a3ff` before any match on that stream. The candidate, the scorer, and the no-fire command counters were pushed in `3d98b6be1b2c629e40a5f7f33b1f2930d17ddb46` before any `84_000_000` output existed.

`closes_family` is false. The verdict is **NO-GO_HARM**. This dig does not tip MAIN or TEST. MAIN stays sc1 version 8 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. TEST stays sc45 version 6 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`. This file claims no live improvement.

## Why

sc48 on stream `83_000_000` is `confirmatory_consumed` (place label H, delta +0.1099537037037037, lower bound +0.09861557049566462, PR #195). Holding in the band and calling `aimOrWait` while naked on cooldown before tick 400 was the wrong repair. This file does not restack `earlyCdHold` and does not invent a milder hold. sc47 on stream `82_000_000` is `confirmatory_consumed` (place label H, lower bound +0.3768515259403759, PR #192). Walking out after a banked star was the wrong repair. This file does not restack `bankedCdLeave` and does not invent a milder leave.

sc46 on stream `81_000_000` is `confirmatory_consumed` (place label I) and is not reopened. This file does not stack `oneCast` 0. sc45 on stream `80_000_000` is TEST version 6 with `dodge` 0. This file keeps `dodge` at 1. sc43 keeps `repairSteps` at 16. sc44 keeps `turnAware` at 1. `ammoSteps` stays 999. `earlyNoTrade` stays 21. The sc40–sc42 line-exit family stays open.

sc49 is the sc1 bytes plus one combat lever. `P.nakedCdNoFire` goes from absent to 1. When that switch is on, `floor(center)` is computed once at the top of `onIdle` as `floorC`. The holdR `const c` and the blast-cell `const c` stay the sc1 lines. After the unchanged sc1 combat prefix, the existing no-trade test is also true when the shield is down, `skillCd` > 0, `(hp|0)` <= 1, tick < 400, and cheb(cell, floorC) <= 4. The next line stays `if (!noTrade && shootIfLined(me, game, targets)) return`. When the new conjunct is true the call does not call `shootIfLined` and does not return from a fire. It falls through the unchanged sc1 tail. There is no early `aimOrWait` return and no `goFor` leave-center branch. Stars are not required to be 0. Fire, dodge, bombs, casts, and the router otherwise stay the sc1 bytes.

## What

`tank/scripted/candidates/sc49.js` is `tank/scripted/candidates/sc1.js` with speech `sc49`, `P.nakedCdNoFire` 1, `floorC`, and the no-trade extension above. Every other `P` value is the sc1 value, including `dodge` 1, `oneCast` 1, `turnAware` 1, `repairSteps` 16, `ammoSteps` 999, `skillOnThreat` 1, `repairFirstHp` 1, `ammoAt` 1, `repairHp` 2, `earlyNoTrade` 21, `holdR` 6, `coverWait` 1, and `lineStep` 1. `bankedCdLeave` is absent. `earlyCdHold` is absent.

The file is 19,447 bytes, sha256 `5ad17841c9da56a94f93da60f30efc68f4fc162a420001de4e8c98436a5e9f53`. The count assignments queue nothing. `nofire_cmd_hash` folds the sanitized command on every call whose observation meets shield down, `skillCd` > 0, `(hp|0)` <= 1, tick < 400, and cheb(cell, floor(center)) <= 4, on both sides. The lever is a difference in that hash. A fire-tail count above 0 does not by itself make the lever non-null.

## Hypothesis

Skipping the lined shot in that naked low-hp center cell, then taking the sc1 tail, might improve place versus sc1 without the hold sc48 abandoned and without the leave sc47 abandoned. The measured answer is no. Place is worse. The early-naked rate rises. Stars fall by a small descriptive amount. Deaths rise. The death interval does not include 0. That death bound is descriptive and does not change the place label.

## Protocol

Stream `84_000_000`, 5400 seeds, four rotations, seed-clustered SE, z = 1.645. The planning SD is the same 0.44138757910420257 used by sc40 through sc48. At a smallest effect of 0.015 place, one-sided 5%, and 80% power, that SD asks for 5353.89137966444 seeds. The lock is 5400. One primary test, sc49 against sc1, scored by `labels.decide` with `confirmatory=True`. An upper bound of exactly 0 is not a pass. sc35, sc43, sc45, sc46, sc47, and sc48 are not played on this stream. Early-naked uses the existing 1.0 percentage-point flag and does not rewrite the place label. Identical command hashes, and a full command-hash difference whose no-fire hash still matches, are STOPPED-as-null. A reference predicate, fire-tail, leave, or hold count, a no-fire-hash difference with no fire-tail substitution, or a leave take or hold take under the gate, blocks the result. Rows that never meet the predicate must keep sc1's `cmd_hash`. The runner is `run.sh`.

A QuickJS budget on seed base `91_000_000` is in `budget.json`, sha256 `a26ef4002073711b90406935c3a6f5a5440cc604e519cad1196e749e6fffa7a7`. Twenty-four matches, 8,304 calls, 0 throws, `checks.ok` true. Max act time is 2.9202260000000813 ms. Seat time at 600 calls is 0.4846095357225547 s. `91_000_000` is budget only. sc49 was not played there as a place measurement.

Parent at the preregistration: `67f1532a97589b7a612130cab7555cba0b2fbdc6`. PR #195 had landed. The landed 83M sc48 row was kept as-is. The candidate file was copied from sc1 at `54bddcbbe4c8e8c215624d1e2c57a7c018cf4430`. Those sc1 bytes are unchanged on the parent.

## Result

The preregistration commit is `51a1ccc1754881ffb1ea724101fe21749c21a3ff`. The alignment commit is `3d98b6be1b2c629e40a5f7f33b1f2930d17ddb46`. The preregistration sha256 is `87a31326de3efc64d47aa37d75f9817aefef1a4ca1c06afdacb5b802179598ba`. The run started at `2026-11-10T11:57:15Z` and the evaluate process ended at `2026-11-10T15:45:29Z`. The evaluate progress clock at 43200 of 43200 tasks is 4940 seconds. The harness exit code is 1 because the place upper bound is not below 0. That exit is the measurement. The seed count stays 5400. Archive finished at `2026-11-10T16:18:41Z` and the verdict was written at `2026-11-10T16:18:49Z`.

The comparison used seeds `84000000` through `84005399`, four rotations, four workers, and the default holdout mixture. It has 43,200 compact rows. The scorer recomputed the place mean, SE, and upper bound from the JSONL shards and matched the harness fields. A separate script that does not import the scorer reproduced the place mean, lower bound, and upper bound exactly, and the early-naked seed mean, lower bound, and upper bound exactly. The place SE and the early-naked SE each differed by one binary digit (relative difference about 1.7e-16 and 1.3e-16), inside the harness agreement tolerance of 1e-12. The candidate's place mean is 1.5250925925925927. sc1's is 1.4813888888888889.

| Comparison | Place means | Delta | SE | Lower bound | Upper bound | Label |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| sc49 − sc1 | 1.5250925925925927 − 1.4813888888888889 | +0.0437037037037037 | 0.0052159564440300635 | +0.03512345535327425 | +0.05228395205413316 | H |

The primary label is **H**. The lower bound is above 0 at z = 1.645 and at the one-test Bonferroni z of 1.6448536269514715, so the label strength is fw and `retire_setting` is true. `closes_family` is false. Release status is **NO-GO_HARM**. Nothing is tipped. MAIN stays sc1 version 8. TEST stays sc45 version 6.

Errors are 0 and fallbacks are 0 on both sides. Command hashes differ from sc1 on 12,971 of 21,600 paired rows. `nofire_cmd_hash` differs on the same 12,971 rows. Outcome rows differ on 11,637. Localization rows are 0. The lever is not null. Fire-tail counts do not replace that hash.

| Count | sc49 | sc1 |
| --- | ---: | ---: |
| Predicate entries | 127,479 (14,976 rows) | 0 |
| Fire-tail substitutions | 39,435 (12,971 rows) | 0 |
| Leave takes | 0 | 0 |
| Hold takes | 0 | 0 |
| No-fire observation calls | 130,733 | 170,969 |

sc1's predicate, fire-tail, leave, and hold counts are 0. The no-fire hash differs, and every differing row has a fire-tail count above 0, so the integrity checks do not fire. No leave take and no hold take were counted under the gate. Ordinary sc1-tail pathing is not a leave or a hold. The place harm is the measurement of skipping the shot and falling through the sc1 tail.

The early-naked flag is up. The rate difference is +0.020787037037037038 (904 rows only on sc49, 455 only on sc1, McNemar p 1.3721252515538647e-34) and the upper bound is +0.023611975196572987, above the locked margin of 0.01. Row counts are 3,780 versus 3,331. The flag does not change the place label. The place label is already H, so the flag does not select BLOCKED.

Stars, kills, and deaths are descriptive. Versus sc1, the seed-clustered star delta is −0.04611111111111111 (SE 0.018281420205460804, lower bound −0.07618404734909413, upper bound −0.016038174873128086). Means are 5.637314814814815 versus 5.683425925925926. Kills are −0.13347222222222221 (SE 0.008602418959374282, upper bound −0.11932124303405152). Deaths are +0.04384259259259259 (SE 0.005156422690607805, lower bound +0.035360277266542756, upper bound +0.05232490791864243). The death interval does not include 0. The lock does not use those counts as a pass bar.

sc35, sc43, sc45, sc46, sc47, and sc48 were not run on this stream. The line-exit family is not closed. `dodge`, `oneCast`, the kit cap, `turnAware`, and `earlyNoTrade` are not closed. Stream `84_000_000` is consumed. The harness summary still says `reserved_confirmatory` because that was the registry status when the run started. This commit marks the stream consumed. The full paired file is sha256 `9e83213450224a97fce24db352109f7ad7c35b9ad5d421411be6fe460f59c302` (195,387,254 bytes). The committed rows are the JSONL shards.

`tank/runscript.js` stays sc1 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. `poker/runscript.js` stays `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`. Nothing was posted. No follow-on design is opened here.

## STOPPED_NOT_REOPENED

These exact moves stay closed:

- `turnAware` 0, sc44 on stream `79_000_000`, place label H.
- `bankedCdLeave`, sc47 on stream `82_000_000`, place label H, lower bound +0.3768515259403759, prereg lock `217430c611d7266580144f08e7bc7d8961e9a4d9`, alignment `6dbd16a5b91c27771e392aa091dd289ee99a1731`, prereg sha256 `0058bc20f5458a41e54a8139e9c0fe764d0dda30be433d630c81dc79d189949b`, verdict `docs/tank/traces/sc47_2026-11-10/verdict.json`, PR #192. No milder leave.
- `earlyCdHold`, sc48 on stream `83_000_000`, place label H, lower bound +0.09861557049566462, prereg lock `df4813293cf36aeae7a55057e7afaa164c730028`, alignment `33a9ed7b56492cb36a6b36a0bc58f0dde092121f`, prereg sha256 `65a85de4281585ce4e7632c581eab352ad8557465a670099893eb25b45723e2e`, verdict `docs/tank/traces/sc48_2026-11-10/verdict.json`, PR #195. No milder hold.
- sc2 kit-or-leave on a naked 0-star cooldown.
- `nakedCdNoFire`, this measurement, place label H. The predicate is not widened, `tick < 400` stays, and `earlyNoTrade` stays 21.

Parks still unused: `repairSteps` 8→4, and `retreatR` alone.

Still open, and not closed by this file: the sc40–sc42 line-exit family, `dodge` 0 as the live TEST bytes, `oneCast` 0 (sc46 label I), and the `repairSteps` 8 kit cap (sc43). `closes_family` is false.
