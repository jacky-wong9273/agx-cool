# sc1 fresh window (candidate note, 2026-11-10 04:00 HKT)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted. The final `/me` read was 2026-11-10 04:50 HKT.

The keep decision is in `2026-11-10_04hkt_keep.json`. Decision-row faults are 0 and outcome faults are 0 on the 49 hashed matches in the rate window, and on the four succeeded matches hashed after the freeze. The early 1 hp center death with the shield down is the same candidate as the 00:48 HKT note. It is still unfixed. sc40 is archived on main by PR #179 as NO-GO_HARM. sc41 is archived by PR #181 as place label I. sc42 is archived by PR #183 as place label I. sc43 passed the locked 78M place bar (S+) and is TEST version 5. The first live score of that locked gate is NOT YET (n=4). That is not a MAIN tip. The in-flight sc44 dig is a separate lane and is not scored here.

## Place in the fresh window

The fresh window is succeeded rated MAIN jobs created at or after `2026-11-09T16:20:29.073486+00:00` and before `2026-11-09T20:25:12.661426+00:00`. That is 49 matches, ordinals 997–1045 in `2026-11-10_04hkt_sc1_matches.jsonl`. `final` is the last recorded `me` on our training export. Tick is the last alive decision.

| Place | n | Mean stars | Mean kills | Mean deaths | Mean lives left | Mean score | Early naked center | Mean first-death tick | Mean stars at first death | Mean rejected | Deaths at hp 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 10 | 7.500 | 3.500 | 1.600 | 1.400 | 28.300 | 1 | 370.667 | 1.667 | 13.600 | 16/16 |
| 2 | 14 | 6.143 | 2.714 | 1.857 | 1.143 | 22.714 | 0 | 338.286 | 1.786 | 12.643 | 23/26 |
| 3 | 10 | 3.700 | 1.700 | 2.000 | 1.000 | 14.500 | 2 | 286.500 | 1.300 | 9.200 | 20/20 |
| 4 | 15 | 2.933 | 1.200 | 2.000 | 1.000 | 11.467 | 3 | 183.333 | 1.067 | 12.200 | 26/30 |

An early naked center death is a first death whose last-alive tick is before 400, at hp 1, `shieldHp` 0, stars still 0, and Chebyshev distance at most 4 from cell `[10, 10]`. There are 6 of these in the 49. Place 1 holds 1. Place 2 holds 0. Place 3 holds 2. Place 4 holds 3. `skillCd` on the 6 runs from 1 to 105 (sum 256, mean 42.667) and is never 0. The shield effect map is empty on all 6, and `shieldHp` is 0. The cast rule in sc1 requires `skillCd === 0`, so it could not have fired on these 6.

Place 4 is the short star line (mean stars 2.933 on n=15) and dies earlier (mean first-death tick 183.333 on all 15) than wins (mean stars 7.500 on n=10, mean first-death tick 370.667 on 9 of the 10). Wins also die at hp 1 on 16 of 16 deaths. One place-1 match never died: `88874288-b0a1-418b-b6a3-e5166df80f2c`, final stars 5, kills 2, deaths 0, hp 1, lives 3, score 22. Place 1’s mean first-death tick is over those 9.

The same shield-cooldown center death also shows up after a star has already been collected. Of the first deaths before tick 400 that are hp 1, `shieldHp` 0, `skillCd` greater than 0, and within Chebyshev 4 of `[10, 10]`, 24 already have at least one star. `skillCd` on those 24 runs from 3 to 95 (sum 1139, mean 47.458) and is never 0. Place 1 holds 4, place 2 holds 6, place 3 holds 4, and place 4 holds 10.

Six other first deaths before tick 400 are neither the strict naked cell nor the starred cooldown cell:

- `28c50b23-d52b-4ae3-906e-5ababf1bf510` (place 2, tick 260, hp 1, stars 1, `skillCd` 103, shieldHp 1, effects {"shield": 13}, cell `[11,11]`, Chebyshev 1, commands `turn go`).
- `cee18bc4-57d0-42ae-8849-e1f89ab97024` (place 4, tick 124, hp 2, stars 0, `skillCd` 49, shieldHp 0, effects {}, cell `[10,13]`, Chebyshev 3, commands `turn turn go`).
- `f9ee7dba-ea80-4470-aea3-956983e64c70` (place 2, tick 272, hp 2, stars 2, `skillCd` 65, shieldHp 0, effects {}, cell `[11,9]`, Chebyshev 1, commands `aim fire`).
- `29cba65b-19cb-4ea1-bf73-14216bd53ad2` (place 3, tick 137, hp 1, stars 0, `skillCd` 44, shieldHp 0, effects {}, cell `[17,12]`, Chebyshev 7, commands `turn turn go`).
- `5085448c-2bc5-42ae-96a0-7130d24ead7f` (place 4, tick 161, hp 2, stars 1, `skillCd` 33, shieldHp 0, effects {}, cell `[10,10]`, Chebyshev 0, commands `turn go`).
- `63359a0e-3469-4856-a248-3820a25b5f0e` (place 2, tick 108, hp 1, stars 0, `skillCd` 59, shieldHp 0, effects {}, cell `[9,5]`, Chebyshev 5, commands `turn go`).

No strict early-naked death in this window has `skillCd` 0. Deaths that are not at hp 1 are why place 2 is 23/26 and place 4 is 26/30. Place 1 is 16/16 and place 3 is 20/20.

Mean opponent rating on this cycle's frozen board is 2275.98 in the fresh window (147 rated opponents, 49 jobs) and 1955.53 in the v7 block (150 rated opponents). Across the 1045 sc1 jobs the mean is 2325.84 (3135 opponents). The fresh mean place is 2.612 (128/49) against v7's 2.38. On the refit the fresh point rating is 2140 and refit v7 is 2100. The one-sided lower bound of (fresh − v7) is −310 on both seeds, so this window does not show a significant improvement. The rollback bound on (v7 − fresh) is −390 and −400. The platform rank was 140 at the opening read (rating 2280.19) and 137 at the closing `/me` (rating 2311.75). That platform move is not the rollback statistic. Fifth on the frozen board is `時來運到` at 3673.20. The gap from the opening rating is 1393.01. Fifth on the closing board is the same name at 3688.01, and the gap from the closing `/me` rating is 1376.26. The place-4 short-star line, the stalled mid-rank, and the 6 strict cooldown deaths are the match-level signal. sc43 changes `repairSteps` from 16 to 8. It does not change the cast, so it does not directly address these deaths.

The largest gap inside the 49 is 331.748 seconds, between `ea8b6e9f-ef27-48d8-b1fd-d2f66de833f6` and `490bbdc0-94de-4a36-a2a9-9dc765e50412`. That is the ordinary five-minute cadence. No gap inside the window is longer than 360 seconds. No opponent rating is missing on the frozen board. Two fresh matches face the duplicate name `test2`: `cf96eeee-0ebd-4ccb-bf38-bf967e5bc35e` (place 4) and `f2e03986-9075-4132-aded-f4269b89235f` (place 3). Dropping duplicate-name matches leaves the fresh point at 2200 (n=47) against v7 at 2060 (n=44), and the (v7 − fresh) bound stays below zero (−480 on seed 7, −550 on seed 11).

## The 6 early deaths

| Job | Place | Tick | skillCd | Nearest rival | Commands | Cell |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `a9a004d9-39b3-4c31-84ef-cb5038b23fc1` | 3 | 269 | 60 | 1 | turn turn go | [11,10] |
| `ee0480d8-116c-4380-8709-3fb484532b6e` | 1 | 125 | 29 | 1 | fire | [10,9] |
| `6f3c2ae8-2f46-4256-829c-6f610638b11f` | 4 | 114 | 45 | 1 | aim fire | [12,10] |
| `02065288-7911-484b-bdb7-27150e4980f1` | 4 | 171 | 16 | 3 | turn turn go | [7,9] |
| `fbc36948-48da-43e2-a407-51fbead3b361` | 4 | 90 | 105 | 1 | fire | [11,9] |
| `a9c34813-040e-4a9a-a4a8-41e2f59f8bd4` | 3 | 158 | 1 | 1 | turn go | [7,10] |

Commands on these 6 are `turn turn go` (2), `fire` (2), `aim fire` (1), and `turn go` (1). Nearest rival is 1 on 5 and 3 on 1.

## TEST version 5, informational

The scored TEST window is 4 jobs. Strict early-naked center deaths are 0/4. Mean place is 2.5 and mean stars are 7.25. Those counts are not a promotion statistic. The locked gate is NOT YET because n is 4. One job hashed after the freeze, `f4739e21-24a9-44e2-869a-acb3c0b4a8c1`, is a strict early-naked center death (place 4, tick 149, `skillCd` 39, cell `[6,8]`, commands `aim`) and is outside the 0/4.

## After the freeze

Four succeeded MAIN matches after the rate freeze are outside the 6/49 count. None of them is a strict early-naked center death.

- `4c69dde2-d7c0-472f-baba-9702d8347814` place 1, tick 710, stars 6, `skillCd` 66, Chebyshev 1, hp 1, shieldHp 0, cell [9,9], commands `turn go`. Not an early death. Final stars 9, score 29.
- `d625e3b1-af1b-4b3a-9c00-0363bfbd2331` place 2, tick 357, stars 2, `skillCd` 28, Chebyshev 3, hp 1, shieldHp 0, cell [11,13], commands `turn turn go`. Starred center cooldown first death. Final stars 6, score 26.
- `a7bb9780-5d9b-4cae-8a67-154272de8379` place 1, tick 331, stars 4, `skillCd` 6, Chebyshev 4, hp 1, shieldHp 0, cell [6,11], commands `turn go`. Starred center cooldown first death. Final stars 7, score 25.
- `2bf6bcaf-55ce-4e9a-bd27-e4c413f4284b` place 2, tick 248, stars 1, `skillCd` 43, Chebyshev 2, hp 1, shieldHp 0, cell [8,11], commands `turn go`. Starred center cooldown first death. Final stars 5, score 21.

`d5176ef6-e7f9-478b-a3eb-218c435d4926` was still queued at the final read and is not hashed.
