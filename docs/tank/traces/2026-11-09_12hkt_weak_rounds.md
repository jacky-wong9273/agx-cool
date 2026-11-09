# sc1 fresh window (candidate note, 2026-11-09 12:46 HKT)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted.

The keep decision is in `2026-11-09_12hkt_keep.json`. Decision-row faults are 0 and outcome faults are 0 on the 48 hashed matches in the rate window, and on the five succeeded matches hashed after the freeze. The early 1 hp center death with the shield down is the same candidate as the 08:46 HKT note. It is still unfixed. The offline sc2 through sc38 results, and the Claude audit of those results, are separate from this live window. This cycle does not restart those lines and does not open a design. PR #174, merged while this docs cycle was open, archives the sc35 confirmatory PASS on stream `73_000_000` and the TEST version 4 receipt. This cycle did not merge that PR, did not tip MAIN, and does not treat that offline pass as a live MAIN rating.

## Place in the fresh window

The fresh window is succeeded rated MAIN jobs created at or after `2026-11-09T00:15:07.631376Z` and before `2026-11-09T04:15:06.858145Z`. That is 48 matches, ordinals 804–851 in `2026-11-09_12hkt_sc1_matches.jsonl`. A trailing four-hour subset was not substituted for it. `final` is the last recorded `me` on our training export. Tick is the last alive decision.

| Place | n | Mean stars | Mean kills | Mean deaths | Mean lives left | Mean score | Early naked center | Mean first-death tick | Mean stars at first death | Mean rejected | Deaths at hp 1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 12 | 7.083 | 3.500 | 1.500 | 1.500 | 27.667 | 0 | 373.273 | 2.364 | 13.333 | 18/18 |
| 2 | 12 | 4.917 | 2.917 | 1.917 | 1.083 | 20.750 | 1 | 338.417 | 1.667 | 11.333 | 23/23 |
| 3 | 13 | 4.308 | 1.769 | 1.923 | 1.077 | 16.077 | 3 | 255.923 | 1.308 | 12.154 | 24/25 |
| 4 | 11 | 2.091 | 1.182 | 2.000 | 1.000 | 9.727 | 5 | 236.545 | 0.727 | 8.727 | 21/22 |

An early naked center death is a first death whose last-alive tick is before 400, at hp 1, `shieldHp` 0, stars still 0, and Chebyshev distance at most 4 from cell `[10, 10]`. There are 9 of these in the 48. Place 4 holds 5. Place 3 holds 3. Place 2 holds 1. Place 1 holds 0. `skillCd` on the 9 runs from 18 to 96 (sum 541, mean 60.111) and is never 0. The shield effect map is empty on all 9, and `shieldHp` is 0. The cast rule in sc1 requires `skillCd === 0`, so it could not have fired on these 9.

Place 4 is the short star line (mean stars 2.091 on n=11) and dies earlier (mean first-death tick 236.545) than wins (mean stars 7.083 on n=12). Wins' mean first-death tick, on the 11 place-1 matches that died, is 373.273. Wins also die at hp 1 (18/18 deaths on place 1). One place-1 match never died: `1e59f8c9` finished with 13 stars, 2 kills, and score 38.

The same shield-cooldown center death also shows up after a star has already been collected. Of the first deaths before tick 400 that are hp 1, `shieldHp` 0, `skillCd` greater than 0, and within Chebyshev 4 of `[10, 10]`, 23 already have at least one star. `skillCd` on those 23 runs from 2 to 88 (sum 1164) and is never 0. Place 1 holds 8, place 3 holds 6, place 2 holds 5, and place 4 holds 4.

Four other first deaths before tick 400 are outside that exact cell:

- `fa7653d5` (place 2, tick 302, hp 1, stars 1, `skillCd` 14, cell `[5, 6]`, Chebyshev 5, commands `turn go`).
- `8d264b20` (place 3, tick 313, hp 1, stars 2, `skillCd` 33, cell `[5, 3]`, Chebyshev 7, commands `turn go`, no rival in the observation).
- `d865b62f` (place 3, tick 241, hp 1, stars 1, `skillCd` 0, cell `[15, 13]`, Chebyshev 5, commands `turn go`, no rival in the observation).
- `764acde1` (place 2, tick 154, hp 1, stars 1, `skillCd` 42, cell `[10, 5]`, Chebyshev 5, commands `turn go`, no rival in the observation).

`d865b62f` is the one early first death in this window with `skillCd` 0. It already holds a star, it is one cell outside the center cutoff, and the recorded command is `turn go`. That is one match. It is not a new controller candidate and this cycle does not retune on it.

Two matches have a death that is not at hp 1. Both of those are the second death. `3a2380f0` (place 4) first dies at tick 400, which the before-400 rule leaves outside the early counts, at hp 1 with one star, `skillCd` 43, and Chebyshev 1; its second death is tick 517, hp 2, `skillCd` 62, cell `[9, 11]`. `320faf01` (place 3) is inside the starred 23 at tick 220; its second death is tick 414, hp 2, `skillCd` 26, cell `[10, 10]`. Those two hp-2 deaths are why place 3 is 24/25 and place 4 is 21/22.

Mean opponent rating on this cycle's frozen board is 2332.76 in the fresh window (144 rated opponents) and 1952.86 in the v7 block (150 rated opponents). The fresh mean place is 2.479 (119/48) against v7's 2.38. On the refit the fresh point rating is 2360 and refit v7 is 2090. The raw place is a little worse than v7's while the field on this board is stronger, and the adjusted rating still sits above refit v7. The platform rank moved from 133 at the prior cycle's final read to 135 at this cycle's opening read (rating 2348.16 to 2333.85) and stayed 135 at the closing `/me` (rating 2334.31), after five matches that are outside the bootstrap. That dip is a real signal. The rollback statistic is the isolated bound.

The largest gap inside the 48 is 322.403 seconds, between `deb43436` and `b39bbfe0`. That is the ordinary five-minute cadence. No opponent rating is missing on the frozen board. No fresh match faces `baseline`, `test1`, `test2`, or `Kenny && DSH`.

## The 9 early deaths

| Job | Place | Tick | skillCd | Nearest rival | Commands | Cell |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `fa342c73-5514-45a8-96f8-87c4e0a04a7e` | 3 | 214 | 31 | 1 | turn turn go | [9, 11] |
| `ecea5dea-1202-44f5-83c1-cd4c81713c73` | 4 | 123 | 41 | 2 | aim fire | [12, 11] |
| `b7bf1194-c393-405f-ac86-9a7a239b31d6` | 4 | 209 | 89 | 2 | turn go | [10, 11] |
| `a66150a0-20e6-44ad-9bb1-cae36e867073` | 3 | 233 | 96 | 1 | turn go | [11, 8] |
| `4ac46836-9b43-4918-9281-95bcead55c63` | 3 | 179 | 52 | 1 | turn go | [10, 10] |
| `3ef2867a-7d78-4079-a154-049bb6177ef1` | 2 | 133 | 48 | 1 | fire | [11, 9] |
| `e44c97b8-e4b1-48fe-bce1-1d205f8a7390` | 4 | 158 | 85 | 1 | turn go | [11, 10] |
| `8e718184-24ce-4a8f-a9ba-fc0a42ab55b8` | 4 | 109 | 81 | 2 | turn turn go | [12, 9] |
| `e54385d3-a1f4-4ebf-be5c-e9097b6b1972` | 4 | 208 | 18 | 2 | turn go | [10, 10] |

Commands on these 9 are `turn go` (5), `turn turn go` (2), `aim fire` (1), and `fire` (1). Nearest rival is 1 on 5 of them and 2 on 4 of them.

## After the freeze

Five succeeded matches after the rate freeze are outside the 9/48 count. None is a strict early naked center death.

- `13ea83e8` place 2, never died, 6 stars, 1 kill, score 21.
- `b14a2ee1` place 3, tick 972, stars 5, `skillCd` 55, Chebyshev 1, hp 1, shieldHp 0.
- `c31d68bb` place 1, tick 560, stars 4, `skillCd` 6, Chebyshev 2, hp 1, shieldHp 0.
- `3618c16a` place 3, tick 209, stars 3, `skillCd` 81, Chebyshev 4, hp 1, shieldHp 0, commands `fire`. This is the starred center form.
- `e928204b` place 4, tick 129, stars 0, `skillCd` 54, Chebyshev 5, hp 1, shieldHp 0, commands `turn go`. This is the strict shape one cell outside the cutoff.

Their places are 2, 3, 1, 3, and 4. They are hashed and they are not in the bootstrap.

## What this is

sc1's `lowRetreatHp` is 0, so the v7 ring-exit is off. The same death state has now shown up in the earlier windows recorded in the 08:46 note, and in this window as 9/48 strict rows, all with the shield on cooldown. Place 4 holds 5 of the 9. The same cooldown center death with a star already in hand is 23 more first deaths, and place 1 holds 8 of those 23. Opponent rating is higher in this window than in the v7 block. The adjusted rating is still above refit v7, and the window has 48 jobs, short of 50. The death state is our seat at 1 hp, near the center, with the shield down.

The offline stack that already failed this family is recorded in the 08:46 keep (cast sc2 #131 and sc3 #134, terrain sc4 #133 and sc5 #136, sc6–sc36 #139–#170, sc37 #171, sc38 #172). The Claude Opus 5.5 xhigh audit `bc-e7ae06ef` (last tool completion `2026-11-09T01:58:49Z`) reads most of those FAILs as improvement not established, and reads sc4, sc8, and sc21 as harmful at the tested settings after a Bonferroni correction, with sc6, sc20, sc25, and sc26 harmful only nominally. It calls the sc35 early-naked 121-versus-120 rejection invalid and does not certify a place pass on the reused `65_000_000` stream. PR #174 records that confirmatory pass (place upper bound −0.0011883291671794458, faults 0, 468/6400 rows differ) and posts the same bytes to TEST as version 4. MAIN stays sc1. The aimed-line follow-on is documented and was not started here. Those PRs stay open. They were not tipped and they were not re-run here. This live window reconfirms the death. It does not support a new non-weight controller revision, so none is opened and none is tipped. This cycle did not retune a threshold on these 48 matches. Weight-space search is out of scope. Speech on these exports is the greeting `sc1` only. Raw exports were hashed into the match rows and were not committed. Replay bodies were not stored. Each job record says `replay_state` `available`, and the replay URL is on the match row.
