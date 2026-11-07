# sc1 fresh window (candidate note, 2026-11-07 20:31 HKT)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted.

The keep decision is in `2026-11-07_20hkt_keep.json`. Decision-row faults are 0 and outcome faults are 0 on the 48 hashed matches inside the rate window, and on the two hashed matches after that window. This is not a correctness emergency. The 16:24 HKT weak-round note is the same candidate. It is still not a measured fix.

## Place in the fresh window

The fresh window is succeeded rated MAIN jobs created at or after `2026-11-07T08:20:28.538592Z` and before `2026-11-07T12:20:20.850712Z`. That is 48 matches, ordinals 329–376 in `2026-11-07_20hkt_sc1_matches.jsonl`. `final` is the last recorded `me` on our training export. Tick is the last alive decision, the same field the 16:24 ledger stored. The died-event tick is recorded beside it and did not change the early-naked-center count on these 48.

| Place | n | Mean stars | Mean kills | Mean deaths | Mean lives left | Mean score | Early naked center | Mean first-death tick | Mean stars at first death | Mean rejected | Deaths at hp 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 12 | 9.833 | 3.583 | 1.833 | 1.167 | 32.75 | 0 | 399.5 | 2.917 | 16.333 | 20/22 |
| 2 | 9 | 6.444 | 2.222 | 2 | 1 | 21.556 | 2 | 304 | 2 | 11.111 | 18/18 |
| 3 | 14 | 4.143 | 2 | 2 | 1 | 16.286 | 3 | 361 | 1.214 | 11.643 | 26/28 |
| 4 | 13 | 2.231 | 0.538 | 1.923 | 1.077 | 8.231 | 4 | 242.538 | 0.692 | 10.231 | 24/25 |

An early naked center death is a first death whose last-alive tick is before 400, at hp 1, `shieldHp` 0, stars still 0, and Chebyshev distance at most 4 from cell `[10, 10]`. There are 9 of these in the 48. `skillCd` at the death is never 0 (minimum 2, maximum 100, mean 48.333), and the shield effect is down on all 9. The cast rule in sc1 requires `skillCd === 0`, so it could not have fired on these deaths. Place 1 has none of them. Wins also die at hp 1 (20/22 deaths). Last place is still the short star line (mean stars 2.231 on n=13) against wins (mean stars 9.833 on n=12). Mean rejected commands are higher on place 1 (16.333) than on place 4 (10.231). One of the nine, `47e21603`, had no rival cell on the last alive observation.

Mean opponent rating on this cycle's board is 2389.35 in the fresh window and 1970.33 in the v7 block of 50. The higher place number in the fresh window (2.583 against v7's 2.38) is the mix the rating adjustment is for. The fresh point rating is still 2280 against v7's 2130.

## The 9 early deaths

| Job | Place | Tick | skillCd | Nearest rival | Commands | Cell |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `9747b661-81f7-4d8e-8952-fc111315ceee` | 4 | 164 | 17 | 1 | fire | [9, 9] |
| `47e21603-5eef-4ce2-a6bb-0c2da7e188f9` | 2 | 108 | 50 | none | turn go | [10, 7] |
| `bed5eab4-95b9-4ee8-8729-90ed1d36ebbf` | 3 | 226 | 100 | 1 | turn go | [11, 7] |
| `c83df53c-0336-4901-9374-2d4405e2e16d` | 2 | 115 | 77 | 1 | turn go | [11, 11] |
| `6397fe0e-8ffa-47ac-abf8-8c81f5e2f0b0` | 4 | 147 | 35 | 3 | turn go | [12, 9] |
| `dba7dc19-ec5e-4d44-9e9d-d1940139b4d3` | 3 | 269 | 62 | 2 | turn turn go | [12, 10] |
| `3dbb0359-ac10-48fd-8d0c-073ba5b68bc3` | 4 | 110 | 70 | 1 | turn go | [7, 9] |
| `2e846a18-ecc8-4250-ad9e-21d366b13e75` | 4 | 184 | 2 | 1 | fire | [9, 12] |
| `64690ae9-856a-4950-8cfc-e15bde86da27` | 3 | 163 | 22 | 2 | turn go | [10, 12] |

## What this is

sc1's `lowRetreatHp` is 0, so the v7 ring-exit is off. A cooldown ring-exit, or a refusal to step into the center while naked at hp 1, is still a candidate to measure offline against sc1 before any TEST post. This cycle did not run that measurement, and it did not retune a threshold on these 48 matches. Weight-space search is out of scope. Speech on these exports is the greeting `sc1` only. Raw exports were hashed into the match rows and were not committed.
