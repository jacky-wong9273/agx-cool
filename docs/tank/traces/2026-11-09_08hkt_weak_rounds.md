# sc1 fresh window (candidate note, 2026-11-09 08:46 HKT)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted.

The keep decision is in `2026-11-09_08hkt_keep.json`. Decision-row faults are 0 and outcome faults are 0 on the 42 hashed matches in the rate window, and on the six succeeded matches hashed after the freeze. This is not a correctness emergency. The early 1 hp center death with the shield down is the same candidate as the 04:47 HKT note. It is still not a measured fix. The offline sc2 through sc36 results, and the sc37 and sc38 FAIL PRs that opened while this cycle ran, are not evidence about this live window. This cycle does not restart those lines and does not open a design.

## Place in the fresh window

The fresh window is succeeded rated MAIN jobs created at or after `2026-11-08T20:45:10.597256Z` and before `2026-11-09T00:15:07.631376Z`. That is 42 matches, ordinals 762–803 in `2026-11-09_08hkt_sc1_matches.jsonl`. A trailing four-hour subset was not substituted for it. `final` is the last recorded `me` on our training export. Tick is the last alive decision.

| Place | n | Mean stars | Mean kills | Mean deaths | Mean lives left | Mean score | Early naked center | Mean first-death tick | Mean stars at first death | Mean rejected | Deaths at hp 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 9 | 7.000 | 3.222 | 1.333 | 1.667 | 27.000 | 1 | 511.286 | 2.857 | 12.333 | 12/12 |
| 2 | 8 | 5.625 | 2.500 | 1.750 | 1.250 | 21.250 | 0 | 373.750 | 2.500 | 14.750 | 14/14 |
| 3 | 14 | 4.857 | 1.357 | 1.929 | 1.071 | 15.929 | 1 | 338.071 | 1.714 | 9.857 | 27/27 |
| 4 | 11 | 2.091 | 1.273 | 2.000 | 1.000 | 10.000 | 8 | 175.364 | 0.273 | 11.818 | 21/22 |

An early naked center death is a first death whose last-alive tick is before 400, at hp 1, `shieldHp` 0, stars still 0, and Chebyshev distance at most 4 from cell `[10, 10]`. There are 10 of these in the 42. Place 4 holds 8. Place 1 holds 1. Place 3 holds 1. Place 2 holds 0. `skillCd` is 0 on one of the 10 (`975abbac`, place 4, tick 239, commands `fire`). The other 9 have `skillCd` from 18 to 107 (sum 563, which is also the sum of all 10). The shield effect map is empty on all 10, and `shieldHp` is 0. The cast rule in sc1 requires `skillCd === 0`, so it could not have fired on the 9. On `975abbac` the shield became ready on the last alive tick and the recorded command is `fire`; the died event is on the next observation at tick 270, together with `hit_taken`. The three decisions before that tick had `skillCd` 7, 3, and 1. That is one match. It is not a new controller candidate and this cycle does not retune on it.

Place 4 is the short star line (mean stars 2.091 on n=11) and dies earlier (mean first-death tick 175.364) than wins (mean stars 7.000 on n=9). Wins' mean first-death tick, on the 7 place-1 matches that died, is 511.286. Wins also die at hp 1 (12/12 deaths on place 1). Two place-1 matches never died: `2df69590` finished with 5 stars, 4 kills, and score 28, and `06ff35b4` finished with 8 stars, 3 kills, and score 31.

The same shield-cooldown center death also shows up after a star has already been collected. Of the first deaths before tick 400 that are hp 1, `shieldHp` 0, `skillCd` greater than 0, and within Chebyshev 4 of `[10, 10]`, 13 already have at least one star. `skillCd` on those 13 is never 0 (minimum 3, maximum 81, sum 571). Place 3 holds 7, place 2 holds 3, place 4 holds 2, and place 1 holds 1.

Five other first deaths before tick 400 are not that exact cell:

- `cca8da67` (place 1, tick 320, hp 1, stars 1, `skillCd` 7, cell `[18, 14]`, Chebyshev 8, commands `turn go`).
- `5d6b7567` (place 3, tick 201, hp 1, stars 1, `skillCd` 20, cell `[8, 5]`, Chebyshev 5, commands `turn go`).
- `924b2ae7` (place 4, tick 241, hp 1, stars 1, `skillCd` 85, cell `[16, 11]`, Chebyshev 6, commands `go`).
- `f266c1ce` (place 2, tick 246, hp 1, stars 2, `skillCd` 86, cell `[5, 7]`, Chebyshev 5, commands `go`).
- `f0b8154c` (place 3, tick 318, hp 1, stars 0, `skillCd` 16, cell `[15, 3]`, Chebyshev 7, commands `aim fire`).

None of those five is inside the strict count. `f0b8154c` is the strict shape one Chebyshev step outside the cutoff, still at stars 0 with the shield down. `cca8da67`, `5d6b7567`, `924b2ae7`, and `f266c1ce` are the same hp-1 cooldown death farther from the center, already holding a star. No fresh first death in this window has the shield already up.

Mean opponent rating on this cycle's frozen board is 2392.00 in the fresh window (126 rated opponents) and 1957.18 in the v7 block (150 rated opponents). The fresh mean place is 2.643 (111/42) against v7's 2.38. On the refit the fresh point rating is 2220 and refit v7 is 2100. The raw place is worse than v7's while the field on this board is stronger, and the adjusted rating still sits above refit v7. The platform rank moved from 132 at the prior cycle's final read to 136 at this cycle's opening read (rating 2363.32 to 2330.02) and then to 133 at the closing read (rating 2348.16), after six matches that are outside the bootstrap. That dip and the partial recovery are a real signal. They are not the rollback statistic.

The largest gap inside the 42 is 323.446 seconds, between `395ab0ec` and `3a685854`. That is the ordinary five-minute cadence. No opponent rating is missing on the frozen board. No fresh match faces `baseline`, `test1`, `test2`, or `Kenny && DSH`.

## The 10 early deaths

| Job | Place | Tick | skillCd | Nearest rival | Commands | Cell |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `e2368829-3fbb-4ca9-bfc6-359d2f236058` | 4 | 128 | 62 | 1 | aim fire | [10, 11] |
| `7c4b9139-3211-4afd-b67b-2fa2cd79cfc8` | 3 | 167 | 107 | 1 | turn turn go | [9, 10] |
| `975abbac-4574-408f-818c-6155f17b8974` | 4 | 239 | 0 | 1 | fire | [11, 8] |
| `ce2e0b81-a2e2-41ec-803b-fe1ee9dca9bb` | 4 | 166 | 18 | 2 | fire | [11, 8] |
| `cad4308a-8589-4402-87d4-e9969835128f` | 4 | 118 | 60 | 1 | turn go | [10, 11] |
| `7dce70eb-bd1b-4d39-9edc-dca0a7358e6f` | 4 | 187 | 51 | 2 | go | [14, 9] |
| `8012b975-a890-4c08-95df-71f12aa7946b` | 1 | 376 | 46 | 2 | go | [9, 10] |
| `e24b1700-d7da-4dfa-af3a-74773005c902` | 4 | 144 | 81 | 4 | wait wait | [13, 13] |
| `fdd48ed5-dfd3-41ef-aa89-47f89f557ce2` | 4 | 208 | 79 | 3 | turn turn go | [6, 11] |
| `ec3ab93c-426e-4c7c-9778-b09d1e63fe41` | 4 | 167 | 59 | 2 | turn go | [9, 10] |

Commands on these 10 are `turn turn go` (2), `fire` (2), `turn go` (2), `go` (2), `aim fire` (1), and `wait wait` (1). Nearest rival is 1 on 4 of them and 2 on 4 of them.

## After the freeze

Six succeeded matches after the rate freeze are outside the 10/42 count. None is the strict early naked center death. All six are hp 1 with the shield down:

- `d80f9b90` place 2, tick 187, stars 1, `skillCd` 38, Chebyshev 2, hp 1, shieldHp 0.
- `fa7653d5` place 2, tick 302, stars 1, `skillCd` 14, Chebyshev 5, hp 1, shieldHp 0.
- `015dd625` place 3, tick 123, stars 1, `skillCd` 54, Chebyshev 3, hp 1, shieldHp 0.
- `393ec764` place 2, tick 194, stars 1, `skillCd` 50, Chebyshev 4, hp 1, shieldHp 0.
- `8d264b20` place 3, tick 313, stars 2, `skillCd` 33, Chebyshev 7, hp 1, shieldHp 0.
- `76e8663f` place 2, tick 341, stars 3, `skillCd` 12, Chebyshev 1, hp 1, shieldHp 0.

`d80f9b90`, `015dd625`, `393ec764`, and `76e8663f` are the starred center form (Chebyshev at most 4, at least one star, `skillCd` above 0). `fa7653d5` is one cell outside the cutoff. `8d264b20` is farther out with 2 stars. Their places are 2, 2, 3, 2, 3, and 2. They are hashed and they are not in the bootstrap.

## What this is

sc1's `lowRetreatHp` is 0, so the v7 ring-exit is off. The same death state has now shown up in the earlier windows recorded in the 04:47 note, and in this window as 10/42 strict rows, with the shield on cooldown on 9 of them and ready-but-firing on 1. Place 4 holds 8 of the 10. The same cooldown center death with a star already in hand is 13 more first deaths. Opponent rating is higher in this window than in the v7 block. The adjusted rating is still above refit v7, and the window has 42 jobs, short of 50. The death state is our seat at 1 hp, near the center, with the shield down.

The offline stack that already failed this family is recorded in the 04:47 keep (cast sc2 #131 and sc3 #134, terrain sc4 #133 and sc5 #136, sc6–sc19 #139–#152) and in this cycle's keep for sc20–sc36. sc37 #171 and sc38 #172 opened while this cycle ran and both FAIL offline. Those PRs stay open. They were not tipped and they were not re-run here. This live window reconfirms the death. It does not support a new non-weight controller revision, so none is opened and none is tipped. This cycle did not retune a threshold on these 42 matches. Weight-space search is out of scope. Speech on these exports is the greeting `sc1` only. Raw exports were hashed into the match rows and were not committed. Replay bodies were not stored. Each job record says `replay_state` `available`, and the replay URL is on the match row.
