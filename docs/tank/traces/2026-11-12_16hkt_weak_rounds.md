# 2026-11-12 16:00 HKT — new MAIN sc45 version 9 window

The bootstrap closes at `3f893e16` (`2026-11-12T08:00:13.396527Z`, 16:00 HKT). The board used for the rate was frozen at `2026-11-12T08:58:03.114922Z`, after the export pull and before the bootstrap. Sixteen later succeeded MAIN jobs, through `f1226612` at `2026-11-12T09:20:11.393985Z`, were hashed and left outside the bootstrap. Training bodies stayed out of git. Replay bodies were not downloaded. Each match row records `replay_url` and the job's `replay_state`.

Places below are the job seat whose display name is `jacky-wong9273`, which matches the export seat on every row in this window. The mean place is 251/97.

## New window

97 jobs, `be8885ee-3838-4b2c-8a8c-105f9f95b510` (`2026-11-12T00:00:08.748015Z`) through `3f893e16-6b94-4880-a685-ab7e4401adb1` (`2026-11-12T08:00:13.396527Z`). Ordinals 268–364. Ordinals 268–276 are the 9 jobs the 08hkt cycle hashed after its freeze. Their file sha256 values match. Source `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, speech `sc45`, version id `03231d23-ffa2-44e5-bf8b-d2dca5f4105e`. Decision faults 0. Our outcome faults 0.

Places 20 / 22 / 33 / 22. Mean place 2.5876288659793816. The already-scored 08hkt window was 19 / 20 / 28 / 27, mean place 2.6702127659574466. The already-scored 00hkt window was 25 / 20 / 28 / 24, mean place 2.5257731958762886. The already-scored first 76 were 26 / 19 / 18 / 13, mean place 2.236842105263158. This window's mean place is 2.5876288659793816. The isolated point rating is 2160 against refit v7 at 2140, and the lower bound of (v7 − fresh) is −470 on seed 7 and −490 on seed 11. Rule B does not fire. This KEEP is not a live benefit.

| Place | n | Stars | Stars / match | Mean first-death tick | Early-naked first deaths | Mean opponent rating |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 20 | 191 | 9.55 | 408.30 on 20 | 2 | 2305.92 |
| 2 | 22 | 122 | 5.545 | 375.52 on 21 | 2 | 2321.86 |
| 3 | 33 | 134 | 4.061 | 285.55 on 33 | 10 | 2325.62 |
| 4 | 22 | 60 | 2.727 | 251.14 on 22 | 10 | 2316.04 |

`cac6af50-7475-4a16-bb46-8e68654cb849` is the place-2 match with no death. It finishes at 5 stars, hp 3, and 4 kills. Every other match in this window has a first death. Place 4's mean opponent rating is 2316.04 and place 1's is 2305.92, about 10 rating points. The star gap is 6.82 per match (9.55 versus 2.727). That opponent gap does not account for the star gap. Endings are `time_limit` 55 and `last_standing` 42. The longest succeeded gap is 322.184 seconds, `9b574782` to `a06b2d11`. No gap is over 360 seconds.

Pickups, counted from events and agreeing with the final star totals:

| Place | Star | Repair | Ammo | Rejected fire | n |
| --- | --- | --- | --- | --- | --- |
| 1 | 191 | 45 | 16 | 254 | 20 |
| 2 | 122 | 52 | 17 | 338 | 22 |
| 3 | 134 | 51 | 31 | 398 | 33 |
| 4 | 60 | 28 | 16 | 255 | 22 |

Place 4 takes 28 repair kits on 22 matches (1.273 per match). Place 1 takes 45 on 20 (2.25). Place 4 takes fewer kits per match. `repairSteps` 8→4 stays closed on this window.

## Strict early-naked first deaths

Definition, unchanged: tick < 400, hp 1, shield down, stars 0, Chebyshev distance to floored center (10, 10) at most 4.

24 of 97. The already-scored 08hkt window was 24/94. The already-scored 00hkt window was 22/97. The already-scored first 76 were 14/76. `skillCd` on these 24 sums to 1068, mean 44.5. The range is 2 through 102. None is 0. Commands on the 24: `aim fire` 9, `go` 5, `fire` 5, `turn go` 3, `turn turn go` 2. Incoming true on 12 and false on 12. A rival lined at Chebyshev 1 on 11, and not on 13. Nearest rival 1 on eleven deaths, 2 on seven, 3 on two, 4 on two (`b921b78c`, `b37a8b28`), and absent on two (`fd534bab`, `3b54cfdd`). Place 4 holds 10 of the 24. Place 3 holds 10. Place 1 holds two. Place 2 holds two.

| Job | Place | Tick | skillCd | Commands | Incoming | Lined ≤ 1 | Nearest |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `1cdb717b` | 4 | 209 | 18 | go | false | 1 | 1 |
| `1162d775` | 4 | 125 | 63 | turn go | true | 0 | 2 |
| `55b76fe2` | 3 | 122 | 65 | aim fire | false | 2 | 1 |
| `817ef4c8` | 4 | 152 | 33 | fire | true | 0 | 3 |
| `dc6baf1d` | 4 | 209 | 30 | aim fire | true | 0 | 3 |
| `0578170a` | 2 | 379 | 27 | aim fire | true | 0 | 2 |
| `738c4167` | 4 | 314 | 81 | fire | false | 1 | 1 |
| `fd534bab` | 3 | 201 | 24 | turn turn go | false | 0 | absent |
| `6544deaa` | 3 | 221 | 68 | fire | false | 1 | 1 |
| `3b54cfdd` | 3 | 157 | 15 | turn go | false | 0 | absent |
| `b921b78c` | 4 | 241 | 39 | turn go | true | 0 | 4 |
| `10a0158b` | 1 | 117 | 77 | go | false | 1 | 1 |
| `6fc96169` | 3 | 233 | 73 | go | true | 0 | 2 |
| `f1d11832` | 4 | 185 | 2 | turn turn go | false | 0 | 2 |
| `3283988a` | 3 | 318 | 102 | go | false | 1 | 1 |
| `5cdc6909` | 3 | 231 | 79 | fire | true | 1 | 1 |
| `e2788108` | 4 | 162 | 34 | aim fire | false | 1 | 1 |
| `1ff4bb1e` | 2 | 182 | 49 | aim fire | true | 0 | 2 |
| `cfcc34e9` | 3 | 161 | 21 | go | true | 0 | 2 |
| `a752d310` | 3 | 145 | 39 | aim fire | false | 1 | 1 |
| `9147fdb4` | 1 | 164 | 64 | fire | false | 1 | 1 |
| `ab1b96d4` | 4 | 180 | 8 | aim fire | true | 1 | 1 |
| `b37a8b28` | 3 | 197 | 33 | aim fire | true | 0 | 4 |
| `a577bc3a` | 4 | 159 | 24 | aim fire | true | 0 | 2 |

`1cdb717b` is the ordinal-272 row the 08hkt note already hashed and left outside that bootstrap: place 4, tick 209, `skillCd` 18, command `go`, not incoming, lined at 1, nearest rival 1. It is inside this window. It is a cooldown death.

`f1d11832` is the low end of the cooldown range, `skillCd` 2, command `turn turn go`, not incoming, nearest rival 2. It is still above 0.

`817ef4c8` dies in the strict cell again later in the same match, at tick 289, `skillCd` 51, command `go`. `dc6baf1d` dies in the cell again at tick 382, `skillCd` 55, command `aim fire`. Those later rows are visits, not second first deaths. Both still have `skillCd` above 0.

The same geometry, counted on every decision in this window and not only the first death: 362 visits. 352 have `skillCd` > 0, and 26 of those die on the next decision. 326 live. 10 visits have `skillCd` 0. None of those 10 dies on the next decision. A skill command is issued on 7 of the 10. The 00hkt exception, `6b1cc518`, does not appear in this window.

The 10 ready-cast visits are seven matches, and every one lives. `be8885ee` (place 2) has `fire` at tick 162 and `skill go` at tick 164. `6544deaa` (place 3) has `skill fire` at tick 169 while incoming. `3b54cfdd` (place 3) has `skill turn go` at tick 385. `6fc96169` (place 3) has `skill aim` at tick 186 while incoming. `3283988a` (place 3) has `go`, `aim fire`, and `skill turn go` at ticks 295, 298, and 300, the last two lined at 1. `5cdc6909` (place 3) has `skill turn go` at tick 190. `c16c47fc` (place 2) has `skill turn go` at tick 231 while lined at 1. Ready cast is still not where these deaths happen.

On the 352 visits with `skillCd` > 0, every command that appears on a death also appears on more survivals:

| Command | Live | Die next |
| --- | --- | --- |
| aim | 80 | 0 |
| go | 74 | 6 |
| turn go | 47 | 3 |
| wait wait | 40 | 0 |
| fire | 37 | 5 |
| aim fire | 35 | 10 |
| turn turn go | 13 | 2 |

Lined at Chebyshev 1: 12 die and 45 live, against 14 die and 281 live when not lined. Nearest rival 1 has the same split, 12 die and 45 live. Incoming shells: 12 die and 14 live, against 14 die and 312 live with no incoming shell. Shells present: 20 die and 134 live, against 6 die and 192 live with none. Ammo 0: 1 die and 16 live. `fireCd` 0: 11 die and 212 live. Tick under 200: 14 die and 251 live. Each of those splits has deaths and survivals on both sides.

The 08hkt window had 13 incoming deaths and 6 incoming survivals on the cooldown visits. The 00hkt window had 8 incoming deaths and 9 incoming survivals. This window has 12 and 14. The incoming tilt moves from window to window. It does not isolate one command, one line condition, or one incoming condition that holds the deaths on one side and the survivals on the other.

Starred-center cooldown first deaths, the same geometry with stars already above 0 and `skillCd` above 0, are 36 of 97. They are outside the strict cell.

## What this window does not separate

The place-4 star gap is real on this window, and the opponent-rating gap of about 10 points does not account for it. Place 4 also dies earlier (mean first-death tick 251.14 against 408.30 on place 1) and holds 10 of the 24 strict early-naked deaths. Place 1 holds 2, both with `skillCd` above 0 (`10a0158b` at 77, `9147fdb4` at 64). The kit counts go the other way from a shorter repair path: place 4 takes fewer repair kits per match than place 1. `repairSteps` 8→4 stays closed.

Seven matches are the same job id on MAIN and TEST (`508a899f`, `fd534bab`, `1f475db3`, `cebd28be`, `1ff4bb1e`, `cfcc34e9`, `5ba80e6a`). The seats differ and the places differ. Both exports in those matches are the sc45 bytes. Same bytes are not a code contrast.

The account's platform standing moved during this window. The 08hkt close was rank 144, rating 2340.14. This cycle opened at rank 142, rating 2340.69, and closed at rank 135, rating 2394.97. Rank moved 9 places toward the top from that 08hkt close, and the rating rose 54.83. The 00hkt close was rank 128, rating 2422.62. This close is still 7 places further from the top than that close, and the rating is 27.65 lower. The frozen board row is rank 137, rating 2379.39, fifth `根本打不过啊` at 3708.93, gap 1329.54. That mid-rank reading is a real performance signal. It is the platform standing. It is not the Rule B statistic, and it is not a reason to open a new lever in this measurement.

This window does not isolate one clean contrast. The evidence above is the carry-forward. sc51 is the confirmatory candidate already in flight, and during this cycle its bytes became TEST tank version 7 by a post this cycle did not make. This note does not score those TEST jobs, does not open a DESIGN, and does not call a KEEP a live benefit. Closed levers stay closed: `bankedCdLeave`, `earlyCdHold`, `nakedCdNoFire`, `earlyCdLineAvoid`, `repairSteps` 8→4, `oneCast`, and `turnAware`.
