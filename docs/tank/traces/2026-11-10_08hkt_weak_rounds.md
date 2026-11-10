# 2026-11-10 08:31 HKT — weak rounds (candidate only)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted. The last `/me` read was 2026-11-10 08:31 HKT. The closing leaderboard was 08:46 HKT.

The keep decision is in `2026-11-10_08hkt_keep.json`. Decision-row faults are 0 and outcome faults are 0 on the 46 hashed matches in the rate window, and on the five succeeded matches hashed after the freeze. The early 1 hp center death with the shield down is the same candidate as the 04:50 HKT note. It is still unfixed. sc40 is archived on main by PR #179 as NO-GO_HARM. sc41 is archived by PR #181 as place label I. sc42 is archived by PR #183 as place label I. sc43 passed the locked 78M place bar (S+) and is TEST version 5. The 08:31 HKT score of that locked gate is PASS (n=50). That is MAIN-eligible. It is not a MAIN tip. sc44 is archived by PR #187 as NO-GO_HARM. The in-flight sc45 dig is a separate lane and is not scored here.

Strict early-naked center death means the first death is before tick 400, `hp` 1, `shieldHp` 0, `stars` 0, and Chebyshev distance at most 4 from cell (10, 10). Starred center cooldown means the same cell with `stars` at least 1 and `skillCd` above 0.

## Fresh MAIN window, n=46

Place 1 mean stars 8.583 (n=12). Place 4 mean stars 2.333 (n=9). Place 4 mean first-death tick 241.556 on 9 of 9. Place 1 mean first-death tick 473.333 on 12 of 12. One place-3 match never died (`76365100`).

Strict early-naked center deaths: 6/46. `skillCd` is 7–116 (sum 371, mean 61.833) and is never 0. `shieldHp` is 0 and the effect map is empty.

| job | place | tick | cell | skillCd | stars | nearest | commands |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `4e247a08` | 3 | 107 | [14, 6] | 37 | 0 | 3 | turn go |
| `107c788d` | 3 | 341 | [7, 9] | 7 | 0 | 1 | turn turn go |
| `462239bd` | 2 | 274 | [9, 11] | 75 | 0 | 2 | go |
| `348d5b81` | 4 | 260 | [11, 11] | 74 | 0 | 3 | turn go |
| `ad467501` | 3 | 194 | [9, 10] | 116 | 0 | 1 | turn turn go |
| `352635fe` | 2 | 226 | [7, 6] | 62 | 0 | 4 | turn turn go |

Starred center cooldown first deaths: 24/46. `skillCd` 5–107, never 0, sum 1227. By place: {'2': 7, '1': 4, '4': 7, '3': 6}.

Other first deaths before tick 400 that are neither of those two cells: 4.

| job | place | tick | cell | skillCd | stars | chebyshev | commands |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `de46c1d1` | 3 | 275 | [18, 14] | 29 | 0 | 8 | turn turn go |
| `ee960f19` | 1 | 237 | [16, 8] | 2 | 1 | 6 | turn go |
| `ea0843ab` | 4 | 180 | [15, 15] | 35 | 1 | 5 | turn go |
| `3f5766e6` | 1 | 331 | [15, 15] | 2 | 1 | 5 | turn go |

## Hashed after the freeze, not in the 6/46

- `a005bb09-7933-4bf5-91e8-6c15d87fc02f` place 4, ordinal 1092, early-naked False, starred-center True, first death tick 207, stars 1, skillCd 22
- `15386537-de92-4ae2-aa8a-10e80ac4dcc0` place 1, ordinal 1093, early-naked False, starred-center True, first death tick 394, stars 2, skillCd 55
- `ec92a3b0-0080-48e6-85dc-3239f765b655` place 2, ordinal 1094, early-naked False, starred-center False, first death tick 442, stars 2, skillCd 9
- `4ac32740-ca2a-463f-aea7-5f36072e7991` place 1, ordinal 1095, early-naked False, starred-center True, first death tick 219, stars 2, skillCd 90
- `5b10339e-30c6-4392-8461-fdabf4c6e043` place 4, ordinal 1096, early-naked False, starred-center True, first death tick 165, stars 1, skillCd 74

## TEST version 5, informational, n=50

Strict early-naked center deaths: 13/50. Contemporaneous MAIN sc1 in the same created_at span is 7/50 (the 6 above plus `a9c34813`, tick 158, skillCd 1). TEST place 4 holds 7 of the 13 and has mean stars 2.438 (n=16) against place 1 mean stars 8.467 (n=15). These counts are not a promotion statistic. sc43 changes `repairSteps` to 8 and does not edit the cast. The five TEST jobs hashed after the freeze are outside the 13/50. One of them, `8a3ebd70`, is a strict early-naked death (place 4, tick 112, `skillCd` 68) and is not in the 13/50.

| job | place | tick | cell | skillCd | stars | nearest | commands |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `f4739e21` | 4 | 149 | [6, 8] | 39 | 0 | None | aim |
| `154acc44` | 4 | 219 | [10, 9] | 13 | 0 | 1 | turn go |
| `696fa089` | 1 | 218 | [10, 9] | 12 | 0 | 3 | turn go |
| `eaf50ded` | 4 | 257 | [13, 11] | 37 | 0 | 4 | turn go |
| `f302c6ec` | 1 | 222 | [8, 9] | 79 | 0 | 5 | turn go |
| `d64dabfa` | 3 | 168 | [10, 9] | 87 | 0 | 2 | go |
| `3fcd20a9` | 4 | 175 | [6, 12] | 2 | 0 | 1 | go |
| `58fb1409` | 1 | 363 | [9, 10] | 74 | 0 | 1 | go |
| `d6426480` | 4 | 227 | [6, 12] | 83 | 0 | 1 | fire |
| `d4a2d6af` | 4 | 137 | [12, 7] | 49 | 0 | 2 | turn go |
| `42ee47ba` | 2 | 157 | [13, 10] | 80 | 0 | 1 | turn turn go |
| `08557766` | 2 | 172 | [11, 10] | 28 | 0 | 3 | turn go |
| `1bf00dbf` | 4 | 81 | [11, 7] | 103 | 0 | 2 | aim fire |

## Rank

Opening `/me` at 00:19:02Z is rank 135, rating 2344.38, the same cell as the frozen board. Fifth on that board is `duckduck` at 3691.22. The gap is 1346.84. The closing board at 00:46:33Z has fifth `duckduck` at 3707.76 and the own row at rank 136, rating 2343.29. The gap from that own row is 1364.47. The last `/me` (00:31:35Z) is rank 135, rating 2344.09, games 7675. The mid-pack gap is still about 1364. That is a strategy signal. It is not a rollback.
