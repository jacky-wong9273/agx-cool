# sc1 fresh window (candidate note, 2026-11-07 16:24 HKT)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted.

The keep decision is in `2026-11-07_16hkt_keep.json`. Decision-row faults are 0 and outcome faults are 0 on the 45 new hashed matches, and the parser reproduces the stored fields of `5f5aaa58`. This is not a correctness emergency. The 12:40 HKT weak-round note is the same candidate. It is still not a measured fix.

## Place in the fresh window

The fresh window is succeeded rated MAIN jobs created after `2026-11-07T03:50:30.663806Z` and at or before `2026-11-07T08:20:28.538591Z`. That is 54 matches: the 9 tail rows already in `2026-11-07_12hkt_sc1_matches.jsonl`, plus ordinals 284–328 in `2026-11-07_16hkt_sc1_matches.jsonl`. `final` is the last recorded `me` on our training export.

| Place | n | Mean stars | Mean kills | Mean deaths | Mean lives left | Mean score | Early naked center | Mean first-death tick | Mean stars at first death | Mean rejected | Deaths at hp 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 8 | 7.625 | 3.75 | 1.875 | 1.125 | 28.75 | 1 | 386.6 | 1.625 | 15.25 | 15/15 |
| 2 | 17 | 5.235 | 2.647 | 1.765 | 1.235 | 20.882 | 4 | 396.4 | 1.941 | 13.765 | 28/30 |
| 3 | 21 | 3.762 | 1.905 | 1.905 | 1.095 | 15.429 | 9 | 331.3 | 0.952 | 11.333 | 39/40 |
| 4 | 8 | 2.375 | 1.125 | 2.0 | 1.0 | 10.125 | 2 | 287.5 | 1.125 | 8.75 | 16/16 |

An early naked center death is a first death before tick 400, at hp 1, `shieldHp` 0, stars still 0, and Chebyshev distance at most 4 from cell `[10, 10]`. There are 16 of these in the 54. `skillCd` at the death is never 0 (minimum 8, maximum 96, mean 45.5), and the shield effect is down on all 16. The cast rule in sc1 requires `skillCd === 0`, so it could not have fired on these deaths. Place 1 also dies at hp 1 (15/15 deaths). Last place is still the short star line (mean stars 2.375 on n=8) against wins (mean stars 7.625 on n=8). Mean rejected commands are lower on place 4 (8.75) than on place 1 (15.25).

Mean opponent rating on this cycle's board is 2407.54 in the fresh window and 1971.59 in the v7 block of 50. The higher place number in the fresh window is the mix the rating adjustment is for. The fresh point rating is still 2360 against v7's 2130.

## The 16 early deaths

| Job | Place | Tick | skillCd | Nearest rival | Commands | Cell |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `1e015f21-5f49-4aa2-8068-b3bd244a6f79` | 2 | 150 | 45 | 1 | fire | [10, 10] |
| `a876e9e3-3f00-4fe8-9a77-fc899ed16a6b` | 2 | 189 | 8 | 3 | turn turn go | [10, 9] |
| `6a78477e-20e9-4d6e-97a1-729b9c660381` | 3 | 293 | 54 | 2 | turn go | [9, 10] |
| `ba79b894-9eff-4343-94d6-4297cd82fe47` | 3 | 164 | 16 | 2 | turn go | [11, 9] |
| `f0150c82-1f1e-4ab1-a23a-6ecc17b49e7a` | 3 | 176 | 16 | 1 | fire | [11, 13] |
| `71ee9cc5-1695-430f-92ff-b0575f0beb23` | 1 | 223 | 96 | 1 | aim fire | [8, 11] |
| `19b418ee-f6ba-4ac7-90b2-7c817842217d` | 4 | 238 | 45 | 3 | turn go | [8, 10] |
| `4e17e222-b7f8-4ee3-94fe-8fd562678f85` | 3 | 210 | 34 | 2 | go | [12, 11] |
| `508fde2b-0848-45f0-8f0e-5db90799a807` | 2 | 160 | 29 | 1 | fire | [10, 11] |
| `48ef6da9-08a5-4a18-8cee-07023aa1c982` | 3 | 128 | 93 | 2 | turn go | [11, 9] |
| `23277376-8851-44c8-ad57-e8051efe606b` | 3 | 184 | 10 | 3 | turn turn go | [10, 11] |
| `99c49d15-8d96-4aab-8d89-c94095281af0` | 3 | 161 | 47 | 2 | aim fire | [12, 7] |
| `1745eaa8-ec95-4002-835d-767c97fc7f3d` | 3 | 105 | 74 | 2 | turn go | [10, 9] |
| `074e4193-e1c1-4ebb-9c24-0ec1f23b57e2` | 4 | 379 | 77 | 3 | turn go | [10, 12] |
| `55dfb182-d659-4aef-b027-7b62ab85b9a0` | 3 | 135 | 54 | 2 | fire | [9, 8] |
| `04799fe2-7f64-4750-b3d0-8d85e6f35e9b` | 2 | 161 | 30 | 1 | turn go | [10, 14] |

## What this is

sc1's `lowRetreatHp` is 0, so the v7 ring-exit is off. A cooldown ring-exit, or a refusal to step into the center while naked at hp 1, is still a candidate to measure offline against sc1 before any TEST post. This cycle did not run that measurement. Weight-space search is out of scope. Speech on these exports is the greeting `sc1` only. Raw exports were hashed into the match rows and were not committed.
