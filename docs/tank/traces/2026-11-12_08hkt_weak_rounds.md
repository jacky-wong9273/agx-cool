# 2026-11-12 08:00 HKT — new MAIN sc45 version 9 window

The bootstrap closes at `5591bf38` (`2026-11-11T23:55:05.421662Z`, 07:55 HKT on 12 November). The board used for the rate was frozen at `2026-11-12T00:26:23.989254Z`. Nine later succeeded jobs, through `5a780a8e` at `2026-11-12T00:40:09.483922Z`, were hashed and left outside the bootstrap. Training bodies stayed out of git. Replay bodies were not downloaded. Each match row records `replay_url` and the job's `replay_state`.

Places below are the job seat whose display name is `jacky-wong9273`, which matches the export seat on every row in this window. The mean place is 251/94.

## New window

94 jobs, `5a9220f8-0f6f-498f-aec9-b8694772448f` (`2026-11-11T16:10:12.665931Z`) through `5591bf38-64d6-4f95-bfca-0c64758dea93` (`2026-11-11T23:55:05.421662Z`). Ordinals 174–267. Ordinals 174–183 are the 10 jobs the 00hkt cycle hashed after its freeze. Their file sha256 values match. Source `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, speech `sc45`, version id `03231d23-ffa2-44e5-bf8b-d2dca5f4105e`. Decision faults 0. Our outcome faults 0.

Places 19 / 20 / 28 / 27. Mean place 2.6702127659574466. The already-scored 00hkt window was 25 / 20 / 28 / 24, mean place 2.5257731958762886. The already-scored first 76 were 26 / 19 / 18 / 13, mean place 2.236842105263158. This window's mean place is worse than both. That is a real result of this window. It is not Rule B by itself: the isolated point rating is 2120 against refit v7 at 2150, so the point is below refit v7, and the lower bound of (v7 − fresh) is −400 on seed 7 and −500 on seed 11. The bound is below 0, so Rule B does not fire.

| Place | n | Stars | Stars / match | Mean first-death tick | Early-naked first deaths | Mean opponent rating |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 19 | 175 | 9.211 | 372.79 on 19 | 0 | 2357.72 |
| 2 | 20 | 117 | 5.85 | 307.40 on 20 | 5 | 2397.48 |
| 3 | 28 | 124 | 4.429 | 327.25 on 28 | 4 | 2410.84 |
| 4 | 27 | 80 | 2.963 | 215.11 on 27 | 15 | 2441.44 |

Every match in this window has a first death. Place 4 faces a field about 84 rating points stronger than place 1 (2441.44 versus 2357.72). That gap does not account for a 6.2 star gap. Endings are `time_limit` 60 and `last_standing` 34. The longest succeeded gap is 309.357 seconds, `9b2553c5` to `2346989a`. No gap is over 360 seconds.

Pickups, counted from events and agreeing with the final star totals:

| Place | Star | Repair | Ammo | Rejected fire | n |
| --- | --- | --- | --- | --- | --- |
| 1 | 175 | 38 | 25 | 286 | 19 |
| 2 | 117 | 54 | 21 | 281 | 20 |
| 3 | 124 | 41 | 30 | 329 | 28 |
| 4 | 80 | 41 | 14 | 322 | 27 |

Place 4 takes 41 repair kits on 27 matches (1.519 per match). Place 1 takes 38 on 19 (2.0). Place 4 does not take more kits. `repairSteps` 8→4 stays closed on this window.

## Strict early-naked first deaths

Definition, unchanged: tick < 400, hp 1, shield down, stars 0, Chebyshev distance to floored center (10, 10) at most 4.

24 of 94. The already-scored 00hkt window was 22/97. The already-scored first 76 were 14/76. `skillCd` on these 24 sums to 1124, mean 46.833333333333336. The range is 7 through 106. None is 0. Commands on the 24: `aim fire` 9, `fire` 6, `turn go` 5, `go` 3, `wait wait` 1. Incoming true on 13 and false on 11. A rival lined at Chebyshev 1 on 6, and not on 18. Nearest rival 1 on twelve deaths, 2 on six, 3 on three, 4 on two (`6b154023`, `806e7659`), and absent on one (`1371b1db`). Place 4 holds 15 of the 24. Place 1 holds none.

| Job | Place | Tick | skillCd | Commands | Incoming | Lined ≤ 1 | Nearest |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `6b154023` | 4 | 136 | 61 | turn go | true | 0 | 4 |
| `1371b1db` | 3 | 170 | 57 | turn go | true | 0 | absent |
| `6bc5b791` | 4 | 141 | 90 | aim fire | true | 0 | 2 |
| `d6d65303` | 4 | 280 | 49 | aim fire | true | 1 | 1 |
| `ed6635e5` | 4 | 174 | 7 | fire | false | 1 | 1 |
| `fa00adae` | 4 | 387 | 34 | aim fire | true | 0 | 2 |
| `245bd5dd` | 4 | 168 | 14 | fire | false | 0 | 1 |
| `88a553af` | 4 | 199 | 41 | turn go | true | 0 | 2 |
| `adc343f3` | 2 | 147 | 47 | aim fire | true | 0 | 3 |
| `c9b075bb` | 2 | 366 | 84 | aim fire | true | 0 | 2 |
| `2589ac48` | 2 | 165 | 70 | turn go | false | 0 | 1 |
| `806e7659` | 4 | 203 | 12 | go | true | 0 | 4 |
| `5a09d7cb` | 4 | 114 | 75 | aim fire | true | 1 | 1 |
| `f67a5480` | 3 | 230 | 79 | turn go | false | 0 | 3 |
| `6126accf` | 4 | 158 | 27 | wait wait | true | 0 | 3 |
| `75fe66cb` | 2 | 166 | 22 | fire | false | 1 | 1 |
| `ee963170` | 4 | 209 | 29 | aim fire | false | 0 | 1 |
| `77bb38a2` | 3 | 111 | 80 | fire | false | 0 | 2 |
| `67667afc` | 4 | 312 | 15 | fire | true | 0 | 2 |
| `334787f1` | 4 | 170 | 23 | fire | true | 1 | 1 |
| `bbcd657c` | 4 | 158 | 41 | aim fire | false | 0 | 1 |
| `0eb04850` | 4 | 141 | 21 | go | false | 0 | 1 |
| `8ff2c1c4` | 3 | 208 | 40 | aim fire | false | 1 | 1 |
| `5591bf38` | 2 | 253 | 106 | go | false | 0 | 1 |

`6b154023` is the ordinal-176 row the 00hkt note already hashed: place 4, tick 136, `skillCd` 61, command `turn go`, incoming true, not lined at 1, nearest rival 4, Chebyshev 3. It is inside this window. It is a cooldown death. It does not add a ready-cast death.

`f4f9fabc` (ordinal 180, place 2) dies at tick 229 with `skillCd` 0, command `go`, 1 star, shield down, Chebyshev 3, not incoming, not lined at 1, nearest rival absent. Stars are already 1, so it is outside the strict cell. It does not change the ready-cast picture.

`0eb04850` dies in the strict cell again later in the same match, at tick 241, `skillCd` 80, command `aim fire`. That later row is one visit, not a second first death. It does not separate the cell.

The same geometry, counted on every decision in this window and not only the first death: 298 visits. 288 have `skillCd` > 0, and 25 of those die on the next decision. 263 live. 10 visits have `skillCd` 0. None of those 10 dies on the next decision. A skill command is issued on 4 of the 10. The 00hkt exception, `6b1cc518`, does not repeat in this window.

The 10 ready-cast visits are three matches. `8cd0a092` (place 1) has seven, ticks 204 through 339, commands `go` then two `skill` commands, none incoming, all live. `6bc5b791` (place 4) has two, one `fire` while lined at 1 and one `skill go` while incoming, both live; the match's first death is later, at `skillCd` 90. `7839a0c7` (place 4) has one, command `skill go`, lined at 1, and it lives. Ready cast is still not where these deaths happen.

On the 288 visits with `skillCd` > 0, every command that appears on a death also appears on more survivals:

| Command | Live | Die next |
| --- | --- | --- |
| aim | 58 | 0 |
| aim fire | 34 | 10 |
| fire | 24 | 6 |
| go | 46 | 3 |
| turn go | 34 | 5 |
| turn turn go | 13 | 0 |
| wait wait | 54 | 1 |

Lined at 1: 6 deaths and 21 survivals. Not lined at 1: 19 deaths and 242 survivals. Incoming: 13 deaths and 6 survivals. No incoming shell: 12 deaths and 257 survivals. Both sides of incoming are populated. Thirteen of the 24 first deaths have an incoming shell, and eleven do not. The already-scored 97-job window went the other way (8 of 21 `skillCd` > 0 deaths had an incoming shell). The already-scored 76-job window had 11 of 15. The tilt moves between windows, and the incoming side of this window still has 6 survivals. Nearest rival at most 1: 12 deaths and 33 survivals. Farther than 1, or absent: 13 deaths and 230 survivals. Shells present: 18 deaths and 74 survivals. No shells: 7 and 189. Bombs: none of these visits. Ammo 0: 2 deaths and 4 survivals. `fireCd` 0: 8 deaths and 174 survivals. Chebyshev at most 2: 17 deaths and 191 survivals. Tick under 200: 15 deaths and 222 survivals. No visit with `skillCd` > 0 issues a skill command.

No command, lined-at-1, nearest-rival, incoming, shell, ammo, `fireCd`, distance, or tick predicate puts the deaths on one side and the survivals on the other. The ready-cast side is empty of deaths in this window, and that is the same direction as the 8 survivals next to the single `6b1cc518` death. It does not isolate a lever: the deaths sit in the `skillCd` > 0 visits, and those visits stay mixed. The 76-job and 97-job visit splits stay the published mixed results and are not reopened here.

Starred-center cooldown first deaths, the same cell with stars already above 0 and `skillCd` > 0, are 37 of 94. The 97-job window had 42. The first 76 had 30. That is the same family. It is not a new contrast.

## Place 4 and the mid-rank slide

Place 4's 80 stars on 27 matches (2.963 per match) against place 1's 175 on 19 (9.211) is a larger per-match gap than the 00hkt window's 2.833 versus 7.36. Place 4's mean opponent rating is 2441.44 against place 1's 2357.72. About 84 points does not account for about 6.2 stars per match. Place 4 also holds 15 of the 24 strict early-naked deaths, and its mean first-death tick is 215.11 against place 1's 372.79. The closing platform rank is 144, rating 2340.14. The 00hkt close was rank 128, rating 2422.62. Rank is 16 places further from the top and the rating is 82.48 lower. The frozen board row is rank 142, rating 2345.24, fifth `根本打不过啊` at 3716.01, gap 1370.77. The 00hkt frozen gap was 1246.08 against fifth `財多身子弱` at 3675.0, with our row at 2428.92. The own row fell. This slide is a real performance signal. It is not the Rule B rollback statistic, and it is not platform noise.

## Residual sc1

The informational comparison uses the same last 200 hash-verified sc1 version 8 jobs, `36cb4e24` at `2026-11-10T09:05:08.049513Z` through `c3a35b49` at `2026-11-11T01:40:06.761458Z`. Membership was checked on the career file: n = 200, both endpoints match, mean place stays 2.515. The reference was not replaced. On this board the refit rating is 2310. The 00hkt board rated the same 200 at 2290. Those jobs are not sc45 evidence. `c3a35b49` stayed version 8.

## Informational cumulative, monitoring only

The 16hkt 76, the 00hkt 97, and this 94 are 267 jobs, `ce497e76` through `5591bf38`. Places 70 / 59 / 74 / 64. Mean place 2.49438202247191 (666/267). Strict early-naked first deaths are 60, the published 14 plus the published 22 plus these 24. The visit-level counts above are this window only. This cumulative rating is monitoring. It is not a new Rule S. Rule S was scored at 00hkt on the 173 and does not fire. This KEEP is not a second final assessment of the tip. On this board the cumulative point is 2430 against the same reference at 2310. The lower bound of (sc1 reference − cumulative) is −350 and −310. The reverse bound of (cumulative − sc1) is −90 and −120. Both directions are below 0. The reverse bound is not a live-improvement gate.

## After the freeze

Nine succeeded MAIN jobs through `5a780a8e` at `2026-11-12T00:40:09.483922Z` hash to `15409f8c…`, speech `sc45`, faults 0, our outcome faults 0. They are outside the bootstrap. One is a strict early-naked death, `1cdb717b`, place 4, tick 209, `skillCd` 18, command `go`, not incoming, not lined at 1, nearest rival 1. It is one match, after the freeze. The other eight are outside the strict cell.

## Shared matches

Six job ids inside the continuation are on both the MAIN and TEST pages. Both accounts are the same bytes. `8cd0a092`: MAIN place 1 / TEST place 4, neither in the cell. `94e47cc9`: MAIN place 1 / TEST place 2, neither in the cell. `68947183`: MAIN place 1 outside the cell, TEST place 4 inside it at `skillCd` 54. `759bbeb4`: MAIN place 1 outside the cell, TEST place 3 inside it at `skillCd` 72. `77bb38a2`: MAIN place 3 inside the cell at `skillCd` 80, TEST place 1 inside it at `skillCd` 9. `67667afc`: MAIN place 4 inside the cell at `skillCd` 15, TEST place 1 outside it. One later shared job, `c2af6f0d`, is outside this bootstrap: MAIN place 3 is outside the cell, and the TEST seat is inside it at `skillCd` 21. None of these is a code contrast.

## Next path

sc51 stays parked. This window does not isolate one clean contrast. Rule S stays the 00hkt score. It does not fire, and this cycle does not score it again. That does not name a next lever.

The next bounded path is the same Expert investigation, updated with this window, and not a bare hold. The 00hkt fact was one strict early-naked death at `skillCd` 0 (`6b1cc518`, command `aim fire`) sitting next to 8 survivals in the same ready-cast geometry. This window adds 10 ready-cast visits and 0 ready-cast deaths, including 4 visits that issue a skill command and live. `6b154023` stays a `skillCd` 61 incoming death with nearest rival 4. `f4f9fabc` stays outside the cell, with 1 star and no nearest rival. The `skillCd` > 0 visits stay mixed (25 die next, 263 live). Incoming is populated on both sides, and the tilt has now pointed both ways across the three post-tip windows. Place 4's star and kit under-collection continued, and the account's rank moved from 128 to 144.

`bankedCdLeave`, `earlyCdHold`, `nakedCdNoFire`, and `earlyCdLineAvoid` stay closed. `oneCast` and `turnAware` stay as already measured. `dodge` 0 is already live on MAIN and on TEST. Aimed-line sc39–sc42, `repairSteps` 8→4, and `retreatR` alone stay unisolable. This PR does not open a DESIGN, a dig, or a confirmatory stream. `SEED_REGISTRY.json` was not edited. Weight-space editing is out of scope.
