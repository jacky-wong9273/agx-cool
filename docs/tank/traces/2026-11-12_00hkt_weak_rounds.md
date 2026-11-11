# 2026-11-12 00:00 HKT — new MAIN sc45 version 9 window

The bootstrap closes at `dfa3f946` (`2026-11-11T16:05:06.624113Z`, 00:05 HKT on 12 November). The board used for the rate was frozen at `2026-11-11T16:39:05.818274Z`. Ten later succeeded jobs, through `8da27a20` at `2026-11-11T16:55:07.604094Z`, were hashed and left outside the bootstrap. Training bodies stayed out of git. Replay bodies were not downloaded. Each match row records `replay_url` and the job's `replay_state`.

Places below are the job seat whose display name is `jacky-wong9273`, which matches the export seat on every row in this window. The mean place is 245/97.

## New window

97 jobs, `dae460f8-208d-4a23-a284-af9c445c9adb` (`2026-11-11T08:05:06.689481Z`) through `dfa3f946-e53a-460e-881b-c2701610c6a2` (`2026-11-11T16:05:06.624113Z`). Ordinals 77–173. Ordinals 77–89 are the 13 jobs the 16hkt cycle hashed after its freeze. Their file sha256 values match that cycle. Source `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, speech `sc45`, version id `03231d23-ffa2-44e5-bf8b-d2dca5f4105e`. Decision faults 0. Our outcome faults 0.

Places 25 / 20 / 28 / 24. Mean place 2.5257731958762886. The already-scored first 76 jobs were 26 / 19 / 18 / 13, mean place 2.236842105263158. This window's mean place is worse. That is a real result of this window. It is not Rule B: the isolated point rating is 2370 against refit v7 at 2130, and the lower bound of (v7 − fresh) is below 0.

| Place | n | Stars | Stars / match | Mean first-death tick | Early-naked first deaths | Mean opponent rating |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 25 | 184 | 7.36 | 333.92 on 25 | 6 | 2382.21 |
| 2 | 20 | 151 | 7.55 | 391.53 on 19 | 2 | 2438.69 |
| 3 | 28 | 116 | 4.143 | 244.71 on 28 | 6 | 2393.17 |
| 4 | 24 | 68 | 2.833 | 216.00 on 24 | 8 | 2446.98 |

`d2186230` (place 2, 8 stars, 0 deaths) never died. Place 4 faces a field about 65 rating points stronger than place 1. That gap does not account for a 4.5 star gap. Endings are `last_standing` 52 and `time_limit` 45. The longest succeeded gap is 307.716 seconds, `d2dc9995` to `dcd11dd5`. No gap is over 360 seconds.

Pickups, counted from events and agreeing with the final star totals:

| Place | Star | Repair | Ammo | Rejected fire | n |
| --- | --- | --- | --- | --- | --- |
| 1 | 184 | 53 | 25 | 343 | 25 |
| 2 | 151 | 44 | 19 | 262 | 20 |
| 3 | 116 | 54 | 27 | 361 | 28 |
| 4 | 68 | 26 | 16 | 259 | 24 |

Place 4 takes 26 repair kits on 24 matches (1.083 per match). Place 1 takes 53 on 25 (2.12). Place 4 does not take more kits. Rejected fire commands scale with how long the seat lasts. `repairSteps` 8→4 stays closed on this window.

## Strict early-naked first deaths

Definition, unchanged: tick < 400, hp 1, shield down, stars 0, Chebyshev distance to floored center (10, 10) at most 4.

22 of 97. The already-scored first 76 were 14/76. `skillCd` on these 22 sums to 866, mean 39.36363636363637. Twenty-one are from 1 through 104. One is 0: `6b1cc518`, place 3, tick 238, cell [9, 10], command `aim fire`, not incoming, not lined at 1, nearest rival 2, ammo 2, `fireCd` 2. Commands on the 22: `aim fire` 7, `fire` 5, `turn go` 4, `go` 2, `turn turn go` 2, `wait wait` 1, `aim` 1. Incoming true on 8 and false on 14. A rival lined at Chebyshev 1 on 13, and not on 9. Nearest rival 1 on thirteen deaths, 2 on five, 3 on two, and absent on two (`7c0d78b2`, `12d0ecf8`). Place 4 holds 8 of the 22.

| Job | Place | Tick | skillCd | Commands | Incoming | Lined ≤ 1 | Nearest |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `e9581452` | 3 | 210 | 29 | turn turn go | true | 0 | 3 |
| `7c0d78b2` | 4 | 158 | 22 | go | false | 0 | absent |
| `ba8698c4` | 4 | 168 | 22 | turn go | false | 1 | 1 |
| `dc0f525a` | 3 | 144 | 38 | aim fire | false | 1 | 1 |
| `2812c1e0` | 1 | 160 | 29 | aim fire | false | 1 | 1 |
| `dca75cf1` | 4 | 163 | 18 | turn turn go | false | 1 | 1 |
| `c6e67657` | 1 | 253 | 52 | aim fire | true | 1 | 1 |
| `12d0ecf8` | 1 | 165 | 19 | turn go | false | 0 | absent |
| `be425530` | 4 | 181 | 5 | turn go | false | 0 | 2 |
| `3f5e1d4e` | 4 | 114 | 74 | fire | true | 1 | 1 |
| `f00b28db` | 3 | 213 | 1 | go | false | 1 | 1 |
| `27917f83` | 4 | 112 | 78 | fire | false | 1 | 1 |
| `498d5e7b` | 1 | 205 | 6 | fire | true | 1 | 1 |
| `6b1cc518` | 3 | 238 | 0 | aim fire | false | 0 | 2 |
| `15088827` | 2 | 82 | 104 | fire | true | 1 | 1 |
| `1402f1fc` | 4 | 170 | 77 | fire | false | 1 | 1 |
| `7a40c8aa` | 3 | 89 | 66 | aim fire | false | 1 | 1 |
| `4a0bc500` | 1 | 212 | 34 | wait wait | true | 0 | 3 |
| `d2dc9995` | 4 | 137 | 45 | aim | true | 0 | 2 |
| `bb52a288` | 3 | 183 | 56 | aim fire | true | 0 | 2 |
| `75e38cd4` | 2 | 118 | 72 | aim fire | false | 1 | 1 |
| `dfa3f946` | 1 | 172 | 19 | turn go | false | 0 | 2 |

`498d5e7b` is also on the TEST page. MAIN place 1 dies in the strict cell at `skillCd` 6. The TEST seat is place 3 and is outside the strict cell. Same bytes, different seat.

The same geometry, counted on every decision in this window and not only the first death: 353 visits. 344 have `skillCd` > 0, and 21 of those die on the next decision. 323 live. 9 visits have `skillCd` 0. One of those 9 dies on the next decision, which is the `6b1cc518` row above. The other 8 live. A skill command is issued on 7 of the 9. The death command is `aim fire`, not `skill`. Ready cast is still not where these deaths happen, with that one exception.

On the 344 visits with `skillCd` > 0, every command that appears on a death also appears on more survivals:

| Command | Live | Die next |
| --- | --- | --- |
| aim | 87 | 1 |
| go | 63 | 2 |
| wait wait | 48 | 1 |
| turn go | 45 | 4 |
| aim fire | 40 | 6 |
| fire | 34 | 5 |
| turn turn go | 6 | 2 |

Lined at 1: 13 deaths and 49 survivals. Not lined at 1: 8 deaths and 274 survivals. Incoming: 8 deaths and 9 survivals. No incoming shell: 13 deaths and 314 survivals. Both sides of incoming are populated, and more of the deaths have no incoming shell. The already-scored 76-job window tilted the other way (11 of 15 `skillCd` > 0 deaths had an incoming shell). Nearest rival at most 1: 13 deaths and 49 survivals. Farther than 1: 8 deaths and 274 survivals. Shells present: 11 deaths and 96 survivals. No shells: 10 and 227. Bombs: none of these visits. Ammo 0: 0 deaths and 2 survivals. `fireCd` 0: 12 deaths and 196 survivals. Chebyshev at most 2: 18 deaths and 227 survivals. Tick under 200: 16 deaths and 246 survivals. No visit with `skillCd` > 0 issues a skill command.

No command, lined-at-1, nearest-rival, incoming, shell, ammo, `fireCd`, distance, or tick predicate puts the deaths on one side and the survivals on the other. The single `skillCd` 0 death does not isolate either: 8 other `skillCd` 0 visits in the same geometry survive. The 76-job visit split stays the published mixed result and is not reopened here.

Starred-center cooldown first deaths, the same cell with stars already above 0 and `skillCd` > 0, are 42 of 97. The first 76 had 30. That is the same family. It is not a new contrast.

## Cumulative series used for Rule S

The Rule S series is the 76 already-scored jobs plus these 97, n = 173, `ce497e76` through `dfa3f946`. Places 51 / 39 / 46 / 37. Mean place 2.398843930635838 (415/173). Strict early-naked first deaths are 36, the published 14 plus these 22. The visit-level counts above are this window only. The 76 were not re-downloaded and their published mixed split was not treated as new evidence. Nothing in the combined first-death counts isolates a contrast the 76 had left mixed.

## Residual sc1

The Rule S reference is the same last 200 hash-verified sc1 version 8 jobs, `36cb4e24` at `2026-11-10T09:05:08.049513Z` through `c3a35b49` at `2026-11-11T01:40:06.761458Z`. Membership was not replaced. Mean place stays 2.515. On this board the refit rating is 2290. The 16hkt board rated the same 200 at 2270. Those jobs are not sc45 evidence. `c3a35b49` stayed version 8.

## After the freeze

Ten succeeded MAIN jobs through `8da27a20` at `2026-11-11T16:55:07.604094Z` hash to `15409f8c…`, speech `sc45`, faults 0, our outcome faults 0. They are outside the bootstrap. One is a strict early-naked death, `6b154023`, place 4, tick 136, `skillCd` 61, command `turn go`, incoming true. `f4f9fabc` dies at tick 229 with `skillCd` 0, command `go`, 1 star, shield down, Chebyshev 3. Stars are already 1, so it is outside the strict cell. It is one match, after the freeze.

## Shared matches

Five job ids inside the continuation are on both the MAIN and TEST pages, and one more, `8cd0a092`, is on both after the freeze. Both accounts are the same bytes. `498d5e7b`: MAIN place 1 is the `skillCd` 6 death in the table; TEST place 3 is outside the strict cell. `fc77aa0f`: MAIN place 3 outside the cell, TEST place 4 inside it. `dcd11dd5`: MAIN place 4 outside the cell, TEST place 1 inside it. `f80402e7` MAIN place 1 / TEST place 4, neither in the cell. `bb7ec90c` MAIN place 1 / TEST place 2, neither in the cell. `8cd0a092` MAIN place 1 / TEST place 4, 5 stars on each seat, neither in the cell. None of these is a code contrast.

## Next path

sc51 stays parked. This window does not isolate one clean contrast. Rule S is now scored, on the cumulative 173, and it does not fire. That closes the deferred non-inferiority question. It does not name a next lever.

The next bounded path is an Expert investigation of any remaining non-closed pattern, after this scored Rule S, and not a bare hold. The new fact for that investigation is the one strict early-naked death at `skillCd` 0 (`6b1cc518`, command `aim fire`) sitting next to 8 survivals in the same ready-cast geometry, while the `skillCd` > 0 visits stay mixed (21 die next, 323 live). The 76-job window had no `skillCd` 0 death in the cell and an incoming tilt that this window does not repeat. `bankedCdLeave`, `earlyCdHold`, `nakedCdNoFire`, and `earlyCdLineAvoid` stay closed. `oneCast` and `turnAware` stay as already measured. `dodge` 0 is already live on MAIN and on TEST. Aimed-line sc39–sc42, `repairSteps` 8→4, and `retreatR` alone stay unisolable. This PR does not open a DESIGN, a dig, or a confirmatory stream. `SEED_REGISTRY.json` was not edited. Weight-space editing is out of scope.
