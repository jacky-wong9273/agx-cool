# sc1 fresh window (candidate note, 2026-11-08 08:18 HKT)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted.

The keep decision is in `2026-11-08_08hkt_keep.json`. Decision-row faults are 0 and outcome faults are 0 on the 137 hashed matches in the rate window. This is not a correctness emergency. The 20:31 HKT weak-round note is the same candidate. It is still not a measured fix. The parked sc2 offline result is not evidence about this live window.

## Place in the fresh window

The fresh window is succeeded rated MAIN jobs created at or after `2026-11-07T12:30:26.062688Z` and before `2026-11-08T00:15:08.233204Z`. That is 137 matches, ordinals 379–515 in `2026-11-08_08hkt_sc1_matches.jsonl`. `final` is the last recorded `me` on our training export. Tick is the last alive decision, the same field the 20:31 ledger stored.

| Place | n | Mean stars | Mean kills | Mean deaths | Mean lives left | Mean score | Early naked center | Mean first-death tick | Mean stars at first death | Mean rejected | Deaths at hp 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 22 | 7.364 | 3.727 | 1.636 | 1.364 | 28.636 | 4 | 360.286 | 1.810 | 12.409 | 35/36 |
| 2 | 38 | 5.263 | 2.842 | 1.737 | 1.263 | 21.579 | 7 | 341.027 | 1.703 | 13.763 | 62/66 |
| 3 | 39 | 4.282 | 2.026 | 1.949 | 1.051 | 16.744 | 5 | 319.256 | 1.615 | 10.974 | 71/76 |
| 4 | 38 | 1.921 | 0.947 | 2.000 | 1.000 | 8.684 | 16 | 214.263 | 0.763 | 9.605 | 67/76 |

An early naked center death is a first death whose last-alive tick is before 400, at hp 1, `shieldHp` 0, stars still 0, and Chebyshev distance at most 4 from cell `[10, 10]`. There are 32 of these in the 137. `skillCd` at the death is never 0 (minimum 5, maximum 98, mean 48.312), and the shield effect is down on all 32. The cast rule in sc1 requires `skillCd === 0`, so it could not have fired on these deaths. Place 4 holds 16 of the 32. Place 1 holds 4. Wins also die at hp 1 (35/36 deaths on place 1). Last place is still the short star line (mean stars 1.921 on n=38) against wins (mean stars 7.364 on n=22). Mean rejected commands are higher on place 1 (12.409) than on place 4 (9.605).

The first 21 matches of this window, `09281939` through `2026-11-07T14:15:11Z`, contain 4 of these deaths. That is the partial count carried into this cycle. The cycle result is the full 32/137.

Mean opponent rating on this cycle's board is 2328.04 in the fresh window and 1964.36 in the v7 block of 50. The higher place number in the fresh window (2.679 against v7's 2.38) is the mix the rating adjustment is for. On the refit the fresh point rating is 2110, the same as refit v7. At the frozen scale s = 1000 the v7 block is 2130 and this window is 2090.

## The 32 early deaths

| Job | Place | Tick | skillCd | Nearest rival | Commands | Cell |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `655ecfd3-7a39-40e9-854b-489503114f51` | 3 | 196 | 34 | 2 | turn turn go | [11, 12] |
| `5fa27d6c-a941-4887-9732-7ca2a7a23437` | 2 | 237 | 88 | 3 | go | [11, 13] |
| `03daaab9-6308-42af-a88d-2946accd0795` | 4 | 142 | 22 | 3 | turn go | [12, 9] |
| `736f1069-31ca-4f55-b1fd-fe11ca08f932` | 4 | 140 | 44 | 3 | turn turn go | [8, 10] |
| `99113520-7889-4055-ad01-02acd7aa61ee` | 4 | 169 | 79 | 2 | go | [11, 11] |
| `49c635c3-16d3-4c12-9739-4f90f9ffec2b` | 4 | 166 | 13 | 1 | aim fire | [10, 12] |
| `fb579873-10ed-48a1-9284-398ee9e90056` | 1 | 217 | 92 | 3 | turn turn go | [11, 11] |
| `c735545c-dd0e-4a9b-be39-dd183ea3be7c` | 4 | 131 | 35 | 1 | fire | [14, 7] |
| `40f2bf04-95ff-41cf-8c0e-398fb98c652a` | 4 | 123 | 55 | 2 | wait wait | [12, 8] |
| `50cca86c-1908-405c-925c-6b7e37d149f2` | 4 | 132 | 31 | 1 | go | [9, 8] |
| `853568c3-4063-4478-945d-cd386532c951` | 3 | 216 | 96 | 1 | turn go | [10, 11] |
| `d428fee5-9e03-4de8-ae8a-9490d89d19dc` | 1 | 233 | 46 | 1 | go | [8, 13] |
| `95db2532-c836-4009-aa6c-885c2af7d169` | 4 | 235 | 98 | 3 | turn go | [11, 10] |
| `a4759b4b-32f4-4274-955b-689a6a07dc17` | 4 | 120 | 77 | 1 | turn go | [9, 9] |
| `90c5f363-54cc-4f5e-865d-cb53ebbebe82` | 4 | 171 | 26 | 2 | aim fire | [10, 10] |
| `335f6843-9076-4b72-90c7-dceb752e6d84` | 2 | 110 | 71 | 2 | go | [13, 9] |
| `f82cd85a-edee-457a-b22c-2665d6bc0eea` | 3 | 186 | 34 | 2 | turn turn go | [13, 11] |
| `167fc986-f0ca-4526-81ec-bd58d0c87c37` | 1 | 190 | 45 | 3 | turn turn go | [9, 9] |
| `b6485e0e-cc47-421a-ad45-e4b0578ebe89` | 2 | 114 | 69 | 1 | aim fire | [10, 12] |
| `ee7b7fac-917b-4cf9-9d38-ef4a8496412e` | 2 | 206 | 19 | 1 | turn turn go | [10, 11] |
| `6e0ba138-3677-4d9d-8f6a-c54d17a8bdfa` | 2 | 76 | 78 | 2 | turn go | [10, 10] |
| `c98de97d-e621-4081-a120-091b14ace453` | 2 | 168 | 13 | 2 | fire | [9, 9] |
| `f05a6c0f-c854-47d2-a474-5a56876c2f22` | 4 | 114 | 93 | 4 | turn go | [11, 13] |
| `7c09de35-8bfd-4db6-afe0-ec2f24049d51` | 2 | 318 | 9 | 5 | turn go | [10, 9] |
| `eae5d69f-908d-4a89-a982-b23106bafec7` | 4 | 206 | 20 | 2 | turn go | [12, 12] |
| `daa0c36d-3655-4d62-9dc9-224a9d40fa82` | 1 | 173 | 28 | 3 | go | [11, 12] |
| `1fed9b27-b9d1-42f9-8178-686504179e49` | 4 | 132 | 61 | 1 | fire | [10, 13] |
| `931e6f95-fe1d-41b4-8d78-970ff5e085f1` | 4 | 167 | 45 | 1 | turn go | [11, 9] |
| `7bede518-4f82-4c94-9853-ca4b7d15dd17` | 3 | 185 | 5 | 1 | fire | [9, 12] |
| `81424a6f-c123-4fd4-a1ca-0aaf1f4f9e2d` | 4 | 90 | 93 | 1 | fire | [6, 10] |
| `bbacef51-5140-40a5-9cc9-1a7f39771e72` | 4 | 223 | 9 | 1 | fire | [10, 12] |
| `e0c0f964-0639-457e-85bf-eeaf018b894a` | 3 | 227 | 18 | 1 | aim fire | [10, 8] |

## What this is

sc1's `lowRetreatHp` is 0, so the v7 ring-exit is off. The same death state has now shown up in the 20:31 window (9/48) and in this window (32/137), with the shield on cooldown every time. It is more common in last place than in first, and it also occurs in wins. Opponent rating is higher in this window than in the v7 block, which is why mean place can move while the adjusted rating stays level with v7. The death state is our seat at 1 hp, near the center, with stars still at 0 and the shield down.

A cooldown ring-exit, or a refusal to step into the center while naked at hp 1, remains a candidate to measure offline against sc1 before any TEST post. This cycle did not run that measurement, and it did not retune a threshold on these 137 matches. The parked sc2 DESIGN #1 failed its own early-naked bar offline; that failure is not a live result, and DESIGN #2 was not started. Weight-space search is out of scope. Speech on these exports is the greeting `sc1` only. Raw exports were hashed into the match rows and were not committed.
