# 2026-11-13 08:00 HKT — sixth MAIN sc45 version 9 window, and the second live TEST sc51 version 7 window

The MAIN bootstrap closes at `a57c51b1` (`2026-11-13T00:05:05.542889Z`, 08:05 HKT). The board used for the rate was frozen at `2026-11-13T00:41:36.677790Z`, after the export pull and after the hash-clause downloads, and before the bootstrap. Six later succeeded MAIN jobs, through `153d614f` at `2026-11-13T00:35:05.469039Z`, were hashed and left outside the bootstrap. Training bodies stayed out of git. Replay bodies were not downloaded. Each match row records `replay_url` and the job's `replay_state`.

Places below are the job seat whose display name is `jacky-wong9273` on MAIN and `testing-jw2` on TEST. The export seat matches the job seat on every row in both windows. The MAIN mean place is 236/96. The TEST mean place is 232/96.

## New MAIN window

96 jobs, ordinals 462–557, `e35c59bb-21a2-44d3-b8a4-380c164102fa` (`2026-11-12T16:10:10.186634Z`) through `a57c51b1-b1c2-479b-8c14-e5fdff84244f` (`2026-11-13T00:05:05.542889Z`). Ordinals 462–473 are the 12 jobs the 00hkt cycle hashed after its freeze, through `f0bc7eca-b292-4e70-8442-41bf0a847bfd` at `2026-11-12T17:05:06.382860Z`. Their file sha256 values match `2026-11-13_00hkt_keep.json` on the MAIN account, including `f0bc7eca`. Source `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, speech `sc45`, version id `03231d23-ffa2-44e5-bf8b-d2dca5f4105e`. Decision faults 0. Our outcome faults 0. `repairSteps` on this live file is 16.

Places 24 / 26 / 24 / 22. Mean place 2.4583333333333335. The already-scored 00hkt window was 22 / 27 / 25 / 23, mean place 2.5051546391752577. The isolated point rating is 2420 against refit v7 at 2120, and the lower bound of (v7 − fresh) is −730 on seed 7 and −770 on seed 11. Rule B does not fire. This KEEP is not a live benefit.

| Place | n | Stars | Stars / match | Mean first-death tick | Early-naked first deaths | Mean opponent rating | Repair |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 24 | 179 | 7.458 | 367.39 on 23 | 2 | 2343.80 | 48 |
| 2 | 26 | 146 | 5.615 | 296.19 on 26 | 4 | 2322.05 | 61 |
| 3 | 24 | 98 | 4.083 | 259.42 on 24 | 7 | 2372.61 | 48 |
| 4 | 22 | 51 | 2.318 | 208.68 on 22 | 5 | 2369.32 | 26 |

One match has no death. `dda0b78e-6397-478f-928a-c8475532b37e` is place 1 and finishes at 10 stars, hp 1, 4 kills, and 0 deaths. Every other match in this window has a first death. Place 4's mean opponent rating is 2369.32 and place 1's is 2343.80, about 25.52 rating points. The star gap is 5.140 per match (7.458 versus 2.318). That opponent gap does not account for the star gap. Endings are `time_limit` 52 and `last_standing` 44. The longest succeeded gap is 322.120 seconds, `d02b1e9c` to `c7bebf6c`. No gap is over 360 seconds.

Pickups, counted from events and agreeing with the final star totals:

| Place | Star | Repair | Ammo | Rejected fire | n |
| --- | --- | --- | --- | --- | --- |
| 1 | 179 | 48 | 29 | 346 | 24 |
| 2 | 146 | 61 | 30 | 347 | 26 |
| 3 | 98 | 48 | 17 | 296 | 24 |
| 4 | 51 | 26 | 16 | 225 | 22 |

Place 4 takes 26 repair kits on 22 matches (1.182 per match). Place 1 takes 48 on 24 (2.000). Place 4 still under-collects kits, so `repairSteps` 8→4 stays closed.

## Strict early-naked first deaths, MAIN

Definition, unchanged: tick < 400, hp 1, shield down, stars 0, Chebyshev distance to floored center (10, 10) at most 4.

18 of 96. The already-scored 00hkt window was 27/97, and the contemporaneous slice of that window was 24/88. `skillCd` on these 18 sums to 838, mean 46.56. The range is 7 through 96. None is 0. Commands on the 18: `aim fire` 7, `fire` 5, `go` 3, `turn go` 2, `wait wait` 1. Incoming true on 10 and false on 8. Lined counts: 0 on 10, 1 on 7, 2 on 1. Nearest rival: 1 on 8, 2 on 7, 3 on 1, 4 on 1, 5 on 1. place 1 holds 2, place 2 holds 4, place 3 holds 7, place 4 holds 5.

| Job | Place | Tick | skillCd | Commands | Incoming | Lined ≤ 1 | Nearest |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `e35c59bb` | 3 | 216 | 96 | aim fire | false | 1 | 1 |
| `1c1fb4e3` | 2 | 157 | 45 | wait wait | false | 0 | 3 |
| `9fb86c67` | 4 | 383 | 52 | turn go | false | 1 | 1 |
| `794b3acb` | 1 | 215 | 93 | go | false | 1 | 1 |
| `c294f200` | 2 | 115 | 74 | go | true | 0 | 5 |
| `a0dacac1` | 3 | 175 | 10 | aim fire | true | 0 | 2 |
| `92c29624` | 3 | 142 | 13 | aim fire | true | 0 | 4 |
| `05c55d9d` | 4 | 209 | 22 | fire | true | 0 | 2 |
| `c480db62` | 2 | 170 | 10 | aim fire | false | 1 | 1 |
| `f9627952` | 3 | 131 | 53 | aim fire | true | 1 | 1 |
| `855845ce` | 3 | 155 | 32 | fire | true | 1 | 1 |
| `37bb8e00` | 4 | 200 | 41 | fire | false | 1 | 1 |
| `572c8329` | 3 | 307 | 59 | go | false | 0 | 2 |
| `e01b1e45` | 4 | 103 | 83 | fire | true | 0 | 2 |
| `8476c1a0` | 1 | 161 | 34 | fire | true | 0 | 2 |
| `2c2de8ab` | 2 | 221 | 89 | aim fire | true | 0 | 2 |
| `ead86487` | 4 | 183 | 7 | turn go | false | 0 | 2 |
| `a57c51b1` | 3 | 159 | 25 | aim fire | true | 2 | 1 |

The closest cooldown deaths are `ead86487` at `skillCd` 7 (place 4, `turn go`, incoming false, nearest 2), `a0dacac1` at `skillCd` 10 (place 3, `aim fire`, incoming true, nearest 2), and `c480db62` at `skillCd` 10 (place 2, `aim fire`, incoming false, lined 1, nearest 1). `c480db62` is also an opponent-fault match: outcome faults `[6, 0, 0, 0]`, our seat 3 is 0.

## Visit split on the same cell, MAIN

The visit-level cell is the same geometry on every decision, not only the first death. Ready-cast means `skillCd` == 0.

The geometry has 269 visits in the counted split: 252 with `skillCd` > 0 (20 die next, 232 live) and 17 with `skillCd` 0 (0 die next; a skill command on 8). All 17 ready-cast visits lived. Commands on the cooldown visits are mixed (`aim fire` 7/33, `fire` 5/28, `turn go` 4/47, `go` 3/56, `wait wait` 1/27, `aim` 0/38, `turn turn go` 0/3). Lined-at-1 is 8/51 against 12/181 when not lined. Incoming is 11 deaths and 8 survivals, against 9 deaths and 224 survivals with no incoming shell. Shells present are 16/101 against 4/131 with no shell. Nearest 1 is 8/51, farther is 11/142, and absent is 1/39. Both sides are populated. No command, line, incoming, shell, or nearest split separates the deaths from the survivals.

Starred-center visits, descriptive only, are 3669, with 68 dying on the next decision and 2 later early-geometry deaths. Visible repair kits at hp ≤ 2 and shield down: 4526 (3701 within 8 steps, 813 at 9–16 steps; the two bands sum to 4514).

## Second TEST window

96 jobs, `2cbb6bc2-7c7f-4c22-88e3-704328880bbe` (`2026-11-12T16:10:10.186634Z`) through `f1e6c09f-0ecf-4d80-8bdc-430b812805e0` (`2026-11-13T00:05:05.542889Z`). The oldest 12, through `f0bc7eca`, are the jobs the 00hkt cycle hashed and left outside the first score. Their file sha256 values match `2026-11-13_00hkt_keep.json` on the TEST account. The first scored 88, `79b35f78` through `2694fc67`, stay out. Source `60632ebb03a05551d06412022a629cc1e3f6b667d641f2257db9f34e68d5dc3f`, speech `sc51`, version id `415d50b9-dde1-468d-b414-11d582251ccd`. `repairSteps` on this live file is 8. Decision faults 0. Our outcome faults 0.

Places 28 / 24 / 20 / 24. Mean place 2.4166666666666665. G2 points are 2420 on the contemporaneous MAIN block and 2500 on this block. The reverse bound of (TEST − MAIN) is −260 and −330, so `live_improvement` is false.

| Place | n | Stars | Stars / match | Mean first-death tick | Early-naked first deaths | Mean opponent rating | Repair |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 28 | 268 | 9.571 | 387.50 on 28 | 5 | 2321.72 | 39 |
| 2 | 24 | 152 | 6.333 | 357.52 on 23 | 3 | 2367.42 | 36 |
| 3 | 20 | 93 | 4.650 | 286.40 on 20 | 3 | 2353.20 | 18 |
| 4 | 24 | 70 | 2.917 | 229.12 on 24 | 8 | 2391.65 | 19 |

One match has no death. `27e07e0a-c5fb-4e22-a86b-7dddaaaaa9ca` is place 2 and finishes at 5 stars, hp 2, 3 kills, and 0 deaths, with 4 repair pickups. Endings are `time_limit` 48 and `last_standing` 48. The longest succeeded gap is 323.723 seconds, `34d325bf` to `79f686b6`. No gap is over 360 seconds.

| Place | Star | Repair | Ammo | Rejected fire | n |
| --- | --- | --- | --- | --- | --- |
| 1 | 268 | 39 | 22 | 418 | 28 |
| 2 | 152 | 36 | 16 | 317 | 24 |
| 3 | 93 | 18 | 14 | 263 | 20 |
| 4 | 70 | 19 | 15 | 206 | 24 |

Place 4 takes 19 repair kits on 24 matches (0.792 per match). Place 1 takes 39 on 28 (1.393). Place 4 still under-collects kits on TEST as well, so `repairSteps` 8→4 stays closed.

## Strict early-naked first deaths, TEST

19 of 96. The first official window was 21/88. `skillCd` on these 19 sums to 841, mean 44.26. The range is 1 through 108. None is 0. Commands: `turn go` 5, `aim fire` 4, `fire` 4, `go` 4, `turn turn go` 1, `wait wait` 1. Incoming true on 6 and false on 13. Lined counts: 0 on 7, 1 on 11, 2 on 1. Nearest rival: 1 on 12, 2 on 3, 3 on 1, 5 on 1, 6 on 1, absent on 1. place 1 holds 5, place 2 holds 3, place 3 holds 3, place 4 holds 8.

| Job | Place | Tick | skillCd | Commands | Incoming | Lined ≤ 1 | Nearest |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `20d9f545` | 4 | 201 | 25 | aim fire | false | 1 | 1 |
| `79f686b6` | 4 | 163 | 18 | fire | true | 1 | 1 |
| `5d7846cf` | 1 | 232 | 82 | turn go | false | 1 | 1 |
| `d8610e2a` | 2 | 154 | 30 | turn go | true | 0 | 3 |
| `4753eefe` | 2 | 177 | 49 | turn go | false | 0 | absent |
| `e95fb226` | 4 | 125 | 51 | aim fire | true | 1 | 1 |
| `5033559b` | 1 | 85 | 108 | turn turn go | false | 1 | 1 |
| `ca3c8904` | 3 | 148 | 44 | fire | false | 2 | 1 |
| `dbb31fac` | 4 | 140 | 48 | fire | false | 0 | 2 |
| `253cfb5f` | 1 | 273 | 51 | aim fire | true | 1 | 1 |
| `7f7f42ec` | 4 | 178 | 44 | turn go | false | 1 | 1 |
| `64ca9082` | 4 | 167 | 24 | go | false | 1 | 1 |
| `1645eb5a` | 4 | 159 | 24 | go | false | 0 | 5 |
| `00ce803a` | 3 | 120 | 68 | turn go | true | 1 | 1 |
| `5383c240` | 1 | 175 | 1 | wait wait | false | 0 | 6 |
| `27d42e1b` | 4 | 185 | 4 | fire | true | 0 | 2 |
| `22af131b` | 1 | 160 | 33 | go | false | 1 | 1 |
| `4ff83e09` | 2 | 111 | 57 | aim fire | false | 0 | 2 |
| `de2af123` | 3 | 274 | 80 | go | false | 1 | 1 |

`5383c240` is the closest to a ready cast: `skillCd` 1, place 1, tick 175, command `wait wait`, incoming false, lined 0, nearest 6. It is still above 0. `27d42e1b` is `skillCd` 4, place 4, command `fire`, incoming true, nearest 2.

## Visit split, TEST

275 visits with `skillCd` > 0 (20 die next, 255 live) and 23 with `skillCd` 0 (0 die next; a skill command on 6). All 23 ready-cast visits lived. Commands on the cooldown visits are mixed (`turn go` 5/38, `aim fire` 4/30, `go` 4/61, `fire` 4/30, `turn turn go` 2/8, `wait wait` 1/33, `aim` 0/55). Lined-at-1 is 13/38 against 7/217 when not lined. Incoming is 6 deaths and 13 survivals, against 14 deaths and 242 survivals with no incoming shell. Shells present are 14/98 against 6/157 with no shell. Nearest 1 is 13/38, farther is 6/153, and absent is 1/64. Both sides are populated.

Starred-center visits are 3636, with 56 dying next and 1 later early-geometry death. Visible repair kits at hp ≤ 2 and shield down: 6682 (5178 within 8 steps, 1502 at 9–16 steps; the two bands sum to 6680). TEST sees kits more often on this cell and collects fewer repair pickups in the window total (112 against MAIN 183).

## Equal-n kit contrast, and the nine shared matches

Window totals, n = 96 on each side: repair pickups 183 on MAIN (`repairSteps` 16) against 112 on TEST (`repairSteps` 8). Stars 474 against 583. Early-naked first deaths 18/96 against 19/96. Mean place 236/96 against 232/96. G2 points 2420 against 2500.

The 00hkt hypothesis was that `repairSteps` 8 may refuse some kit routes that 16 still takes. The equal-n repair total still goes that way, and TEST's visible-kit count at hp ≤ 2 is higher (6682 against 4526) while its repair pickups are lower. The nine shared job ids go the other way. Seats differ on every one of them. n = 9 is small. Paired repair is 9 on MAIN and 13 on TEST. Paired stars are 42 and 58. Paired place sum is 26/9 on MAIN and 22/9 on TEST.

| Job | MAIN place / seat | TEST place / seat | MAIN repair | TEST repair | MAIN stars | TEST stars | Early |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `f0bc7eca` | 1 / 2 | 3 / 0 | 0 | 0 | 7 | 8 | — |
| `ae9a4169` | 4 / 0 | 2 / 2 | 2 | 1 | 3 | 7 | — |
| `5033559b` | 3 / 2 | 1 / 0 | 0 | 2 | 5 | 10 | TEST |
| `ca3c8904` | 2 / 1 | 3 / 3 | 2 | 0 | 9 | 3 | TEST |
| `64ca9082` | 3 / 2 | 4 / 0 | 0 | 1 | 3 | 3 | TEST |
| `525365fa` | 4 / 2 | 2 / 0 | 0 | 1 | 3 | 9 | — |
| `00ce803a` | 4 / 2 | 3 / 3 | 0 | 0 | 2 | 2 | TEST |
| `eba8ea42` | 4 / 1 | 2 / 0 | 0 | 4 | 3 | 8 | — |
| `0b71244f` | 1 / 3 | 2 / 1 | 5 | 4 | 7 | 8 | — |

`f0bc7eca` is the same job id as MAIN ordinal 473. It is place 1 on MAIN seat 2 and place 3 on TEST seat 0. It was outside both 00hkt scores and is inside both windows here. Shared ids are counted once per block.

The paired sample is the better reading of the kit-to-place story on this window: the same matches do not show TEST refusing kits that MAIN takes. The aggregate gap remains, and it can still be seat and opponent mix. This cycle does not invent a lever from either reading. Offline S+ on consumed stream `86_000_000` is not a live benefit. The expected benefit of sc51 was that offline place gain. Live, the reverse bounds −260 and −330 do not separate it.

## Opponent-only faults

Our seat is 0 on every row below. These are not keep-fails.

Inside the windows: `7ceffe0d` seat 1 place 4 faults `[0, 0, 0, 8]`; `2c9e83ea` seat 2 place 1 faults `[2, 0, 0, 0]`; `bbf2e65e` seat 2 place 2 faults `[0, 0, 0, 54]`; `c480db62` seat 3 place 2 faults `[6, 0, 0, 0]`; `eba8ea42` seat 1 place 4 faults `[0, 0, 0, 49]`; `c27d0344` seat 2 place 2 faults `[0, 5, 0, 0]`; `eba8ea42` seat 0 place 2 faults `[0, 0, 0, 49]`.

`7ceffe0d` was outside the 00hkt bootstrap (ordinal 472 there, hashed and held out). It is inside this bootstrap. Outcome faults `[0, 0, 0, 8]` are on seat 3. Our MAIN seat 1 is 0. `eba8ea42` is shared: the same fault array `[0, 0, 0, 49]` is seat 3, and both our seats (MAIN 1, TEST 0) are 0.

Hashed after the freeze, outside the bootstrap: `153d614f` seat 0 place 4 faults `[0, 0, 0, 0]` time_limit source `15409f8c0d5f`; `182ae3fd` seat 1 place 1 faults `[0, 0, 0, 0]` last_standing source `15409f8c0d5f`; `995a7dca` seat 3 place 4 faults `[0, 0, 0, 0]` time_limit source `15409f8c0d5f`; `17ee6660` seat 1 place 4 faults `[0, 0, 0, 0]` last_standing source `15409f8c0d5f`; `35d1485e` seat 3 place 3 faults `[0, 0, 0, 0]` time_limit source `15409f8c0d5f`; `bd6dea95` seat 3 place 3 faults `[0, 20, 0, 0]` time_limit source `15409f8c0d5f`; `153d614f` seat 1 place 3 faults `[0, 0, 0, 0]` time_limit source `60632ebb03a0`; `9bb0898f` seat 3 place 4 faults `[0, 0, 0, 0]` time_limit source `60632ebb03a0`; `80001c1a` seat 3 place 1 faults `[0, 0, 0, 0]` last_standing source `60632ebb03a0`; `17ee6660` seat 2 place 1 faults `[0, 0, 0, 0]` last_standing source `60632ebb03a0`; `30fe7c78` seat 3 place 4 faults `[0, 0, 0, 0]` time_limit source `60632ebb03a0`; `2d4aec8f` seat 3 place 3 faults `[0, 0, 0, 0]` last_standing source `60632ebb03a0`.

`bd6dea95` is the job that was queued at the snapshot and later succeeded. The 20 faults are on seat 1. Our seat 3 is 0. It is not in the bootstrap and not in the career file.

## What this window leaves for the next one

The next fresh MAIN window starts at jobs created after `a57c51b1` (`2026-11-13T00:05:05.542889Z`). The six hashed jobs through `153d614f` (`2026-11-13T00:35:05.469039Z`) belong in that next window. Ordinals 462–557 stay out. The same cut on TEST starts after `f1e6c09f`. The closing competitions trail shows later settled jobs that this cycle did not download: MAIN `eb448cd7`, `e06ef27c`, `3b24cb65`, `5553ee65`; TEST `f785435d`, `96d752fb`, `0da7c6cf`, `d11b7f3b`. Their finish times are on the competitions score trail. Their `created_at` was not collected here. The next `mine=true` pull verifies them. They are not part of this score.
