# Tank sc50 — early cooldown line-avoid

The measurement on stream `85_000_000` is in this commit. The bytes and the stopping rule were locked by `docs/tank/traces/sc50_2026-11-10/prereg.json` (sha256 `8647d6369139d95aab8f56c9ae234c3654ba96da00a4621c1c94a33d990641c6`) in commit `2f6ce4a93615e4d16aabc6fe3a8e93683df55990` before any match on that stream. The candidate, the scorer, and the line-avoid command counters were committed in `9a86e0ea20758999792b23805bbe554c5aeb3596` before any `85_000_000` output existed.

`closes_family` is false. The verdict is **NO-GO_HARM**. This is not STOPPED-as-null and not STOPPED-as-hold-like. This dig does not tip MAIN or TEST. MAIN stays sc1 version 8 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. TEST stays sc45 version 6 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`. This file claims no live improvement.

## Why

sc49 on stream `84_000_000` is `confirmatory_consumed` (place label H, delta +0.0437037037037037, lower bound +0.03512345535327425, prereg lock `51a1ccc1754881ffb1ea724101fe21749c21a3ff`). Skipping the lined shot while naked at 1 hp inside Chebyshev 4 was the wrong repair. This file does not restack `nakedCdNoFire` and does not invent a milder no-fire. sc48 on stream `83_000_000` is `confirmatory_consumed` (place label H, lower bound +0.09861557049566462, prereg lock `df4813293cf36aeae7a55057e7afaa164c730028`). Holding in the band and calling `aimOrWait` was the wrong repair. This file does not restack `earlyCdHold` and does not invent a milder hold. sc47 on stream `82_000_000` is `confirmatory_consumed` (place label H, lower bound +0.3768515259403759). Walking out after a banked star was the wrong repair. This file does not restack `bankedCdLeave` and does not invent a milder leave.

sc46 on stream `81_000_000` is `confirmatory_consumed` (place label I) and is not reopened. This file does not stack `oneCast` 0. sc45 on stream `80_000_000` is TEST version 6 with `dodge` 0. This file keeps `dodge` at 1. sc43 keeps `repairSteps` at 16. sc44 keeps `turnAware` at 1. `ammoSteps` stays 999. `earlyNoTrade` stays 21. The sc40–sc42 line-exit family stays open.

sc50 is the sc1 bytes plus one path lever. `P.earlyCdLineAvoid` goes from absent to 1. When that switch is on, `floor(center)` is computed once at the top of `onIdle` as `floorC`. The holdR `const c` and the blast-cell `const c` stay the sc1 lines. The combat prefix stays the sc1 bytes: `skillOnThreat`, `escapeBombs`, `dodge`, `noTrade` is only `tick <= earlyNoTrade && !shield`, then `if (!noTrade && shootIfLined(me, game, targets)) return`, then the sc1 `skillHp`, `skillLineR`, and `lowRetreatHp` blocks. Immediately before `repairFirstHp`, and only while the shield is down, `skillCd` > 0, tick < 400, and cheb(cell, floorC) <= 4, every passable cell within cheb 6 of floorC that is lined at range 8 is added to the existing avoid set, except `me.cell`. Range 8 is the sc1 `lowRetreatHp` `safe()` cutoff. The cheb > 3 leave half of that helper is not used. The call then falls through the unchanged sc1 tail. There is no early `aimOrWait` return, no `goFor` leave-center branch, and no skip of `shootIfLined`. A failed route continues through the rest of the tail the same way sc1 already can.

## What

`tank/scripted/candidates/sc50.js` is `tank/scripted/candidates/sc1.js` with speech `sc50`, `P.earlyCdLineAvoid` 1, `floorC`, and the avoid-set addition above. Every other `P` value is the sc1 value, including `dodge` 1, `oneCast` 1, `turnAware` 1, `repairSteps` 16, `ammoSteps` 999, `skillOnThreat` 1, `repairFirstHp` 1, `ammoAt` 1, `repairHp` 2, `earlyNoTrade` 21, `holdR` 6, `coverWait` 1, `lineStep` 1, and `lowRetreatHp` 0. `bankedCdLeave` is absent. `earlyCdHold` is absent. `nakedCdNoFire` is absent.

The file is 24,542 bytes, sha256 `82cde86dbb4d62548f8ad2f6dda34cbff56d8286c60627eaf8f0fdc1a82ee2c3`. The count assignments queue nothing. `lineavoid_cmd_hash` folds the sanitized command on every call whose observation meets shield down, `skillCd` > 0, tick < 400, and cheb(cell, floor(center)) <= 4, on both sides. Hp is not part of that clause. The lever is non-null only when that hash differs and a tail go or turn rerouted around the enlarged avoid set. A dead-end `aimOrWait` count does not by itself make the lever non-null.

## Hypothesis

Adding lined cells inside that early cooldown band to the avoid set, then taking the sc1 tail, might improve place versus sc1 without the no-fire sc49 abandoned, the hold sc48 abandoned, and the leave sc47 abandoned. The measured answer is no. Place is worse. The early-naked rate rises. Stars fall. Deaths fall. Those star and death bounds are descriptive and do not change the place label. The early-naked flag is up and also does not change the place label, because the label is already H.

## Protocol

Stream `85_000_000`, 5400 seeds, four rotations, seed-clustered SE, z = 1.645. The planning SD is the same 0.44138757910420257 used by sc40 through sc49. At a smallest effect of 0.015 place, one-sided 5%, and 80% power, that SD asks for 5353.89137966444 seeds. The lock is 5400. One primary test, sc50 against sc1, scored by `labels.decide` with `confirmatory=True`. An upper bound of exactly 0 is not a pass. sc35, sc43, sc45, sc46, sc47, sc48, and sc49 are not played on this stream. Early-naked uses the existing 1.0 percentage-point flag and does not rewrite the place label. A place upper bound below 0 with that flag up is not a PASS. Identical command hashes, and a full command-hash difference whose line-avoid hash still matches, are STOPPED-as-null. A command difference whose only substitution is a dead-end `aimOrWait` is STOPPED-as-hold-like. A reference count, a leave take, a hold take, a fire skip, or a line-avoid-hash difference with neither a reroute nor a dead-end, blocks the result. Rows that never meet the predicate must keep sc1's `cmd_hash`. The runner is `run.sh`. The band, the tick window, and the lined range were not widened after the run.

A QuickJS budget on seed base `91_000_000` is in `budget.json`, sha256 `551d9c0bffe17b5049d65fc6863088704748b31e1c3b516d4f5aefff1436a7c8`. Twenty-four matches, 8,964 calls, 0 throws, `checks.ok` true. Max act time is 2.5862299999999117 ms. Seat time at 600 calls is 0.4993562196562166 s. `91_000_000` is budget only. sc50 was not played there as a place measurement.

Parent at the preregistration: `83d164cd4ff666555d24da1c3c5421325b0efb60`. PR #196 had landed. That commit did not list `85_000_000`. The landed 84M sc49 row was kept as-is. The landed 83M sc48 row was kept as-is. The candidate file was copied from sc1 at that parent. Those sc1 bytes are unchanged.

## Result

The preregistration commit is `2f6ce4a93615e4d16aabc6fe3a8e93683df55990`. The alignment commit is `9a86e0ea20758999792b23805bbe554c5aeb3596`. The preregistration sha256 is `8647d6369139d95aab8f56c9ae234c3654ba96da00a4621c1c94a33d990641c6`. The run started at `2026-11-10T17:08:08Z` and the evaluate process ended at `2026-11-10T19:05:55Z`. The evaluate progress clock at 43200 of 43200 tasks is 4828 seconds. The harness exit code is 1 because the place upper bound is not below 0. That exit is the measurement. The seed count stays 5400. Archive finished at `2026-11-10T19:05:57Z` and the verdict was written at `2026-11-10T19:06:00Z`.

The comparison used seeds `85000000` through `85005399`, four rotations, four workers, and the default holdout mixture. It has 43,200 compact rows. The scorer recomputed the place mean, SE, and upper bound from the JSONL shards and matched the harness fields. A separate script that does not import the scorer reproduced the place mean, lower bound, and upper bound exactly, and the early-naked seed mean, lower bound, and upper bound exactly. The place SE and the early-naked SE each differed by one binary digit, inside the harness agreement tolerance of 1e-12. The candidate's place mean is 1.4863194444444445. sc1's is 1.4718055555555556.

| Comparison | Place means | Delta | SE | Lower bound | Upper bound | Label |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| sc50 − sc1 | 1.4863194444444445 − 1.4718055555555556 | +0.014513888888888889 | 0.006476630754668445 | +0.003859831297459298 | +0.02516794648031848 | H |

The primary label is **H**. The lower bound is above 0 at z = 1.645 and at the one-test Bonferroni z of 1.6448536269514715, so the label strength is fw and `retire_setting` is true. `closes_family` is false. Release status is **NO-GO_HARM**. The lever is not null. Nothing is tipped. MAIN stays sc1 version 8. TEST stays sc45 version 6.

Errors are 0 and fallbacks are 0 on both sides. Command hashes differ from sc1 on 20,986 of 21,600 paired rows. `lineavoid_cmd_hash` differs on the same 20,986 rows. Outcome rows differ on 20,789. Localization rows are 0. Reroute takes are 50,367, so this is not STOPPED-as-null and not STOPPED-as-hold-like. Dead-end counts do not replace that reroute.

| Count | sc50 | sc1 |
| --- | ---: | ---: |
| Predicate entries | 988,241 (21,420 rows) | 0 |
| Reroute takes | 50,367 (16,764 rows) | 0 |
| Dead-end aimOrWait | 160,445 (20,594 rows) | 0 |
| Leave takes | 0 | 0 |
| Hold takes | 0 | 0 |
| Fire skips | 0 | 0 |
| Line-avoid observation calls | 1,210,936 | 1,132,760 |

sc1's predicate, reroute, dead-end, leave, hold, and fire-skip counts are 0. The line-avoid hash differs, reroute takes are above 0, and leave, hold, and fire-skip stay 0, so the integrity checks do not fire. Ordinary sc1-tail pathing is not a leave or a hold. `shootIfLined` still ran. The place harm is the measurement of enlarging the avoid set and falling through the sc1 tail. Dead-end `aimOrWait` substitutions are more numerous than reroutes. Both are in the trace. The locked lever is the reroute, and that count is above 0.

The early-naked flag is up. The rate difference is +0.02347222222222222 (2,207 rows only on sc50, 1,700 only on sc1, McNemar p 5.212732334951011e-16) and the upper bound is +0.028227104453952406, above the locked margin of 0.01. Row counts are 3,631 versus 3,124. The flag does not change the place label. The place label is already H, so the flag does not select BLOCKED.

Stars, kills, and deaths are descriptive. Versus sc1, the seed-clustered star delta is −0.29625 (SE 0.02598664068794726, lower bound −0.3389980239316733, upper bound −0.25350197606832675). Means are 5.38712962962963 versus 5.68337962962963. Kills are +0.026203703703703705 (SE 0.012105338254474497, lower bound +0.006290422275093157, upper bound +0.046116985132314256). Deaths are −0.08236111111111111 (SE 0.007764556560132851, lower bound −0.09513380665252964, upper bound −0.06958841556969257). The death interval does not include 0. The lock does not use those counts as a pass bar.

sc35, sc43, sc45, sc46, sc47, sc48, and sc49 were not run on this stream. The line-exit family is not closed. Leave, hold, and no-fire are not closed. `dodge`, `oneCast`, the kit cap, `turnAware`, and `earlyNoTrade` are not closed. Stream `85_000_000` is consumed. The harness summary still says `reserved_confirmatory` because that was the registry status when the run started. This commit marks the stream consumed. The full paired file is sha256 `f5c2a5167fab344299de06304db5fbfee7a238cdd34e833345e45d6d52a0f01e` (204,612,939 bytes). The committed rows are the JSONL shards.

`tank/runscript.js` stays sc1 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`. `poker/runscript.js` stays `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`. Nothing was posted. No follow-on design is opened here.

## STOPPED_NOT_REOPENED

These exact moves stay closed:

- `turnAware` 0, sc44 on stream `79_000_000`, place label H.
- `bankedCdLeave`, sc47 on stream `82_000_000`, place label H, lower bound +0.3768515259403759, prereg lock `217430c611d7266580144f08e7bc7d8961e9a4d9`, alignment `6dbd16a5b91c27771e392aa091dd289ee99a1731`, prereg sha256 `0058bc20f5458a41e54a8139e9c0fe764d0dda30be433d630c81dc79d189949b`, verdict `docs/tank/traces/sc47_2026-11-10/verdict.json`, PR #192. No milder leave.
- `earlyCdHold`, sc48 on stream `83_000_000`, place label H, lower bound +0.09861557049566462, prereg lock `df4813293cf36aeae7a55057e7afaa164c730028`, alignment `33a9ed7b56492cb36a6b36a0bc58f0dde092121f`, prereg sha256 `65a85de4281585ce4e7632c581eab352ad8557465a670099893eb25b45723e2e`, verdict `docs/tank/traces/sc48_2026-11-10/verdict.json`, PR #195. No milder hold.
- `nakedCdNoFire`, sc49 on stream `84_000_000`, place label H, lower bound +0.03512345535327425, prereg lock `51a1ccc1754881ffb1ea724101fe21749c21a3ff`, alignment `3d98b6be1b2c629e40a5f7f33b1f2930d17ddb46`, prereg sha256 `87a31326de3efc64d47aa37d75f9817aefef1a4ca1c06afdacb5b802179598ba`, verdict `docs/tank/traces/sc49_2026-11-10/verdict.json`, PR #196. No milder no-fire.
- `earlyCdLineAvoid`, this measurement, place label H, lower bound +0.003859831297459298. The band, the tick window, and the lined range are not widened. A dead-end-only substitution would have been STOPPED-as-hold-like. This run is not that case, and it is not rerun.

Parks still unused: `repairSteps` 8→4, and `retreatR` alone.

Still open, and not closed by this file: the sc40–sc42 line-exit family, `dodge` 0 as the live TEST bytes, `oneCast` 0 (sc46 label I), and the `repairSteps` 8 kit cap (sc43). Leave, hold, and no-fire stay open as stopped moves, not as a license to invent a milder version. `closes_family` is false.
