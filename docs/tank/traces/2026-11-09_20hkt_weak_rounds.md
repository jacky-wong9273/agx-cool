# sc1 fresh window (candidate note, 2026-11-09 20:00 HKT)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted.

The keep decision is in `2026-11-09_20hkt_keep.json`. Decision-row faults are 0 and outcome faults are 0 on the 50 hashed matches in the rate window, and on the nine succeeded matches hashed after the freeze. The early 1 hp center death with the shield down is the same candidate as the 16:45 HKT note. It is still unfixed. The offline sc2 through sc40 results are stopped. sc40 is archived on main by PR #179 as NO-GO_HARM. sc35 is on TEST as version 4, and the locked live gate this cycle passes G0–G3. That pass is MAIN-eligible and is not a live improvement. This cycle does not tip MAIN. The in-flight sc41 dig is a separate lane and is not scored here.

## Place in the fresh window

The fresh window is succeeded rated MAIN jobs created at or after `2026-11-09T08:15:10.921949Z` and before `2026-11-09T12:25:07.696761Z`. That is 50 matches, ordinals 900–949 in `2026-11-09_20hkt_sc1_matches.jsonl`. `final` is the last recorded `me` on our training export. Tick is the last alive decision.

| Place | n | Mean stars | Mean kills | Mean deaths | Mean lives left | Mean score | Early naked center | Mean first-death tick | Mean stars at first death | Mean rejected | Deaths at hp 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 12 | 8.250 | 2.833 | 1.583 | 1.417 | 27.833 | 0 | 440.917 | 3.000 | 12.000 | 18/19 |
| 2 | 13 | 6.077 | 3.154 | 1.846 | 1.154 | 23.923 | 4 | 322.692 | 1.538 | 15.462 | 23/24 |
| 3 | 13 | 4.077 | 1.769 | 2.000 | 1.000 | 15.462 | 4 | 241.615 | 1.000 | 13.538 | 22/26 |
| 4 | 12 | 2.250 | 1.250 | 2.000 | 1.000 | 10.250 | 3 | 210.833 | 1.000 | 8.000 | 23/24 |

An early naked center death is a first death whose last-alive tick is before 400, at hp 1, `shieldHp` 0, stars still 0, and Chebyshev distance at most 4 from cell `[10, 10]`. There are 11 of these in the 50. Place 2 holds 4. Place 3 holds 4. Place 4 holds 3. Place 1 holds 0. `skillCd` on the 11 runs from 18 to 91 (sum 543, mean 49.364) and is never 0. The shield effect map is empty on all 11, and `shieldHp` is 0. The cast rule in sc1 requires `skillCd === 0`, so it could not have fired on these 11.

Place 4 is the short star line (mean stars 2.250 on n=12) and dies earlier (mean first-death tick 210.833) than wins (mean stars 8.250 on n=12, mean first-death tick 440.917 on all 12). Wins also die at hp 1 on 18 of 19 deaths. Every match in the 50 has a first death.

The same shield-cooldown center death also shows up after a star has already been collected. Of the first deaths before tick 400 that are hp 1, `shieldHp` 0, `skillCd` greater than 0, and within Chebyshev 4 of `[10, 10]`, 21 already have at least one star. `skillCd` on those 21 runs from 4 to 108 (sum 1075, mean 51.190) and is never 0. The shield effect map is empty on all 21. Place 1 holds 6, place 2 holds 3, place 3 holds 6, and place 4 holds 6.

Six other first deaths before tick 400 are neither the strict naked cell nor the starred cooldown cell:

- `fee9c3ae` (place 4, tick 244, hp 1, stars 2, `skillCd` 53, shieldHp 0, effects {}, cell `[17, 13]`, Chebyshev 7, commands `go`).
- `cc315857` (place 2, tick 265, hp 1, stars 1, `skillCd` 77, shieldHp 0, effects {}, cell `[11, 4]`, Chebyshev 6, commands `turn go`).
- `2dc17110` (place 4, tick 126, hp 2, stars 1, `skillCd` 66, shieldHp 0, effects {}, cell `[14, 9]`, Chebyshev 4, commands `turn go`).
- `7ef08ae1` (place 1, tick 280, hp 1, stars 2, `skillCd` 113, shieldHp 1, effects {"shield": 23}, cell `[11, 8]`, Chebyshev 2, commands `turn go`).
- `59d536a2` (place 3, tick 185, hp 1, stars 2, `skillCd` 25, shieldHp 0, effects {}, cell `[15, 9]`, Chebyshev 5, commands `turn turn go`).
- `45a053e9` (place 3, tick 216, hp 1, stars 1, `skillCd` 91, shieldHp 2, effects {"shield": 1}, cell `[7, 10]`, Chebyshev 3, commands `turn turn go`).

No early first death in this window has `skillCd` 0. Deaths that are not at hp 1 are why place 1 is 18/19, place 2 is 23/24, place 3 is 22/26, and place 4 is 23/24.

Mean opponent rating on this cycle's frozen board is 2336.77 in the fresh window (150 rated opponents) and 1951.50 in the v7 block (150 rated opponents). The fresh mean place is 2.500 (125/50) against v7's 2.38. On the refit the fresh point rating is 2340 and refit v7 is 2090. The raw place is a little worse than v7's while the field on this board is stronger, and the adjusted rating still sits above refit v7. The platform rank was 134 at the opening read (rating 2340.11) and 138 at the closing `/me` (rating 2327.91). That platform move is not the rollback statistic. The place-4 short-star line, and the 11 strict cooldown deaths, are the match-level signal.

The largest gap inside the 50 is 327.416 seconds, between `11493026` and `1c4ad261`. That is the ordinary five-minute cadence. No opponent rating is missing on the frozen board. Two fresh matches face the duplicate name `test2`: `707d3e22` (place 1) and `ca3d667a` (place 2). Dropping duplicate-name matches leaves the fresh point at 2300 (n=48) against v7 at 2060 (n=44), and the (v7 − fresh) bound stays below zero.

## The 11 early deaths

| Job | Place | Tick | skillCd | Nearest rival | Commands | Cell |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `2d548224-8194-4ac2-98a7-4dabc3a7508a` | 3 | 170 | 61 | 3 | turn go | [11, 7] |
| `878db066-52b2-4ac7-a3cc-d1216a597d09` | 3 | 137 | 91 | 1 | turn turn go | [9, 11] |
| `8b2552e6-2ff1-4d22-a199-c58559010559` | 3 | 158 | 26 | 1 | turn go | [9, 9] |
| `824888a6-42e8-49d4-aaa8-798d267c82ef` | 2 | 162 | 27 | 1 | aim fire | [9, 10] |
| `11493026-0aa2-4029-b9a3-4210b8fd18b6` | 4 | 114 | 79 | 2 | go | [12, 8] |
| `67d76eef-600c-49bb-9f40-c4e075f47635` | 4 | 255 | 74 | 1 | aim fire | [11, 9] |
| `6ea6d6a9-f91c-4fe0-b70e-57883a39b71b` | 2 | 109 | 52 | 1 | fire | [11, 11] |
| `98b20428-0f92-4363-9572-9fac94adb3a6` | 2 | 182 | 18 | 1 | fire | [10, 10] |
| `12b1dcc6-3ec6-4aba-9729-90b57ed0165a` | 2 | 146 | 27 | 3 | turn go | [13, 7] |
| `5fcac6ce-da22-46dc-88ad-9ecc29465e9d` | 4 | 191 | 60 | 2 | turn go | [10, 9] |
| `844d2764-37f1-4d4d-805b-013ab6f08c20` | 3 | 163 | 28 | 2 | turn turn go | [12, 11] |

Commands on these 11 are `turn go` (4), `turn turn go` (2), `aim fire` (2), `fire` (2), `go` (1). Nearest rival is 1 on 6, 2 on 3, and 3 on 2.

## After the freeze

Nine succeeded matches after the rate freeze are outside the 11/50 count.

- `c136625b` place 3, tick 215, stars 0, `skillCd` 94, Chebyshev 1, hp 1, shieldHp 0, cell [10, 9], commands `go`. strict early naked center death. Final stars 5, score 18.
- `5d6a2679` place 2, tick 229, stars 3, `skillCd` 95, Chebyshev 0, hp 1, shieldHp 0, cell [10, 10], commands `go`. starred center cooldown first death. Final stars 7, score 27.
- `aa40120e` place 2, tick 143, stars 0, `skillCd` 51, Chebyshev 1, hp 1, shieldHp 0, cell [11, 10], commands `turn go`. strict early naked center death. Final stars 4, score 19.
- `a94cd573` place 4, tick 169, stars 0, `skillCd` 10, Chebyshev 2, hp 1, shieldHp 0, cell [10, 8], commands `fire`. strict early naked center death. Final stars 1, score 7.
- `bf59cd55` place 4, tick 118, stars 0, `skillCd` 110, Chebyshev 1, hp 1, shieldHp 0, cell [11, 11], commands `go`. strict early naked center death. Final stars 4, score 10.
- `66eed12f` place 4, tick 128, stars 0, `skillCd` 52, Chebyshev 6, hp 1, shieldHp 0, cell [14, 4], commands `turn go`. not the strict early-naked cell. Final stars 1, score 4.
- `a4d73d3b` place 2, tick 185, stars 1, `skillCd` 44, Chebyshev 4, hp 1, shieldHp 0, cell [10, 6], commands `turn go`. starred center cooldown first death. Final stars 6, score 17.
- `464572cb` place 3, tick 389, stars 2, `skillCd` 40, Chebyshev 4, hp 1, shieldHp 0, cell [11, 6], commands `turn go`. starred center cooldown first death. Final stars 6, score 23.
- `a0d7fa99` place 2, tick 338, stars 2, `skillCd` 116, Chebyshev 1, hp 1, shieldHp 2, cell [9, 10], commands `turn go`. shield was up. Final stars 7, score 22.

Their places are 3, 2, 2, 4, 4, 4, 2, 3, 2. Four of the nine are strict early-naked center deaths (`c136625b`, `aa40120e`, `a94cd573`, `bf59cd55`), all with `skillCd` above 0. They are hashed and they are not in the bootstrap.

## TEST version 4, informational

The locked TEST gate is scored in `2026-11-09_20hkt_test_gate.json`. These counts are not a promotion statistic. On the 93 scored TEST jobs, strict early-naked center deaths are 16. `skillCd` on those 16 runs from 7 to 88 (sum 764, mean 47.750) and is never 0. Place 1 holds 9, place 2 holds 5, and place 3 holds 2. Contemporaneous MAIN sc1 has 20 of these deaths in 92 jobs. TEST mean stars are 11.151 and mean place is 1.301 (121/93). TEST opponents on this frozen board average 1467.01. Contemporaneous MAIN opponents average 2320.86. The star gap and the Bradley-Terry point of 3430 are the weak field. The platform TEST cell at the close is rank 225, rating 1866.07.

| Job | Place | Tick | skillCd | Nearest rival | Commands | Cell |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `758cf5a4-86ad-43e3-b8bf-6c1fa3fa236a` | 1 | 192 | 16 | 1 | aim fire | [10, 10] |
| `97c860cf-4847-41f2-8075-c7fb3f69733c` | 1 | 142 | 48 | 3 | aim | [8, 9] |
| `46eb400f-2d30-40ca-8eab-c1f1804a8c91` | 1 | 169 | 16 | 2 | turn go | [10, 8] |
| `60a57100-36cc-4b54-ae96-1e043312c913` | 2 | 129 | 38 | 1 | go | [11, 12] |
| `182424e7-dede-432d-b706-ecbf3b2f5115` | 1 | 149 | 35 | 1 | turn go | [10, 10] |
| `268287ad-8719-43bb-b544-068e77674ba6` | 2 | 121 | 34 | 1 | turn go | [14, 9] |
| `e201621a-2d18-4488-bad6-e1aec8cf4bc3` | 1 | 107 | 85 | none visible | go | [10, 8] |
| `0fa11e75-1629-4b8b-a5e9-77891cea0af8` | 2 | 168 | 62 | 1 | turn turn go | [12, 7] |
| `7abd2a78-eca0-4160-af8a-c3e8457cc96c` | 1 | 125 | 51 | 2 | go | [11, 9] |
| `559835e1-3d45-4604-b69a-679f7d60bee9` | 3 | 225 | 82 | 1 | aim fire | [10, 9] |
| `2ef5dd0e-6c89-416d-b1ec-bb2cf81c8ae0` | 2 | 110 | 73 | 1 | turn go | [8, 8] |
| `f6e13641-f5b8-4dcd-aa9d-a3661ed608ed` | 3 | 297 | 7 | 2 | turn go | [14, 8] |
| `cf17e582-1780-4b77-b59f-da334d6a2d90` | 1 | 135 | 36 | 2 | fire | [10, 11] |
| `f976c6b7-ce13-44cd-9cd8-bdc5e34a7014` | 2 | 169 | 73 | 1 | turn turn go | [12, 9] |
| `a337d672-e6be-4d59-ac7e-4b7f0beefef1` | 1 | 205 | 20 | 1 | turn go | [11, 7] |
| `7f3b8aee-feeb-4338-a788-421da383ff68` | 1 | 228 | 88 | 2 | turn go | [7, 9] |

## What this is

sc1's `lowRetreatHp` is 0, so the v7 ring-exit is off. The same death state has now shown up in the earlier windows and in this window as 11/50 strict rows, all with the shield on cooldown. Place 4 holds 3 of the 11 and still finishes short of stars. The same cooldown center death with a star already in hand is 21 more first deaths. Opponent rating is higher in this window than in the v7 block. The adjusted rating is still above refit v7, and the window has 50 jobs. The (v7 − fresh) bound is below zero on both isolated seeds. The death state is our seat at 1 hp, near the center, with the shield down.

The offline stack that already failed this family stays the open FAIL PRs. sc40 on 75M is archived NO-GO_HARM. sc41, the star-preserving cooldown line exit, is the in-flight dig on the reserved 76M stream. This cycle did not score it, did not contact that agent, and did not open another design. This live window reconfirms the death. It does not by itself support a new non-weight controller revision, so none is opened and none is tipped. TESTv4 passes the locked gate and is MAIN-eligible. Shipping it is PA's exact-tip review, not this cycle. This cycle did not retune a threshold on these 50 matches. Weight-space search is out of scope. Speech on these exports is the greeting `sc1` only. Raw exports were hashed into the match rows and were not committed. Replay bodies were not stored. Each job record in the rate says `replay_state` `available`, and the replay URL is on the match row.
