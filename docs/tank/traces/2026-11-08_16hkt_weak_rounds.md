# sc1 fresh window (candidate note, 2026-11-08 16:12 HKT)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted.

The keep decision is in `2026-11-08_16hkt_keep.json`. Decision-row faults are 0 and outcome faults are 0 on the 43 hashed matches in the rate window, and on the four succeeded matches hashed after the freeze. This is not a correctness emergency. The 12:22 HKT weak-round note is the same candidate. It is still not a measured fix. The parked sc2, sc3, sc4, and sc5 offline results are not evidence about this live window, and this cycle does not restart those lines.

## Place in the fresh window

The fresh window is succeeded rated MAIN jobs created at or after `2026-11-08T04:15:07.263544Z` and before `2026-11-08T07:50:22.719009Z`. That is 43 matches, ordinals 564–606 in `2026-11-08_16hkt_sc1_matches.jsonl`. `final` is the last recorded `me` on our training export. Tick is the last alive decision, the same field the 12:22 ledger stored.

| Place | n | Mean stars | Mean kills | Mean deaths | Mean lives left | Mean score | Early naked center | Mean first-death tick | Mean stars at first death | Mean rejected | Deaths at hp 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 12 | 8.250 | 3.583 | 1.667 | 1.333 | 29.917 | 0 | 399.167 | 2.667 | 15.333 | 18/20 |
| 2 | 9 | 6.778 | 2.444 | 1.667 | 1.333 | 23.556 | 2 | 434.778 | 2.667 | 11.667 | 14/15 |
| 3 | 11 | 4.545 | 1.818 | 2.000 | 1.000 | 16.545 | 5 | 298.727 | 1.182 | 12.182 | 22/22 |
| 4 | 11 | 2.818 | 1.273 | 2.000 | 1.000 | 11.455 | 3 | 237.818 | 0.909 | 9.455 | 21/22 |

An early naked center death is a first death whose last-alive tick is before 400, at hp 1, `shieldHp` 0, stars still 0, and Chebyshev distance at most 4 from cell `[10, 10]`. There are 10 of these in the 43. `skillCd` at the death is never 0 (minimum 3, maximum 100, mean 40.8), the shield effect map is empty on all 10, and `shieldHp` is 0. The cast rule in sc1 requires `skillCd === 0`, so it could not have fired on these deaths. Place 3 holds 5 of the 10. Place 4 holds 3. Place 1 holds 0. Wins also die at hp 1 (18/20 deaths on place 1). Last place is still the short star line (mean stars 2.818 on n=11) against wins (mean stars 8.250 on n=12). Mean rejected commands are higher on place 1 (15.333) than on place 4 (9.455).

The same shield-cooldown center death also shows up after a star has already been collected. Of the 31 first deaths before tick 400, 28 are hp 1, `shieldHp` 0, `skillCd` greater than 0, and within Chebyshev 4 of `[10, 10]`. Ten of those 28 are the strict rows above (stars still 0). Eighteen already have at least one star. Place 1 holds 7 of those 18. Two other first deaths before tick 400 are hp 2, stars 0, shield down, and near center. One is hp 1 with stars already collected and Chebyshev 8. None of the 28 have `skillCd` 0. That slice is the same death the cast stack already failed to reach, because the shield was on cooldown. It is not a terrain pattern and it is not a new controller candidate. This cycle does not open a design for it.

The four succeeded matches after the rate freeze are outside the 10/43 count. Two of them are strict early naked center deaths: `eff52b38` (place 4, tick 158, `skillCd` 24, cell `[12, 8]`) and `e3254225` (place 4, tick 158, `skillCd` 31, cell `[9, 10]`). `d09b5766` (place 3) is the stars-already-collected form (tick 176, stars 1, `skillCd` 77, cell `[13, 10]`). `65909e79` (place 1) is not near center (Chebyshev 8).

Mean opponent rating on this cycle's board is 2275.36 in the fresh window and 1961.59 in the v7 block of 50. The fresh mean place is 2.488 against v7's 2.38. On the refit the fresh point rating is 2290 and refit v7 is 2100. At the fixed scale s = 1000 the v7 block on this board is 2120 and this window is 2290.

## The 10 early deaths

| Job | Place | Tick | skillCd | Nearest rival | Commands | Cell |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `769cd6b4-d571-4f9a-b587-890fa7c9d4ae` | 2 | 138 | 48 | 2 | go | [11, 10] |
| `e9de3749-22da-40db-b904-9f4313b694dc` | 3 | 166 | 71 | 1 | fire | [9, 10] |
| `704dfe05-0f7c-4062-8620-2513b853f591` | 2 | 167 | 38 | 1 | aim fire | [11, 7] |
| `8816aa34-f6d3-487a-a5fe-92df606df613` | 3 | 130 | 34 | 1 | turn go | [8, 10] |
| `ec715ad3-e6a8-4a82-a36c-fffd4be71a53` | 3 | 151 | 36 | 1 | turn go | [10, 10] |
| `89fb8143-c90a-4004-a3bb-63456af90762` | 4 | 167 | 3 | 1 | turn go | [10, 6] |
| `c34cced6-fb21-4d6a-822e-235bc786a2b4` | 3 | 162 | 32 | 1 | aim fire | [9, 10] |
| `2113bc21-06d8-456b-9f70-020d5c1c5f60` | 4 | 187 | 3 | 4 | turn turn go | [6, 10] |
| `95df233d-2143-4508-88f5-136ddb56775c` | 4 | 129 | 100 | 1 | turn go | [10, 10] |
| `0a33c26a-3e35-4e39-aff2-19cd1a57e293` | 3 | 154 | 43 | 2 | turn turn go | [11, 11] |

## What this is

sc1's `lowRetreatHp` is 0, so the v7 ring-exit is off. The same death state has now shown up in the 08:18 window (32/137), the 12:22 window (13/46), and this window (10/43), with the shield on cooldown every time. It is absent from first place in the strict stars-still-0 count, and the same cooldown center death with a star already in hand also occurs in wins. Opponent rating is higher in this window than in the v7 block. The adjusted rating is still above refit v7. The death state is our seat at 1 hp, near the center, with the shield down and `skillCd` above 0.

A cooldown ring-exit, or a refusal to step into the center while naked at hp 1, remains the same unmeasured candidate. sc2 and sc3 already failed that cast-stack line offline. sc4 and sc5 already failed the terrain line offline. This live window reconfirms the death. It does not support a new non-weight controller revision distinct from those failed designs, so none is opened and none is tipped. This cycle did not retune a threshold on these 43 matches. Weight-space search is out of scope. Speech on these exports is the greeting `sc1` only. Raw exports were hashed into the match rows and were not committed. Replay bodies were not stored. Each job record on the authenticated page says `replay_state` `available`, and the replay URL is on the match row.
