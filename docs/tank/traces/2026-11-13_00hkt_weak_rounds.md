# 2026-11-13 00:00 HKT — fifth MAIN sc45 version 9 window, and the first live TEST sc51 version 7 window

The MAIN bootstrap closes at `43199d80` (`2026-11-12T16:05:07.118531Z`, 00:05 HKT on 2026-11-13). The board used for the rate was frozen at `2026-11-12T16:38:37.796380Z`, after the export pull and before the bootstrap. Twelve later succeeded MAIN jobs, ordinals 462–473, through `f0bc7eca` at `2026-11-12T17:05:06.382860Z`, were hashed and left outside the bootstrap. Training bodies stayed out of git. Replay bodies were not downloaded. Each match row records `replay_url` and the job's `replay_state`.

Places below are the job seat whose display name is `jacky-wong9273` on MAIN and `testing-jw2` on TEST. The export seat matches the job seat on every row in both windows. The MAIN mean place is 243/97.

## New MAIN window

97 jobs, `86fcf527-7754-4a51-b936-a760cb0d3b75` (`2026-11-12T08:05:06.128974Z`) through `43199d80-33db-42bd-90e9-b7cdb70a8824` (`2026-11-12T16:05:07.118531Z`). Ordinals 365–461. Ordinals 365–380 are the 16 jobs the 16hkt cycle hashed after its freeze. Their file sha256 values match `2026-11-12_16hkt_keep.json`. Source `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, speech `sc45`, version id `03231d23-ffa2-44e5-bf8b-d2dca5f4105e`. Decision faults 0. Our outcome faults 0. `repairSteps` on this live file is 16.

Places 22 / 27 / 25 / 23. Mean place 2.5051546391752577. The already-scored 16hkt window was 20 / 22 / 33 / 22, mean place 2.5876288659793816. The already-scored 08hkt window was 19 / 20 / 28 / 27. The already-scored 00hkt window was 25 / 20 / 28 / 24. The already-scored first 76 were 26 / 19 / 18 / 13. The isolated point rating is 2330 against refit v7 at 2130, and the lower bound of (v7 − fresh) is −680 on seed 7 and −670 on seed 11. Rule B does not fire. This KEEP is not a live benefit.

| Place | n | Stars | Stars / match | Mean first-death tick | Early-naked first deaths | Mean opponent rating | Repair |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 22 | 180 | 8.182 | 444.33 on 21 | 3 | 2323.80 | 56 |
| 2 | 27 | 179 | 6.630 | 337.08 on 26 | 3 | 2328.65 | 58 |
| 3 | 25 | 111 | 4.440 | 317.68 on 25 | 9 | 2333.81 | 45 |
| 4 | 23 | 60 | 2.609 | 205.65 on 23 | 12 | 2352.35 | 23 |

Two matches have no death. `d8579dc1-8cb6-4d37-ac90-9b5a20020f58` is place 2 and finishes at 5 stars, hp 3, 2 kills, and 0 deaths. `43a391e7-3874-4170-bdc3-66cf26cadbb2` is place 1 and finishes at 7 stars, hp 1, 3 lives, and 0 deaths. Every other match in this window has a first death. Place 4's mean opponent rating is 2352.35 and place 1's is 2323.80, about 28.5 rating points. The star gap is 5.57 per match (8.182 versus 2.609). That opponent gap does not account for the star gap. Endings are `time_limit` 56 and `last_standing` 41. The longest succeeded gap is 310.149 seconds, `d94d487f` to `b56603d3`. No gap is over 360 seconds.

Pickups, counted from events and agreeing with the final star totals:

| Place | Star | Repair | Ammo | Rejected fire | n |
| --- | --- | --- | --- | --- | --- |
| 1 | 180 | 56 | 20 | 339 | 22 |
| 2 | 179 | 58 | 23 | 336 | 27 |
| 3 | 111 | 45 | 24 | 321 | 25 |
| 4 | 60 | 23 | 20 | 233 | 23 |

Place 4 takes 23 repair kits on 23 matches (1.000 per match). Place 1 takes 56 on 22 (2.545). Place 4 still under-collects kits, so `repairSteps` 8→4 stays closed. Ammo is 20 on both place 1 and place 4.

## Strict early-naked first deaths

Definition, unchanged: tick < 400, hp 1, shield down, stars 0, Chebyshev distance to floored center (10, 10) at most 4.

27 of 97. The already-scored 16hkt window was 24/97. The already-scored 08hkt window was 24/94. The already-scored 00hkt window was 22/97, and one of those, `6b1cc518`, had `skillCd` 0. The already-scored first 76 were 14/76. `skillCd` on these 27 sums to 1621, mean 60.0. The range is 2 through 109. None is 0. `6b1cc518` does not repeat. Commands on the 27: `fire` 7, `go` 7, `turn go` 6, `turn turn go` 5, `aim fire` 1, `aim` 1. Incoming true on 13 and false on 14. A rival lined at Chebyshev 1 on 12, and not on 15. Nearest rival 1 on twelve deaths, 2 on nine, 4 on three, absent on two (`80bfb4f8`, `d94d487f`), and 3 on one (`2a3131b1`). Place 4 holds 12 of the 27. Place 3 holds 9. Place 1 holds 3. Place 2 holds 3.

| Job | Place | Tick | skillCd | Commands | Incoming | Lined ≤ 1 | Nearest |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `d3a9388f` | 3 | 208 | 30 | fire | false | 1 | 1 |
| `8cc97255` | 3 | 151 | 45 | go | true | 0 | 2 |
| `827a022f` | 4 | 210 | 87 | aim fire | false | 0 | 2 |
| `a6ed9a06` | 3 | 205 | 42 | turn go | false | 0 | 2 |
| `f1226612` | 4 | 220 | 89 | fire | false | 0 | 2 |
| `347ae53b` | 4 | 221 | 70 | go | true | 0 | 2 |
| `b7cbb5a8` | 1 | 177 | 54 | turn turn go | false | 0 | 2 |
| `80bfb4f8` | 3 | 204 | 33 | turn go | false | 0 | absent |
| `f2a36610` | 4 | 112 | 78 | turn turn go | true | 1 | 1 |
| `b9b42e76` | 4 | 142 | 42 | fire | true | 1 | 1 |
| `dfdf5226` | 3 | 153 | 37 | turn turn go | false | 0 | 4 |
| `f7b63d87` | 4 | 161 | 24 | go | true | 0 | 2 |
| `d9476ba2` | 4 | 133 | 79 | fire | true | 1 | 1 |
| `d44935b3` | 4 | 96 | 93 | turn go | true | 0 | 4 |
| `63e55412` | 3 | 166 | 80 | turn turn go | true | 1 | 1 |
| `2a3131b1` | 4 | 231 | 2 | go | true | 0 | 3 |
| `c8acbd56` | 2 | 152 | 47 | turn go | false | 1 | 1 |
| `ef7141e5` | 3 | 205 | 101 | fire | false | 1 | 1 |
| `a0316151` | 4 | 126 | 109 | fire | true | 1 | 1 |
| `bc8bb7c9` | 1 | 288 | 63 | fire | false | 2 | 1 |
| `010f8b81` | 1 | 314 | 39 | turn go | false | 0 | 2 |
| `29573dba` | 4 | 222 | 103 | aim | false | 0 | 2 |
| `d94d487f` | 2 | 156 | 34 | turn go | false | 0 | absent |
| `24b11a07` | 3 | 116 | 75 | go | true | 0 | 4 |
| `a870adea` | 4 | 119 | 65 | go | true | 1 | 1 |
| `e4d86afb` | 2 | 369 | 78 | go | true | 1 | 1 |
| `94d53b84` | 3 | 176 | 22 | turn turn go | false | 1 | 1 |

## Visits in the same cell, and what does not separate them

The same geometry, whether or not it is the first death: 334 visits with `skillCd` > 0 (30 die on the next decision, 304 live) and 9 with `skillCd` == 0 (0 die next). A skill command is on 7 of those 9 ready-cast visits. All nine live.

| Job | Tick | Commands | Place |
| --- | --- | --- | --- |
| `827a022f` | 177 | skill wait wait | 4 |
| `6b20f913` | 206 | skill turn go | 1 |
| `65771daf` | 189 | skill aim fire | 1 |
| `696b671f` | 229 | aim fire | 4 |
| `696b671f` | 231 | skill go | 4 |
| `ef7141e5` | 184 | fire | 3 |
| `ef7141e5` | 186 | skill turn turn go | 3 |
| `bc8bb7c9` | 231 | skill aim fire | 1 |
| `9d72ae31` | 207 | skill go | 3 |

Commands on the `skillCd` > 0 visits, die / live: `go` 7/69, `wait wait` 0/71, `aim` 1/53, `fire` 7/37, `aim fire` 1/33, `turn go` 7/25, `turn turn go` 7/16. Every command that has a death also has survivals. `wait wait` has no death in this window. Lined at Chebyshev 1 is 15 deaths and 46 survivals, against 15 deaths and 258 survivals when not lined. Incoming is 15 deaths and 12 survivals, against 15 deaths and 292 survivals with no incoming shell. Shells present is 22/85 against 8/219 with none. Nearest rival 1 is 15/46, farther is 13/206, and absent is 2/52. Both sides of each split are populated. Incoming is enriched, and 12 incoming visits still live. The same mixed picture as the prior windows. Line-avoid, no-fire, hold, and leave stay closed.

Starred-center visits, the same cell with stars above 0 and `skillCd` above 0, are descriptive and are not the decision: 469 visits, 45 die next, and 3 later early-geometry deaths.

## First live TEST sc51 window, repairSteps 8 against repairSteps 16

TEST is 88 jobs, `79b35f78` through `2694fc67`, the same clock as the contemporaneous MAIN block. Speech `sc51`, source `60632ebb03a05551d06412022a629cc1e3f6b667d641f2257db9f34e68d5dc3f`, `repairSteps` 8. Places 19 / 23 / 27 / 19. Mean place 222/88. Strict early-naked first deaths are 21/88. `skillCd` runs from 19 through 82, sums to 1236, and is never 0. Commands on those 21: `turn go` 6, `aim fire` 6, `go` 3, `turn turn go` 3, `fire` 2, `aim` 1. Incoming is true on 13. Place 4 holds 9 and place 3 holds 8.

The same geometry on TEST: 353 visits with `skillCd` > 0 (25 die next, 328 live) and 12 with `skillCd` == 0 (0 die next; a skill command on 8). All twelve ready-cast visits live. Commands on the cooldown visits, die / live: `wait wait` 1/96, `aim` 1/66, `go` 3/54, `turn go` 8/38, `fire` 3/36, `aim fire` 6/29, `turn turn go` 3/9. Lined-at-1 is 6/30 against 19/298 when not lined. Incoming is 17 deaths and 12 survivals, against 8 deaths and 316 survivals with no incoming shell. The incoming tilt is stronger than on MAIN, and 12 incoming visits still live. Starred-center visits are 749, with 45 dying next and 4 later early-geometry deaths. Descriptive only.

| Place | n | Stars | Stars / match | Repair | Ammo | Early-naked | Mean first-death tick | Mean opponent rating |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 19 | 167 | 8.789 | 28 | 21 | 1 | 410.89 on 19 | 2278.06 |
| 2 | 23 | 145 | 6.304 | 28 | 20 | 3 | 393.96 on 23 | 2298.14 |
| 3 | 27 | 117 | 4.333 | 29 | 19 | 8 | 241.44 on 27 | 2305.31 |
| 4 | 19 | 48 | 2.526 | 13 | 7 | 9 | 222.58 on 19 | 2352.16 |

The fair comparison is the contemporaneous MAIN block of 88 jobs after the tip, not the full Rule B 97. That block's early-naked count is 24/88 against TEST 21/88. Repair pickups are 169 against TEST 98. Stars are 473 against TEST 477. The early-death rate and the star totals do not move. The kit totals do.

Seven job ids appear on both accounts. They are counted once in each block. Mean place is 2.0 on both seats (MAIN places 1, 1, 4, 1, 2, 3, 2; TEST places 2, 2, 3, 4, 1, 1, 1). Repair pickups are 20 on MAIN and 7 on TEST. Stars are 45 on MAIN and 53 on TEST. Early-naked first deaths are 1/7 on MAIN and 2/7 on TEST. `43a391e7` is the shared match where MAIN finishes place 1 with no death and TEST finishes place 4 with an early-naked death. Same matches, fewer repair kits on the sc51 seat, and not fewer stars.

| Job | MAIN place | TEST place | MAIN repair | TEST repair | MAIN stars | TEST stars |
| --- | --- | --- | --- | --- | --- | --- |
| `c9e8f4fe` | 1 | 2 | 1 | 1 | 6 | 7 |
| `2921be20` | 1 | 2 | 2 | 1 | 9 | 7 |
| `57c32176` | 4 | 3 | 1 | 0 | 3 | 5 |
| `43a391e7` | 1 | 4 | 3 | 0 | 7 | 3 |
| `c8acbd56` | 2 | 1 | 5 | 1 | 5 | 13 |
| `b195ce9c` | 3 | 1 | 6 | 4 | 7 | 7 |
| `035e55dc` | 2 | 1 | 2 | 0 | 8 | 11 |

A kit being visible is not a take. MAIN decisions at hp ≤ 2, shield down, and a kit visible: 4,462 (distance ≤ 8 on 3,596, distance 9–16 on 860). TEST: 5,993 (4,503 and 1,483). TEST sees kits more often and collects fewer. Moves include paths that are not toward the kit, so the pickup counts are the evidence.

## Why, and what that leaves open

Observed: the early 1 hp center death stays mixed. This window does not change that. MAIN is 27/97, the contemporaneous MAIN block is 24/88, and TEST is 21/88. `skillCd` is never 0 on those deaths, and every ready-cast visit in both windows lives. No command, line, incoming, or nearest-rival split has deaths on one side and survivals on the other.

The measured kit contrast is `repairSteps` 16 on live MAIN against `repairSteps` 8 on live TEST. Evidence: equal-n repair pickups 169 against 98, paired pickups 20 against 7, stars level at 473 against 477 and paired 45 against 53, and G2 point ratings tied at 2270. Hypothesis: `repairSteps` 8 is refusing some kit routes that `repairSteps` 16 still takes. Alternative: seat spawn and opponent mix. The seven shared matches cut that alternative down, and n = 7 is small and the two seats are not the same path. Expected benefit was the offline S+ place gain on consumed stream `86_000_000`. Live, the one-sided 90% lower bound of (TEST − MAIN) is −400 on seed 7 and −320 on seed 11, so that gain is not separated from zero. Uncertainty: one eight-hour window, a rating grid step of 10, and a paired sample of 7. Another window can move the bound.

`repairSteps` 8→4 stays unmeasured. Closed levers stay closed: `bankedCdLeave`, `earlyCdHold`, `nakedCdNoFire`, `earlyCdLineAvoid`, `oneCast`, and `turnAware`. No DESIGN was opened. No confirmatory stream was reserved. sc52 was not invented.

The next path is an Expert/AD question, not a tip. The TEST gate is PASS and MAIN-eligible on non-inferiority, `live_improvement` is false, and the kit reduction is visible without a separated place gain. This PR stops for PA independent exact-tip review. The question is whether to review this window now or wait for another scored TEST window.
