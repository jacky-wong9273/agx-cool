# sc1 fresh window (candidate note, 2026-11-08 20:23 HKT)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted.

The keep decision is in `2026-11-08_20hkt_keep.json`. Decision-row faults are 0 and outcome faults are 0 on the 46 hashed matches in the rate window, and on the four succeeded matches hashed after the freeze. This is not a correctness emergency. The 16:12 HKT weak-round note is the same candidate. It is still not a measured fix. The parked sc2, sc3, sc4, and sc5 offline results are not evidence about this live window, and this cycle does not restart those lines. No new design was opened.

## Place in the fresh window

The fresh window is succeeded rated MAIN jobs created at or after `2026-11-08T08:10:25.403174Z` and before `2026-11-08T12:00:25.497203Z`. That is 46 matches, ordinals 611–656 in `2026-11-08_20hkt_sc1_matches.jsonl`. `final` is the last recorded `me` on our training export. Tick is the last alive decision, the same field the 16:12 ledger stored.

| Place | n | Mean stars | Mean kills | Mean deaths | Mean lives left | Mean score | Early naked center | Mean first-death tick | Mean stars at first death | Mean rejected | Deaths at hp 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 11 | 9.273 | 3.364 | 1.545 | 1.455 | 31.545 | 1 | 511.100 | 2.800 | 13.545 | 17/17 |
| 2 | 13 | 5.308 | 2.769 | 1.846 | 1.154 | 21.231 | 3 | 289.769 | 1.462 | 11.154 | 22/24 |
| 3 | 10 | 4.300 | 1.900 | 2.000 | 1.000 | 16.300 | 2 | 311.200 | 1.800 | 10.800 | 19/20 |
| 4 | 12 | 2.667 | 1.250 | 2.000 | 1.000 | 11.083 | 4 | 233.500 | 0.917 | 11.417 | 20/24 |

An early naked center death is a first death whose last-alive tick is before 400, at hp 1, `shieldHp` 0, stars still 0, and Chebyshev distance at most 4 from cell `[10, 10]`. There are 10 of these in the 46. `skillCd` at the death is never 0 (minimum 5, maximum 88, mean 50.5), the shield effect map is empty on all 10, and `shieldHp` is 0. The cast rule in sc1 requires `skillCd === 0`, so it could not have fired on these deaths. Place 4 holds 4 of the 10. Place 2 holds 3. Place 3 holds 2. Place 1 holds 1. Wins also die at hp 1 (17/17 deaths on place 1). Last place is still the short star line (mean stars 2.667 on n=12) against wins (mean stars 9.273 on n=11). Mean rejected commands are higher on place 1 (13.545) than on place 4 (11.417). One place-1 match, `47bfd4dd`, never died and finished with 13 stars.

The same shield-cooldown center death also shows up after a star has already been collected. Of the 32 first deaths before tick 400, 26 are hp 1, `shieldHp` 0, `skillCd` greater than 0, and within Chebyshev 4 of `[10, 10]`. Ten of those 26 are the strict rows above (stars still 0). Sixteen already have at least one star. Place 1 holds 2 of those 16. Six other first deaths before tick 400 are not that exact cell:

- `37729b31` (place 1, tick 359, stars 2, `skillCd` 41, cell `[5, 9]`, Chebyshev 5) and `877abcff` (place 4, tick 215, stars 2, `skillCd` 23, cell `[15, 13]`, Chebyshev 5) are the same hp-1 cooldown death one cell outside the cutoff. `37729b31` had no rival in the last-alive observation.
- `8ecb9696` (place 2, tick 127, hp 2, stars 1, `skillCd` 58, cell `[11, 11]`), `81263ca6` (place 3, tick 106, hp 2, stars 0, `skillCd` 85, cell `[11, 10]`), and `bca3a452` (place 4, tick 107, hp 2, stars 0, `skillCd` 95, cell `[10, 9]`) are the hp-2 form of the same near-center cooldown death. The 16:12 note already recorded hp-2 rows of this kind.
- `c5a38373` (place 3, tick 299, hp 1, `shieldHp` 1, shield effect 25, `skillCd` 115, stars 4, cell `[11, 18]`, Chebyshev 8) died while the shield was up, far from center, with stars already in hand. It is one match. It is not a repeated mode.

None of the 26 center-cooldown deaths have `skillCd` 0. That slice is the same death the cast stack already failed to reach, because the shield was on cooldown. It is not a terrain pattern and it is not a new controller candidate. This cycle does not open a design for it.

Seven succeeded matches after the rate freeze are outside the 10/46 count. `ef87df8d` (place 1), `b5264115` (place 4), and `8f782031` (place 2) are the stars-already-collected form. `9a899ad1` (place 3) is the Chebyshev-5 form (tick 102, stars 0, `skillCd` 88, cell `[5, 8]`). `9f311ffa` (place 3) first-dies at tick 773, with 3 stars already in hand. `8f3c2bed` (place 1, tick 265, `skillCd` 28, stars 1, cell `[15, 13]`, Chebyshev 5, commands `go`) is the one-cell-outside form and finished as a win with 8 stars. `19ee59de` (place 4, tick 111, `skillCd` 84, stars 0, cell `[11, 10]`, commands `turn go`, nearest rival 2) is a strict early naked center death. It is the same shield-cooldown state as the 10, and it is not inside the 10/46 count. `skillCd` is 84, so the sc1 cast could not have fired.

Mean opponent rating on this cycle's board is 2263.74 in the fresh window and 1965.42 in the v7 block of 50. The fresh mean place is 2.500 against v7's 2.38. On the refit the fresh point rating is 2260 and refit v7 is 2100. At the fixed scale s = 1000 the v7 block on this board is 2130 and this window is 2260.

## The 10 early deaths

| Job | Place | Tick | skillCd | Nearest rival | Commands | Cell |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `a30ac216-bb00-4e2f-bc92-af645d0c8705` | 2 | 217 | 88 | 1 | turn turn go | [9, 12] |
| `558f4ce1-b7e3-4f31-9706-3ece43940ba1` | 3 | 291 | 40 | 2 | aim fire | [14, 6] |
| `6cbd67c4-63b8-4fe4-a7cd-f06fa168f801` | 3 | 170 | 65 | 3 | turn go | [10, 13] |
| `e39cb4f9-9932-4f5c-b8b0-2fc6b81b1979` | 1 | 337 | 41 | 1 | fire | [11, 9] |
| `621d3aeb-8fab-47e6-afa4-78c725343ec1` | 4 | 143 | 53 | 2 | turn go | [11, 9] |
| `660ad734-adf0-41ea-b092-c87d7ff76645` | 4 | 134 | 59 | 6 | turn turn go | [10, 10] |
| `cb40849a-c397-473e-8085-ce49e6ac137f` | 4 | 167 | 70 | 1 | turn go | [10, 12] |
| `2fd36685-0f0d-4a7e-a1cb-a73c84817b53` | 2 | 152 | 33 | 2 | turn go | [11, 8] |
| `6bac8e52-1747-453e-ae55-541aa16e74bb` | 2 | 174 | 5 | 4 | turn go | [9, 6] |
| `e54576a2-7ea0-494d-8366-9b47d3b707bd` | 4 | 172 | 51 | 1 | turn go | [11, 10] |

## What this is

sc1's `lowRetreatHp` is 0, so the v7 ring-exit is off. The same death state has now shown up in the 08:18 window (32/137), the 12:22 window (13/46), the 16:12 window (10/43), and this window (10/46), with the shield on cooldown every time. Place 1 holds one of the strict rows this window (`e39cb4f9`, tick 337, `skillCd` 41). The same cooldown center death with a star already in hand also occurs in wins. Opponent rating is higher in this window than in the v7 block. The adjusted rating is still above refit v7. The death state is our seat at 1 hp, near the center, with the shield down and `skillCd` above 0.

A cooldown ring-exit, or a refusal to step into the center while naked at hp 1, remains the same unmeasured candidate. sc2 and sc3 already failed that cast-stack line offline. sc4 and sc5 already failed the terrain line offline. This live window reconfirms the death. It does not support a new non-weight controller revision distinct from those failed designs, so none is opened and none is tipped. This cycle did not retune a threshold on these 46 matches. Weight-space search is out of scope. Speech on these exports is the greeting `sc1` only. Raw exports were hashed into the match rows and were not committed. Replay bodies were not stored. Each job record on the authenticated page says `replay_state` `available`, and the replay URL is on the match row.
