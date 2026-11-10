# 2026-11-10 16:55 HKT — weak rounds (candidate only)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted. The last `/me` read was 2026-11-10 16:55 HKT. The closing leaderboard was 16:55 HKT. The keep decision is in `2026-11-10_16hkt_keep.json`. The sc45 gate score is in `2026-11-10_16hkt_test_gate.json`.

Decision-row faults are 0 and outcome faults are 0 on the 94 hashed MAIN matches in the rate window, on the three succeeded MAIN matches hashed after the freeze, and on the 83 scored TEST matches. The early 1 hp center death with the shield down is the same candidate as the 08:46 HKT note. It is still unfixed. This cycle does not open a design for it.

Strict early-naked center death means the first death is before tick 400, `hp` 1, `shieldHp` 0, `stars` 0, and Chebyshev distance at most 4 from cell (10, 10). Starred center cooldown means the same cell and tick rule with `stars` at least 1 and `skillCd` above 0.

## Fresh MAIN sc1, n=94

Place 1 mean stars 8.000 (n=17). Place 4 mean stars 2.038 (n=26). Place 4 mean first-death tick 227.577 on 26 of 26. Place 1 mean first-death tick 410.625 on 16 of 17. One place-1 match never died (`d825ab28`).

Mean opponent rating on this frozen board is 2306.59 in place 1 and 2347.92 in place 4. That is about 41 points. It does not account for the star gap or the first-death gap. The v7 block’s opponents average 1966.71. The fresh window’s opponents average 2318.21. Mean place 2.574 is worse than v7’s 2.38 against a stronger field. The rating, not the mean place, is the rollback statistic. The fresh rating is 2220 against refit v7 2120.

Strict early-naked center deaths: 32/94. Fifteen of the 32 are place 4. One is place 1. `skillCd` is 0–93 (sum 1512). It is 0 on one match, `39b84b3f`, tick 207, cell [11, 7], command `go`, nearest rival missing. The other 31 are above 0. `shieldHp` is 0 and the effect map is empty on all 32. Death commands are `turn go` (11), `aim fire` (6), `turn turn go` (6), `go` (5), and `fire` (4). None is a dodge command.

| job | place | tick | cell | skillCd | stars | nearest | commands |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `2f90e3a9` | 3 | 131 | [12, 11] | 61 | 0 | 1 | aim fire |
| `e2848ae5` | 2 | 292 | [7, 10] | 23 | 0 |  | go |
| `25f011ca` | 4 | 122 | [12, 10] | 27 | 0 | 2 | turn go |
| `96edde2e` | 2 | 111 | [10, 7] | 71 | 0 | 3 | turn turn go |
| `8b2b2b77` | 2 | 388 | [14, 11] | 45 | 0 | 1 | turn go |
| `3d420103` | 3 | 188 | [6, 9] | 10 | 0 | 4 | turn turn go |
| `0dd6a45b` | 3 | 121 | [12, 10] | 93 | 0 | 1 | aim fire |
| `0fd0039b` | 4 | 114 | [10, 10] | 75 | 0 | 1 | fire |
| `2fa4a4cd` | 4 | 244 | [9, 7] | 89 | 0 | 3 | go |
| `387a0f1c` | 4 | 178 | [13, 10] | 1 | 0 | 2 | fire |
| `c3bdf4df` | 3 | 161 | [13, 11] | 8 | 0 | 1 | go |
| `2a72e708` | 3 | 208 | [10, 9] | 20 | 0 |  | turn go |
| `3a2ce207` | 2 | 125 | [10, 11] | 82 | 0 | 2 | go |
| `865ed4ee` | 2 | 206 | [11, 10] | 22 | 0 | 1 | turn go |
| `9ccb73eb` | 2 | 140 | [11, 12] | 41 | 0 | 1 | turn turn go |
| `558dddf1` | 4 | 212 | [10, 11] | 59 | 0 | 1 | turn turn go |
| `cc4b7f5c` | 2 | 257 | [10, 7] | 70 | 0 | 1 | aim fire |
| `ab5fc456` | 1 | 187 | [12, 12] | 22 | 0 | 1 | aim fire |
| `41221ded` | 4 | 268 | [8, 7] | 38 | 0 | 3 | turn go |
| `66a75274` | 4 | 155 | [10, 8] | 31 | 0 | 3 | turn go |
| `f6813a14` | 4 | 112 | [11, 12] | 75 | 0 | 2 | turn turn go |
| `b0a0d134` | 3 | 268 | [10, 9] | 52 | 0 |  | turn go |
| `158b09dd` | 4 | 158 | [9, 6] | 61 | 0 | 1 | turn go |
| `0fc905cc` | 4 | 223 | [12, 10] | 88 | 0 | 1 | fire |
| `e3bf74e8` | 4 | 179 | [10, 11] | 46 | 0 | 1 | fire |
| `39b84b3f` | 4 | 207 | [11, 7] | 0 | 0 |  | go |
| `7d56d1a0` | 2 | 125 | [11, 13] | 33 | 0 |  | turn go |
| `d3df7505` | 4 | 174 | [12, 8] | 12 | 0 | 1 | aim fire |
| `278a460d` | 4 | 129 | [10, 9] | 47 | 0 | 1 | turn go |
| `68388e81` | 3 | 162 | [10, 7] | 64 | 0 | 1 | aim fire |
| `8716e1f6` | 4 | 174 | [10, 10] | 62 | 0 | 2 | turn go |
| `cab0bd06` | 2 | 125 | [7, 13] | 84 | 0 | 4 | turn turn go |

Starred center cooldown first deaths: 26/94. `skillCd` 9–90, never 0, sum 1368. By place: place 1 has 6, place 2 has 8, place 3 has 7, place 4 has 5.

Other first deaths before tick 400 that are neither of those two patterns: 12. Four are place 4 and sit just outside the Chebyshev-4 box or still have shield or hp above 1. `45f9b230` dies at tick 214 on [9, 10] with `shieldHp` 1. `8b227119` dies at tick 125 on [10, 9] with hp 2.

## Hashed after the freeze, not in the 32/94

- `bf6a65a0` place 1, ordinal 1186, early-naked false, first death tick 510, stars 4
- `b3b07c26` place 3, ordinal 1187, early-naked true, tick 194, stars 0, skillCd 47
- `aae5ec95` place 4, ordinal 1188, early-naked true, tick 134, stars 0, skillCd 72

Those two early-naked deaths are outside the 32/94.

## TEST sc45, informational, n=83

This is the first scored window after the version-6 tip. The gate result is PASS and MAIN-eligible. These counts are not the gate.

Strict early-naked center deaths: 26/83. Contemporaneous MAIN sc1 in the same created_at span is 30/83. The prior published sc43 window was 13/50 TEST against 7/50 contemporaneous MAIN. This sc45 window does not show a lower live early-naked count than the MAIN jobs beside it. Offline S+ on stream `80_000_000` is not a live benefit. `dodge` 0 is the only behaviour lever, and the death commands here are still `turn go` (10), `aim fire` (5), `go` (4), `fire` (4), `turn turn go` (2), and one `wait wait`. `skillCd` is 10–110 (sum 1431) and is never 0.

TEST place 1 mean stars 8.391 (n=23). TEST place 4 mean stars 2.591 (n=22). Place 4 mean opponent rating 2379.76 against place 1 at 2274.55. Six of the 26 early-naked deaths are still place 1, so the pattern is not a guaranteed last place. It is still concentrated in the short-star finishes. Two place-1 matches never died (`f7ddf5f4`, `85548783`).

| job | place | tick | cell | skillCd | stars | nearest | commands |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `f02e43ff` | 4 | 119 | [9, 9] | 79 | 0 | 2 | turn turn go |
| `00717336` | 1 | 124 | [10, 7] | 74 | 0 | 3 | go |
| `015c6e4f` | 1 | 139 | [11, 11] | 44 | 0 | 1 | turn go |
| `5ed4d887` | 1 | 90 | [11, 9] | 110 | 0 | 1 | fire |
| `736e62c5` | 4 | 145 | [10, 9] | 66 | 0 | 1 | aim fire |
| `ba43daa1` | 1 | 98 | [9, 9] | 97 | 0 | 1 | fire |
| `882954e7` | 4 | 281 | [12, 10] | 45 | 0 | 1 | fire |
| `6aea5102` | 1 | 207 | [13, 9] | 29 | 0 |  | turn go |
| `5e8709cc` | 3 | 134 | [10, 10] | 23 | 0 | 2 | aim fire |
| `65aec3c6` | 4 | 160 | [10, 8] | 17 | 0 | 2 | go |
| `40558229` | 3 | 109 | [11, 9] | 81 | 0 | 1 | go |
| `6cb26d6a` | 4 | 175 | [9, 10] | 19 | 0 | 1 | aim fire |
| `f196e6d8` | 4 | 157 | [10, 8] | 26 | 0 | 2 | fire |
| `2c66f040` | 1 | 118 | [8, 12] | 76 | 0 | 2 | turn go |
| `d188ab23` | 3 | 127 | [10, 8] | 66 | 0 | 1 | turn go |
| `1df0c8c1` | 4 | 216 | [10, 11] | 13 | 0 | 1 | turn turn go |
| `5ccdc982` | 2 | 128 | [8, 10] | 57 | 0 | 1 | aim fire |
| `4bb0239f` | 2 | 111 | [12, 11] | 77 | 0 | 1 | turn go |
| `6a4be01f` | 4 | 179 | [10, 8] | 10 | 0 | 2 | turn go |
| `fd7f73f5` | 2 | 134 | [11, 7] | 63 | 0 | 3 | turn go |
| `a91919c3` | 3 | 103 | [7, 10] | 52 | 0 | 2 | aim fire |
| `4ec24b87` | 3 | 163 | [12, 10] | 62 | 0 | 5 | turn go |
| `53392cf0` | 3 | 207 | [11, 12] | 19 | 0 | 1 | turn go |
| `cf787021` | 2 | 207 | [11, 12] | 96 | 0 | 1 | turn go |
| `68388e81` | 4 | 163 | [11, 7] | 24 | 0 | 1 | go |
| `53c4452f` | 2 | 78 | [10, 13] | 106 | 0 | 3 | wait wait |

Starred center cooldown first deaths: 27/83. `skillCd` 3–92, never 0, sum 1080. Contemporaneous MAIN starred-center deaths are 20/83. By place on TEST: place 1 has 5, place 2 has 10, place 3 has 5, place 4 has 7.

The four TEST jobs hashed after the freeze are outside the 26/83. None of those four is a strict early-naked death. `b04735b1` and `d6b60e1a` are starred-center deaths.

## Rank

The frozen board at 08:15:48Z, the board used in the fit, has fifth `我唔係好似同你好熟` at 3735.24. The own row is rank 139, rating 2303.39. The gap is 1431.85. The TEST row on that board is rank 140, rating 2292.91. The opening `/me` body, saved at 08:09:06Z, is a different cell: rank 141, rating 2294.11, games 7764. Its response header was not retained.

The closing `/me` at 08:55:13Z (`x-request-id` `f95f49527c4545a0b687c1157cdb6d00`) is rank 135, rating 2313.96, games 7773. The closing board own row is the same cell. Fifth is `我唔係好似同你好熟` at 3727.8. The gap is 1413.84. The prior cycle’s closing own row was rank 136, rating 2343.29, gap 1364.47. Rank moved one place. Rating fell 29.33. The gap widened by about 49. That is a stalled mid-pack climb. It is not a path to fifth, and it is not Rule B.
