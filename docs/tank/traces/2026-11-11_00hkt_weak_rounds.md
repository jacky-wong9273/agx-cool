# 2026-11-11 00:00 HKT — weak rounds

The fresh window is a KEEP. This note is the learning on that window. It is not a new design and it does not tip.

MAIN in the rate: 93 succeeded jobs, ordinals 1186–1278, `bf6a65a0-63f5-41e0-a6d2-6e45806af3d3` (`2026-11-10T08:20:30.283098Z`) through `a2f2f82c-3a63-4750-8240-83a222fb60a2` (`2026-11-10T16:00:12.725312+00:00`). Source hash `ea180f6d…`, speech `sc1`, decision faults 0, our outcome faults 0.

TEST in the score: 94 succeeded jobs, version-6 ordinals 84–177, `b04735b1` (`2026-11-10T08:15:11.986507Z`) through `a2f2f82c-3a63-4750-8240-83a222fb60a2` (`2026-11-10T16:00:12.725312+00:00`). Source hash `15409f8c…`, speech `sc45`, faults 0.

Nine job ids are on both pages. Each block counts the match once, at that account's seat. The rows are in `2026-11-11_00hkt_sc1_matches.jsonl` and `2026-11-11_00hkt_sc45_matches.jsonl`.

## Place 4 still finishes short of stars and dies earlier

Opponent ratings are the frozen board at `2026-11-10T16:12:26Z`. They are not a later board.

### MAIN sc1

| place | n | stars | kills | deaths | score | early-naked | starred cooldown | first-death tick | opponent rating |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 23 | 8.087 | 3.348 | 1.478 | 29.261 | 3 | 6 | 436.591 | 2280.501 |
| 2 | 28 | 5.571 | 2.571 | 1.929 | 21.000 | 5 | 9 | 361.786 | 2276.590 |
| 3 | 18 | 3.944 | 1.611 | 1.944 | 14.833 | 6 | 5 | 285.778 | 2291.734 |
| 4 | 24 | 2.458 | 0.958 | 2.000 | 9.792 | 9 | 11 | 213.375 | 2314.971 |

Place 1 mean stars 8.087 and first-death tick 436.591 (22 deaths, 1 never died). Place 4 mean stars 2.458 and first-death tick 213.375 on 24 of 24. Place-4 opponents average 2314.971 and place-1 opponents average 2280.501. The gap is about 34.470 rating points. That does not account for the star gap or the death-tick gap.

The v7 block's opponents on this same board average 1955.5 (n=150). The fresh window's opponents average 2290.4 (n=279). Mean place is 2.462 against v7's 2.38. The fitted rating, which is the rollback statistic, is 2340 against refit v7 2110. The stronger field is already in that rating. The mean-place slip is a separate observation, and it is not Rule B.

### TEST sc45, same hours

| place | n | stars | kills | deaths | score | early-naked | starred cooldown | first-death tick | opponent rating |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 28 | 7.893 | 3.393 | 1.321 | 29.321 | 1 | 7 | 424.043 | 2271.467 |
| 2 | 24 | 5.625 | 3.167 | 1.833 | 23.083 | 1 | 6 | 410.792 | 2300.881 |
| 3 | 17 | 4.059 | 1.706 | 1.765 | 15.706 | 5 | 7 | 268.882 | 2292.719 |
| 4 | 25 | 2.960 | 0.920 | 2.000 | 10.680 | 6 | 14 | 209.480 | 2348.806 |

Place 4 again dies earlier and banks fewer stars than place 1. Place-4 opponents average 2348.806 against place-1 opponents 2271.467. The star gap remains. TEST place-1 jobs that never died: `753cdd76`, `1207cd19`, `46b57a61`, `b3b8717f`, `49561b47`.

The four jobs carried in from the 16hkt after-freeze set are still not strict early-naked. `b04735b1` and `d6b60e1a` are starred-center cooldown deaths. `18af98a8` dies at tick 478. `753cdd76` is a place-1 that never died. Their re-downloaded file sha256 values match the 16hkt rows.

## Early-naked center still happens

The rule is the same as 16hkt: the last alive decision before the first death has tick under 400, hp 1, shieldHp 0, stars 0, and Chebyshev distance to (10, 10) at most 4. The tick is the previous decision's observation tick, not the died-event tick.

MAIN: 23 of 93. Nine of those 23 are place 4. Three are place 1. `skillCd` is 0 on one of them and above 0 on the other 22 (min 0, max 105). Commands: turn go 10, fire 6, turn turn go 4, aim fire 2, wait wait 1. There is no bare `go` in this MAIN early-naked set.

The `skillCd` 0 death is `b79a8eb9-258b-4c6b-9602-5615d9176a90`, place 3, tick 213, cell [10, 11], nearest rival 1, commands `aim fire`. The shield was ready and the action was aim fire. The 16hkt `skillCd` 0 death `39b84b3f` was the command `go`. This is the same box and a different command. It is one job, not a new rate.

`b3b07c26` (place 3, tick 194, cell [9, 10], `skillCd` 47, `turn turn go`) and `aae5ec95` (place 4, tick 134, cell [9, 8], `skillCd` 72, `turn turn go`) were the 16hkt after-freeze early-naked jobs. Re-download matches their stored file sha256 values, and both are still early-naked. `8050b829`, which was running and unhashed at the 16hkt refresh, succeeded inside this window: place 3, tick 181, cell [10, 8], `skillCd` 103, stars 0, commands `turn go`, hash `ea180f6d…`, faults 0.

| id | place | tick | cell | hp | shield | stars | skillCd | chebyshev | nearest | commands |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `b3b07c26` | 3 | 194 | [9, 10] | 1 | 0 | 0 | 47 | 1 | 1 | turn turn go |
| `aae5ec95` | 4 | 134 | [9, 8] | 1 | 0 | 0 | 72 | 2 | 1 | turn turn go |
| `8050b829` | 3 | 181 | [10, 8] | 1 | 0 | 0 | 103 | 2 | 1 | turn go |
| `58bf5feb` | 4 | 139 | [11, 11] | 1 | 0 | 0 | 44 | 1 | None | turn go |
| `f5b37b23` | 4 | 211 | [9, 9] | 1 | 0 | 0 | 47 | 1 | 1 | fire |
| `564354e0` | 4 | 162 | [11, 9] | 1 | 0 | 0 | 60 | 1 | 2 | fire |
| `b79a8eb9` | 3 | 213 | [10, 11] | 1 | 0 | 0 | 0 | 1 | 1 | aim fire |
| `34806e5d` | 3 | 275 | [9, 13] | 1 | 0 | 0 | 46 | 3 | 1 | turn turn go |
| `2fa639da` | 4 | 324 | [11, 12] | 1 | 0 | 0 | 44 | 2 | 2 | turn turn go |
| `85f83f5f` | 2 | 230 | [9, 10] | 1 | 0 | 0 | 68 | 1 | 1 | fire |
| `9bb6c298` | 2 | 113 | [9, 9] | 1 | 0 | 0 | 76 | 1 | 2 | turn go |
| `2293744d` | 1 | 191 | [11, 10] | 1 | 0 | 0 | 38 | 1 | 1 | turn go |
| `b9b15c4c` | 1 | 179 | [8, 10] | 1 | 0 | 0 | 49 | 2 | 1 | fire |
| `334a4603` | 2 | 266 | [8, 10] | 1 | 0 | 0 | 57 | 2 | 1 | turn go |
| `a274cea5` | 4 | 144 | [11, 9] | 1 | 0 | 0 | 39 | 1 | 2 | wait wait |
| `59ae2e48` | 4 | 139 | [10, 6] | 1 | 0 | 0 | 53 | 4 | 1 | turn go |
| `48348106` | 4 | 215 | [9, 9] | 1 | 0 | 0 | 105 | 1 | None | turn go |
| `680cbb1b` | 1 | 187 | [9, 10] | 1 | 0 | 0 | 3 | 1 | 2 | turn go |
| `7d99673e` | 2 | 227 | [11, 10] | 1 | 0 | 0 | 82 | 1 | 2 | turn go |
| `b57049e6` | 3 | 143 | [11, 9] | 1 | 0 | 0 | 38 | 1 | 1 | aim fire |
| `ee0f20c4` | 3 | 290 | [12, 12] | 1 | 0 | 0 | 17 | 2 | None | turn go |
| `1f936e4e` | 4 | 125 | [10, 9] | 1 | 0 | 0 | 41 | 1 | 1 | fire |
| `2bb6e282` | 2 | 262 | [9, 9] | 1 | 0 | 0 | 60 | 1 | 2 | fire |

TEST: 13 of 94. `skillCd` is never 0 (min 2, max 104). Commands: go 4, turn go 3, turn turn go 2, fire 2, aim fire 1, aim 1. `dodge` 0 did not remove the walk-in deaths: four of the 13 have the command `go`. Contemporaneous MAIN early-naked is 23/93. The TEST count is lower on this window. That comparison is informational. It is not the promotion statistic, and the offline S+ on stream `80_000_000` is not a live benefit.

| id | place | tick | cell | hp | shield | stars | skillCd | chebyshev | nearest | commands |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `d563295d` | 4 | 111 | [9, 10] | 1 | 0 | 0 | 94 | 1 | 2 | aim fire |
| `124bbb4b` | 3 | 237 | [6, 11] | 1 | 0 | 0 | 47 | 4 | 6 | go |
| `e82b5391` | 4 | 310 | [11, 10] | 1 | 0 | 0 | 2 | 1 | 2 | turn go |
| `4997ca7f` | 4 | 99 | [11, 11] | 1 | 0 | 0 | 104 | 1 | 1 | turn turn go |
| `7826ccbe` | 4 | 109 | [10, 7] | 1 | 0 | 0 | 61 | 3 | 2 | turn turn go |
| `275f2d38` | 3 | 148 | [14, 11] | 1 | 0 | 0 | 56 | 4 | 3 | fire |
| `a1f03e31` | 2 | 182 | [11, 10] | 1 | 0 | 0 | 5 | 1 | 2 | go |
| `5c80ca22` | 1 | 114 | [11, 10] | 1 | 0 | 0 | 73 | 1 | 2 | turn go |
| `1d5a2ef8` | 3 | 119 | [14, 7] | 1 | 0 | 0 | 70 | 4 | None | aim |
| `7ea0afb6` | 4 | 225 | [7, 10] | 1 | 0 | 0 | 62 | 3 | 4 | turn go |
| `b58911af` | 4 | 91 | [10, 9] | 1 | 0 | 0 | 96 | 1 | 1 | go |
| `f24e210a` | 3 | 132 | [12, 10] | 1 | 0 | 0 | 64 | 2 | 1 | fire |
| `d8b44d0c` | 3 | 230 | [10, 12] | 1 | 0 | 0 | 59 | 2 | 5 | go |

## Starred center, shield still on cooldown

MAIN: 31 of 93. `skillCd` min 1, max 104, sum 1829, and none of them are 0. By place the keep file has the counts: place 4 has 11 of the 31. The tank is on the center box with at least one star, hp 1, shield down, and the shield not ready.

TEST: 34 of 94. `skillCd` min 3, max 110, sum 1916, none 0. Place 4 has 14 of them.

## Deaths before tick 400 that are not those two patterns

MAIN has 10. They miss the box because hp is 2, the shield is still up, or the cell is outside Chebyshev 4. `f79bb0f6` is place 3, tick 290, hp 1, stars 2, cell [14, 5], command `go`: the cell is 5 away from center, so it is not the strict box. `d0d707c7` is place 1, tick 265, cell [10, 10], hp 1, shieldHp 1, stars 3: the shield is still up.

| id | place | tick | cell | hp | shield | stars | skillCd | chebyshev | nearest | commands |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `36cb4e24` | 4 | 202 | [10, 10] | 2 | 0 | 0 | 81 | 0 | 2 | turn go |
| `e82b5391` | 3 | 127 | [11, 11] | 2 | 0 | 0 | 64 | 1 | 1 | turn go |
| `f79bb0f6` | 3 | 290 | [14, 5] | 1 | 0 | 2 | 39 | 5 | 3 | go |
| `1b53972d` | 3 | 251 | [9, 10] | 2 | 0 | 1 | 104 | 1 | 1 | fire |
| `06b18070` | 4 | 259 | [7, 16] | 1 | 0 | 1 | 69 | 6 | 3 | turn turn go |
| `169f6058` | 4 | 171 | [9, 11] | 2 | 0 | 0 | 3 | 1 | 2 | turn turn go |
| `d0d707c7` | 1 | 265 | [10, 10] | 1 | 1 | 3 | 96 | 0 | 1 | turn go |
| `9ae4b6b0` | 2 | 325 | [13, 17] | 1 | 0 | 2 | 90 | 7 | None | turn go |
| `ed5105f7` | 2 | 84 | [10, 9] | 2 | 0 | 0 | 104 | 1 | 1 | turn go |
| `a2f2f82c` | 4 | 329 | [13, 8] | 2 | 0 | 1 | 2 | 3 | 1 | turn go |

## After the freeze, not in the rate

Nine later MAIN jobs and nine later TEST jobs were hashed for the fault clause and were not added to the bootstrap. MAIN: two more early-naked deaths, `14732665` (place 3, tick 194, `skillCd` 31, `turn turn go`) and `d1928801` (place 3, tick 119, `skillCd` 71, `turn go`). Several of the other seven are starred-center cooldown deaths, including place-4 `09b34089` (tick 257, `skillCd` 56, `aim fire`). That job's outcome fault array is [0, 0, 6, 0]. Our seat is 1, and seat 1's count is 0. Seat 2 is an opponent. Decision fault rows are 0. Source hash is still `ea180f6d…`.

TEST after the freeze: one early-naked, `1671de76` (place 2, tick 237, `skillCd` 96, `aim fire`). Faults 0. Hash `15409f8c…`. The pattern continues past the freeze marker. The next MAIN window starts at `14732665-5e90-46e7-be08-f9957b8cf5d3` (`2026-11-10T16:05:11.875757Z`); the nine hashed MAIN jobs are the start of that window. The next TEST window starts at `1671de76-a969-4a46-8c4a-73858b6e9075` at the same timestamp. These jobs are not a second score of this window. The closing 16:50 rounds were not hashed and are not the start.

## Rank

Closing `/me` at `2026-11-10T16:53:20Z` (`x-request-id` `da485a476d3b41798f956d15f21b6c00`): MAIN rank 139, rating 2344.79, games 7869. The closing board matches that cell. Fifth is `爆你缸` at 3725.88. Gap 1381.09. The 16hkt close was rank 135, rating 2313.96, gap 1413.84, fifth `我唔係好似同你好熟` at 3727.8. Rank moved four places further from fifth. The rating rose by 30.83 and the gap narrowed by 32.75. That is a stalled mid-pack climb. It is not platform noise to set aside, and it is not Rule B.

TEST closing rank 133, rating 2388.51, gap 1337.37. The 16hkt close was rank 141, rating 2295.49. The row moved up the board and is still far from fifth. The reverse G2 bounds on this window are -160 and -230. The board movement is not a demonstrated live improvement.

The frozen board used in the fit is an earlier cell: MAIN rank 141, rating 2333.2, gap 1394.74, fifth `爆你缸` at 3727.94. That snapshot is the one inside the bootstrap. The closing board was not refit.

## What this cycle does not do

No rollback is posted. The live TEST bytes stay. No MAIN tip, even though the continuation gate is PASS and MAIN-eligible. No new dig. The sc49 agent was not contacted. `origin/main` moved to `83d164cd4ff666555d24da1c3c5421325b0efb60` during this rate, the sc49 NO-GO_HARM squash. This branch was not rebased onto it, and that measurement was not read into this score.
