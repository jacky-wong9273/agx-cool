# sc1 fresh window (candidate note, 2026-11-09 04:47 HKT)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted.

The keep decision is in `2026-11-09_04hkt_keep.json`. Decision-row faults are 0 and outcome faults are 0 on the 91 hashed matches in the rate window, and on the seven succeeded matches hashed after the freeze. This is not a correctness emergency. The 20:36 HKT weak-round note is the same candidate. It is still not a measured fix. The parked sc2 through sc19 offline results are not evidence about this live window, and this cycle does not restart those lines. No new design was opened.

## Place in the fresh window

The fresh window is succeeded rated MAIN jobs created at or after `2026-11-08T12:35:08.986605Z` and before `2026-11-08T20:10:16.673615Z`. That is 91 matches, ordinals 664–754 in `2026-11-09_04hkt_sc1_matches.jsonl`. It covers the missed 00:00 HKT slot and this 04:00 HKT slot. A trailing four-hour subset was not substituted for it. `final` is the last recorded `me` on our training export. Tick is the last alive decision, the same field the 20:36 ledger stored.

| Place | n | Mean stars | Mean kills | Mean deaths | Mean lives left | Mean score | Early naked center | Mean first-death tick | Mean stars at first death | Mean rejected | Deaths at hp 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 27 | 8.074 | 3.630 | 1.556 | 1.444 | 29.926 | 7 | 355.440 | 1.760 | 14.815 | 41/42 |
| 2 | 22 | 5.636 | 2.591 | 1.909 | 1.091 | 21.227 | 2 | 364.409 | 1.682 | 13.409 | 39/42 |
| 3 | 24 | 4.000 | 1.458 | 1.875 | 1.125 | 14.625 | 6 | 342.792 | 1.375 | 13.708 | 44/45 |
| 4 | 18 | 2.500 | 1.389 | 1.944 | 1.056 | 11.278 | 8 | 213.444 | 0.722 | 10.889 | 35/35 |

An early naked center death is a first death whose last-alive tick is before 400, at hp 1, `shieldHp` 0, stars still 0, and Chebyshev distance at most 4 from cell `[10, 10]`. There are 23 of these in the 91. `skillCd` at the death is never 0 (minimum 7, maximum 103, mean 60.870), the shield effect map is empty on all 23, and `shieldHp` is 0. The cast rule in sc1 requires `skillCd === 0`, so it could not have fired on these deaths. Place 4 holds 8 of the 23. Place 1 holds 7. Place 3 holds 6. Place 2 holds 2. Last place is still the short star line (mean stars 2.500 on n=18) and dies earlier (mean first-death tick 213.444) than wins (mean stars 8.074 on n=27, mean first-death tick 355.440). Wins also die at hp 1 (41/42 deaths on place 1). Mean rejected commands are higher on place 1 (14.815) than on place 4 (10.889). Two place-1 matches never died: `210e710a` finished with 11 stars, and `1d134b57` finished with 2 stars, 4 kills, and score 22. That 2-star win is one match.

The same shield-cooldown center death also shows up after a star has already been collected. Of the 67 first deaths before tick 400, 62 are hp 1, `shieldHp` 0, `skillCd` greater than 0, and within Chebyshev 4 of `[10, 10]`. Twenty-three of those 62 are the strict rows above (stars still 0). Thirty-nine already have at least one star. `skillCd` on those 39 is never 0 (minimum 1, maximum 107, mean 57.667). Place 1 holds 9 of those 39, place 2 holds 11, place 3 holds 11, and place 4 holds 8. Five other first deaths before tick 400 are not that exact cell:

- `76e39cf0` (place 1, tick 284, stars 1, `skillCd` 5, cell `[15, 8]`, Chebyshev 5) is the same hp-1 cooldown death one cell outside the cutoff.
- `0ad51a9e` (place 1, tick 256, hp 2, stars 1, `skillCd` 76, cell `[10, 7]`) and `075136e9` (place 2, tick 267, hp 2, stars 0, `skillCd` 40, cell `[10, 10]`) are the hp-2 form of the same near-center cooldown death.
- `1b53fd24` (place 4, tick 205, hp 1, `shieldHp` 1, shield effect 21, `skillCd` 111, stars 1, cell `[12, 10]`) and `8c95a052` (place 3, tick 195, hp 1, `shieldHp` 1, shield effect 16, `skillCd` 106, stars 2, cell `[11, 9]`) died while the shield was already up, near the center. Two matches. They are not a new mode.

None of the 62 center-cooldown deaths have `skillCd` 0. That slice is the same death the cast stack and the later sc6–sc19 levers already failed to beat on place. It is not a terrain pattern and it is not a new controller candidate. This cycle does not open a design for it.

Seven succeeded matches after the rate freeze are outside the 23/91 count. `56fb91ce` (place 2, tick 171, `skillCd` 57, stars 0, cell `[9, 12]`) and `d90d9f36` (place 1, tick 164, `skillCd` 26, stars 0, cell `[9, 11]`) are the same strict early naked center death. `f6916fe3` (place 3, tick 178, stars 1) and `8faca2b2` (place 4, tick 214, stars 2, Chebyshev 4) are the starred form. `8fc1f350` first-dies at tick 358, Chebyshev 9. `e9cb85f1` first-dies at tick 481 with 5 stars. `e9de722b` (place 4) first-dies at tick 465, inside Chebyshev 1, with 3 stars and `skillCd` 76. That last death is the same hp-1 cooldown shape after tick 400, so it is not inside the early count.

Mean opponent rating on this cycle's frozen board is 2291.32 in the fresh window and 1955.94 in the v7 block of 50. The fresh mean place is 2.363 (215/91) against v7's 2.38. On the refit the fresh point rating is 2450 and refit v7 is 2090. At the fixed scale s = 1000 the v7 block on this board is 2120 and this window is 2480. The raw place is close to v7's while the field on this board is stronger, which is why the adjusted rating sits further above v7 than the place gap does. The platform rank moved from 147 at the prior cycle to 132 at this cycle's closing read. That climb is a real signal. It is not the rollback statistic.

The largest gap inside the 91 is 328.146 seconds, between `fb05c54a` and `676f51ee`. That is the ordinary five-minute cadence. No opponent rating is missing on the frozen board. No fresh match faces `baseline`, `test1`, `test2`, or `Kenny && DSH`.

## The 23 early deaths

| Job | Place | Tick | skillCd | Nearest rival | Commands | Cell |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `31d789c7-99a6-49da-a381-f94d2cabe46e` | 3 | 176 | 50 | 1 | aim fire | [12, 11] |
| `21e99896-3fb7-4c96-a895-4a951fefdd18` | 4 | 190 | 7 | 2 | turn go | [11, 9] |
| `87536d09-b0ce-4a82-9d5b-74c99c2030f3` | 4 | 128 | 43 | 1 | fire | [13, 11] |
| `866f8dc9-4342-4e16-9302-5097601c8996` | 4 | 182 | 47 | 6 | turn go | [9, 9] |
| `d1bda555-acf9-45c8-bc14-0125102e88b2` | 3 | 333 | 14 | 1 | fire | [10, 6] |
| `0484b3d4-8081-4748-8704-8b9df7e721ab` | 3 | 124 | 78 | 1 | turn go | [10, 11] |
| `684a7df9-93bc-4848-96c9-b7593d98d546` | 2 | 218 | 101 | 1 | fire | [10, 8] |
| `1a53e830-2ef6-4dee-94ad-7a2fa059b457` | 1 | 112 | 77 | 2 | turn turn go | [12, 10] |
| `c231cc66-e66d-4c2e-87ed-c778ffb36c22` | 4 | 215 | 88 | 1 | aim fire | [8, 9] |
| `875cde95-6c83-43bd-9567-b2d74058b5bb` | 4 | 312 | 17 | 1 | fire | [10, 10] |
| `49545635-b352-4b3f-85a6-daef184a6ec4` | 4 | 220 | 85 | 1 | turn turn go | [11, 7] |
| `86367268-fd72-4b3b-ba51-3c24842d0dd0` | 1 | 317 | 58 | 1 | aim fire | [10, 12] |
| `29432e9f-623f-4db9-8417-bc01192c7209` | 4 | 145 | 32 | 1 | turn turn go | [11, 9] |
| `77398941-47de-4ad2-928a-76d6261cb6b8` | 3 | 119 | 76 | 2 | turn go | [10, 10] |
| `99fe84aa-a6c1-4d18-937f-76dea7535bd9` | 1 | 273 | 27 | 1 | turn turn go | [9, 13] |
| `10ee786f-0348-4ace-bb98-906a69263dbd` | 4 | 84 | 103 | 2 | aim fire | [10, 11] |
| `d610381d-0f16-48d8-828d-6010b2d0bc8b` | 1 | 206 | 22 | 4 | turn go | [13, 13] |
| `ff50400c-61fe-4adb-b6bc-43f522cb457c` | 2 | 78 | 101 | 1 | fire | [8, 12] |
| `94a4f433-c028-477a-b61b-fe96aad98ce9` | 1 | 234 | 54 | 1 | fire | [14, 14] |
| `676f51ee-4fdc-4c4a-bf22-028aeb3aed2b` | 3 | 131 | 52 | 1 | fire | [8, 7] |
| `d865a825-db99-42c6-99cc-77e5ee84628b` | 3 | 215 | 90 | 1 | turn go | [7, 12] |
| `eda1494b-62c6-49c8-8941-9415191898f3` | 1 | 244 | 91 | 1 | turn go | [9, 8] |
| `045bcbe2-0748-4b10-aab0-0c9f8c4051d6` | 1 | 124 | 87 | 3 | turn go | [8, 11] |

Commands on these 23 are `turn go` (8), `fire` (7), `aim fire` (4), and `turn turn go` (4). Nearest rival is 1 on 16 of them.

## What this is

sc1's `lowRetreatHp` is 0, so the v7 ring-exit is off. The same death state has now shown up in the 08:18 window (32/137), the 12:22 window (13/46), the 16:12 window (10/43), the 20:36 window (10/46), and this window (23/91), with the shield on cooldown every time. Place 1 holds 7 of the strict rows this window. The same cooldown center death with a star already in hand also occurs in wins. Opponent rating is higher in this window than in the v7 block. The adjusted rating is still above refit v7. The death state is our seat at 1 hp, near the center, with the shield down and `skillCd` above 0.

The offline stack that already failed this family is recorded in the cycle ledger: cast (sc2 #131, sc3 #134), terrain (sc4 #133, sc5 #136), and the sc6–sc19 levers (#139–#152). Those PRs stay open. They were not tipped. sc20 (`bc-17a9bf37`, `skillLineR` 2→4) was the in-flight next lane at the start of this cycle. This cycle did not measure it and did not treat a later PR title as a result. A cooldown ring-exit remains the same unmeasured candidate. This live window reconfirms the death. It does not support a new non-weight controller revision, so none is opened and none is tipped. This cycle did not retune a threshold on these 91 matches. Weight-space search is out of scope. Speech on these exports is the greeting `sc1` only. Raw exports were hashed into the match rows and were not committed. Replay bodies were not stored. Each job record says `replay_state` `available`, and the replay URL is on the match row.
