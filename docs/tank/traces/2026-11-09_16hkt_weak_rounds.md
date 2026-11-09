# sc1 fresh window (candidate note, 2026-11-09 16:45 HKT)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted.

The keep decision is in `2026-11-09_16hkt_keep.json`. Decision-row faults are 0 and outcome faults are 0 on the 48 hashed matches in the rate window, and on the three succeeded matches hashed after the freeze. The early 1 hp center death with the shield down is the same candidate as the 12:43 HKT note. It is still unfixed. The offline sc2 through sc38 results, the sc35 TEST window, and the in-flight sc40 dig are separate from this live MAIN rate. This cycle does not restart those lines and does not open a design.

## Place in the fresh window

The fresh window is succeeded rated MAIN jobs created at or after `2026-11-09T04:15:06.858145Z` and before `2026-11-09T08:15:10.921949Z`. That is 48 matches, ordinals 852–899 in `2026-11-09_16hkt_sc1_matches.jsonl`. A trailing four-hour subset was not substituted for it. `final` is the last recorded `me` on our training export. Tick is the last alive decision.

| Place | n | Mean stars | Mean kills | Mean deaths | Mean lives left | Mean score | Early naked center | Mean first-death tick | Mean stars at first death | Mean rejected | Deaths at hp 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 12 | 8.500 | 3.250 | 1.750 | 1.250 | 29.250 | 0 | 419.500 | 2.750 | 12.500 | 18/21 |
| 2 | 11 | 5.273 | 3.000 | 1.636 | 1.364 | 22.273 | 2 | 467.500 | 2.200 | 12.909 | 17/18 |
| 3 | 12 | 4.917 | 1.500 | 2.000 | 1.000 | 16.333 | 2 | 293.417 | 2.000 | 11.917 | 23/24 |
| 4 | 13 | 2.385 | 1.077 | 2.000 | 1.000 | 10.000 | 5 | 216.000 | 0.615 | 10.000 | 23/26 |

An early naked center death is a first death whose last-alive tick is before 400, at hp 1, `shieldHp` 0, stars still 0, and Chebyshev distance at most 4 from cell `[10, 10]`. There are 9 of these in the 48. Place 4 holds 5. Place 3 holds 2. Place 2 holds 2. Place 1 holds 0. `skillCd` on the 9 runs from 5 to 98 (sum 634, mean 70.444) and is never 0. The shield effect map is empty on all 9, and `shieldHp` is 0. The cast rule in sc1 requires `skillCd === 0`, so it could not have fired on these 9.

Place 4 is the short star line (mean stars 2.385 on n=13) and dies earlier (mean first-death tick 216.000) than wins (mean stars 8.500 on n=12). Wins' mean first-death tick, on all 12 place-1 matches, is 419.500. Wins also die at hp 1 on 18 of 21 deaths. Place 2's mean first-death tick is on 10 matches. One place-2 match never died: `13ea83e8` finished with 6 stars, 1 kill, and score 21.

The same shield-cooldown center death also shows up after a star has already been collected. Of the first deaths before tick 400 that are hp 1, `shieldHp` 0, `skillCd` greater than 0, and within Chebyshev 4 of `[10, 10]`, 15 already have at least one star. `skillCd` on those 15 runs from 11 to 107 (sum 804, mean 53.600) and is never 0. Place 4 holds 6, place 3 holds 5, place 1 holds 2, and place 2 holds 2.

Eight other first deaths before tick 400 sit outside that exact cell:

- `e928204b` (place 4, tick 129, hp 1, stars 0, `skillCd` 54, cell `[5, 8]`, Chebyshev 5, commands `turn go`). This is the strict shape one cell outside the cutoff. It was hashed after the 12:43 freeze and is now inside this rate.
- `563ba551` (place 1, tick 110, hp 1, stars 0, `skillCd` 76, cell `[15, 11]`, Chebyshev 5, commands `turn go`).
- `77740033` (place 3, tick 151, hp 1, stars 0, `skillCd` 33, cell `[16, 10]`, Chebyshev 6, commands `turn go`).
- `3a84978d` (place 2, tick 311, hp 1, stars 2, `skillCd` 16, cell `[18, 3]`, Chebyshev 8, commands `go`).
- `97023d97` (place 1, tick 362, hp 2, stars 2, `skillCd` 18, cell `[10, 11]`, Chebyshev 1, commands `turn turn go`). This first death is at hp 2, so it is not the naked hp-1 candidate.
- `2860cebc` (place 1, tick 312, hp 1, stars 2, `skillCd` 17, cell `[8, 15]`, Chebyshev 5, commands `turn turn go turn go`).
- `6b9f70d6` (place 3, tick 231, hp 1, stars 1, `skillCd` 100, `shieldHp` 1, shield effect 10, cell `[8, 12]`, Chebyshev 2, commands `aim fire`). The shield was up.
- `a48f4f70` (place 1, tick 344, hp 1, stars 0, `skillCd` 45, cell `[10, 4]`, Chebyshev 6, commands `turn turn go`).

No early first death in this window has `skillCd` 0. Eight deaths in the window are not at hp 1. They are recorded on the match rows. They are why place 1 is 18/21, place 2 is 17/18, place 3 is 23/24, and place 4 is 23/26.

Mean opponent rating on this cycle's frozen board is 2313.80 in the fresh window (144 rated opponents) and 1949.22 in the v7 block (150 rated opponents). The fresh mean place is 2.542 (122/48) against v7's 2.38. On the refit the fresh point rating is 2270 and refit v7 is 2090. The raw place is a little worse than v7's while the field on this board is stronger, and the adjusted rating still sits above refit v7. The platform rank moved from 135 at the prior cycle's final read to 133 at this cycle's opening read (rating 2334.31 to 2337.47) and was 134 at the closing `/me` (rating 2332.93). That is not a large platform stall. The place-4 short-star line is the match-level signal. The rollback statistic is the isolated bound.

The largest gap inside the 48 is 326.384 seconds, between `97023d97` and `83e3df1b`. That is the ordinary five-minute cadence. No opponent rating is missing on the frozen board. Two fresh matches face the duplicate name `test2`: `ead815c7` (place 4, also one of the 9 strict deaths) and `97023d97` (place 1). Dropping duplicate-name matches leaves the fresh point at 2280 (n=46) against v7 at 2050 (n=44), and the (v7 − fresh) bound stays below zero.

## The 9 early deaths

| Job | Place | Tick | skillCd | Nearest rival | Commands | Cell |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `93b9e532-dc8d-4507-b319-5b8a99d7191b` | 2 | 255 | 88 | 1 | turn turn go | [6, 9] |
| `d5ed014c-abfc-43c6-a878-09f30c141a8a` | 4 | 149 | 79 | 1 | aim fire | [11, 9] |
| `29898496-2fd0-4e84-96da-3ff493a6b07b` | 4 | 169 | 21 | 2 | turn go | [9, 10] |
| `66115c42-5e30-4fa2-8895-8aaf99cebe74` | 4 | 99 | 79 | 1 | go | [9, 8] |
| `ead815c7-b86d-4619-84fb-de6d1f47671f` | 4 | 108 | 73 | 2 | turn turn go | [10, 10] |
| `c3273f0f-bc2f-447e-9142-e1f229211720` | 3 | 111 | 94 | 2 | turn go | [10, 10] |
| `ded7a0cf-176a-4ba1-b22e-1648c8344ecf` | 4 | 239 | 97 | 1 | turn turn go | [11, 9] |
| `763cb9fc-f987-486c-84c9-7060abfb2287` | 3 | 94 | 98 | 2 | turn go | [9, 9] |
| `5dba1e34-fbcc-4f7b-9966-a9c6fa645e9e` | 2 | 219 | 5 | 1 | turn turn go | [11, 11] |

Commands on these 9 are `turn turn go` (4), `turn go` (3), `aim fire` (1), and `go` (1). Nearest rival is 1 on 5 of them and 2 on 4 of them.

## After the freeze

Three succeeded matches after the rate freeze are outside the 9/48 count.

- `2d548224` place 3, tick 170, stars 0, `skillCd` 61, Chebyshev 3, hp 1, shieldHp 0, commands `turn go`. This is a strict early naked center death. It is hashed and it is not in the 9/48.
- `42d265b7` place 1, tick 363, stars 2, `skillCd` 67, Chebyshev 4, hp 1, shieldHp 0, commands `turn go`. This is the starred center form. Final stars 13, score 48.
- `fee9c3ae` place 4, tick 244, stars 2, `skillCd` 53, Chebyshev 7, hp 1, shieldHp 0, commands `go`.

Their places are 3, 1, and 4. They are hashed and they are not in the bootstrap.

## TEST version 4, informational

The locked TEST gate is scored in `2026-11-09_16hkt_test_gate.json`. These counts are not a promotion statistic. On the 43 scored TEST jobs, strict early-naked center deaths are 2, both still place 1: `758cf5a4` (tick 192, `skillCd` 16, cell `[10, 10]`, commands `aim fire`) and `97c860cf` (tick 142, `skillCd` 48, cell `[8, 9]`, commands `aim`). Contemporaneous MAIN sc1 has 9 of these deaths in 42 jobs. TEST mean stars are 15.279 and mean place is 1.163 (50/43). TEST opponents on this frozen board average 1260.66. Contemporaneous MAIN opponents average 2307.53. The star gap is the weak field, not a live MAIN claim.

## What this is

sc1's `lowRetreatHp` is 0, so the v7 ring-exit is off. The same death state has now shown up in the earlier windows and in this window as 9/48 strict rows, all with the shield on cooldown. Place 4 holds 5 of the 9. The same cooldown center death with a star already in hand is 15 more first deaths. Opponent rating is higher in this window than in the v7 block. The adjusted rating is still above refit v7, and the window has 48 jobs, short of 50. The death state is our seat at 1 hp, near the center, with the shield down.

The offline stack that already failed this family stays the open FAIL PRs. sc35 is on TEST as version 4 and the live gate this cycle is NOT YET (43 jobs). sc39 is a NO-GO on main via PR #176. sc40, the radius-2 cooldown line exit, is locked on `cursor/tank-sc40-line-exit-3cbc` and its 75M measurement is not in that branch. This cycle did not score it and did not open another design. This live window reconfirms the death. It does not support a new non-weight controller revision, so none is opened and none is tipped. This cycle did not retune a threshold on these 48 matches. Weight-space search is out of scope. Speech on these exports is the greeting `sc1` only. Raw exports were hashed into the match rows and were not committed. Replay bodies were not stored. Each job record in the rate says `replay_state` `available`, and the replay URL is on the match row.
