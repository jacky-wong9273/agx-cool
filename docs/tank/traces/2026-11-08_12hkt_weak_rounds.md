# sc1 fresh window (candidate note, 2026-11-08 12:22 HKT)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted.

The keep decision is in `2026-11-08_12hkt_keep.json`. Decision-row faults are 0 and outcome faults are 0 on the 46 hashed matches in the rate window, and on the two succeeded matches hashed after the freeze. This is not a correctness emergency. The 08:18 HKT weak-round note is the same candidate. It is still not a measured fix. The parked sc2 offline result is not evidence about this live window.

## Place in the fresh window

The fresh window is succeeded rated MAIN jobs created at or after `2026-11-08T00:15:08.233204Z` and before `2026-11-08T04:05:06.990475Z`. That is 46 matches, ordinals 516–561 in `2026-11-08_12hkt_sc1_matches.jsonl`. `final` is the last recorded `me` on our training export. Tick is the last alive decision, the same field the 08:18 ledger stored.

| Place | n | Mean stars | Mean kills | Mean deaths | Mean lives left | Mean score | Early naked center | Mean first-death tick | Mean stars at first death | Mean rejected | Deaths at hp 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 11 | 10.091 | 3.545 | 1.727 | 1.273 | 33.364 | 1 | 452.818 | 3.091 | 13.364 | 19/19 |
| 2 | 12 | 5.667 | 2.500 | 1.833 | 1.167 | 21.167 | 5 | 237.917 | 1.000 | 9.833 | 22/22 |
| 3 | 11 | 4.000 | 2.727 | 1.909 | 1.091 | 18.364 | 3 | 281.000 | 1.091 | 12.091 | 19/21 |
| 4 | 12 | 2.500 | 1.417 | 2.000 | 1.000 | 11.250 | 4 | 217.667 | 0.750 | 11.250 | 23/24 |

An early naked center death is a first death whose last-alive tick is before 400, at hp 1, `shieldHp` 0, stars still 0, and Chebyshev distance at most 4 from cell `[10, 10]`. There are 13 of these in the 46. `skillCd` at the death is never 0 (minimum 10, maximum 75, mean 36.846), the shield effect map is empty on all 13, and `shieldHp` is 0. The cast rule in sc1 requires `skillCd === 0`, so it could not have fired on these deaths. Place 2 holds 5 of the 13. Place 4 holds 4. Place 1 holds 1. Wins also die at hp 1 (19/19 deaths on place 1). Last place is still the short star line (mean stars 2.500 on n=12) against wins (mean stars 10.091 on n=11). Mean rejected commands are higher on place 1 (13.364) than on place 4 (11.250).

The two succeeded matches after the rate freeze, `dc9d8d24` (place 1) and `3c8fd3d5` (place 4), are not early naked center deaths. They are outside the 13/46 count.

Mean opponent rating on this cycle's board is 2242.18 in the fresh window and 1961.12 in the v7 block of 50. The fresh mean place is 2.522 against v7's 2.38. On the refit the fresh point rating is 2220 and refit v7 is 2100. At the fixed scale s = 1000 the v7 block on this board is 2120 and this window is 2210.

## The 13 early deaths

| Job | Place | Tick | skillCd | Nearest rival | Commands | Cell |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `4c620778-f65b-418a-95a6-4c75ede5cb9c` | 3 | 165 | 25 | 1 | turn go | [10, 10] |
| `cd88b52f-5932-44b7-83fb-f551af2d04dc` | 3 | 165 | 11 | 3 | turn turn go | [13, 9] |
| `a2d94a12-8a87-4f7f-9c3d-64afc552a12f` | 4 | 168 | 26 | 1 | turn go | [7, 11] |
| `db370292-e12e-47ad-b872-2d18b9057f93` | 2 | 131 | 39 | 3 | aim | [10, 12] |
| `49419052-51aa-4ee1-8737-c97e6e46266b` | 2 | 130 | 66 | 5 | turn go | [9, 11] |
| `8626c510-f22a-4110-a5c6-51aaab7ea436` | 2 | 175 | 33 | 3 | aim | [12, 8] |
| `36c25cec-40a3-45a6-9e27-dac7140b1ec1` | 4 | 170 | 27 | 1 | turn go | [13, 10] |
| `e72d3b3c-87d3-4dff-94f7-45c038ca7783` | 1 | 179 | 58 | 3 | turn go | [13, 8] |
| `81f18fbf-9cd9-4a9b-b664-ddec5c713af7` | 4 | 388 | 17 | 1 | fire | [10, 9] |
| `4e893267-f862-4914-b2d3-c76a796f2eff` | 3 | 282 | 10 | 1 | go | [9, 12] |
| `31408626-f181-438b-9b02-681b37408a62` | 2 | 164 | 31 | 1 | aim fire | [10, 10] |
| `db0d6e80-e041-4a7c-a285-3792865aaf78` | 4 | 155 | 75 | 2 | go | [11, 9] |
| `9435b2ac-f1e9-407c-bd05-80eb7fe3977b` | 2 | 170 | 61 | 1 | fire | [11, 11] |

## What this is

sc1's `lowRetreatHp` is 0, so the v7 ring-exit is off. The same death state has now shown up in the 08:18 window (32/137) and in this window (13/46), with the shield on cooldown every time. It is less common in first place than in the other places, and it also occurs in a win. Opponent rating is higher in this window than in the v7 block. The adjusted rating is still above refit v7. The death state is our seat at 1 hp, near the center, with stars still at 0 and the shield down.

A cooldown ring-exit, or a refusal to step into the center while naked at hp 1, remains a candidate to measure offline against sc1 before any TEST post. This cycle did not run that measurement, and it did not retune a threshold on these 46 matches. The parked sc2 DESIGN #1 failed its own early-naked bar offline; that failure is not a live result, and DESIGN #2 was not started. Weight-space search is out of scope. Speech on these exports is the greeting `sc1` only. Raw exports were hashed into the match rows and were not committed.
