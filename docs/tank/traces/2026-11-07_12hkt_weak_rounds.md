# sc1 later matches (candidate note, 2026-11-07 12:40 HKT)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted.

The keep decision is in `2026-11-07_12hkt_keep.json`. Decision-row faults are 0 and outcome faults are 0 on all 283 hashed sc1 matches, so this is not a correctness emergency. The 20:32 HKT weak-round note is a candidate. The same pattern is still visible after that first block. It is still not a measured fix.

## Place after the first 50

The rate window after `5f5aaa58` (`2026-11-06T09:10:09Z`) and before the frozen scale cutoff is 224 matches. `final` is the last recorded `me` on our training export. Stars, kills, and deaths come from the exports. Opponent ratings for the rate sit on the match rows, from the board frozen at `2026-11-07T03:55:13Z`.

| Place | n | Mean stars | Mean kills | Mean deaths | Mean lives left | Mean score | Early naked center | Mean first-death tick | Mean stars at first death |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 56 | 8.161 | 3.482 | 1.696 | 1.304 | 29.375 | 8 | 373.5 | 2.491 |
| 2 | 60 | 6.183 | 2.417 | 1.917 | 1.083 | 21.783 | 12 | 341.7 | 1.583 |
| 3 | 58 | 4.052 | 1.879 | 1.914 | 1.086 | 15.914 | 17 | 291.1 | 1.293 |
| 4 | 50 | 2.280 | 1.360 | 1.980 | 1.020 | 10.680 | 19 | 259.4 | 0.900 |

An early naked center death is a first death before tick 400, at hp 1, `shieldHp` 0, stars still 0, and Chebyshev distance at most 4 from cell `[10, 10]`. Last place still dies earlier, with fewer stars already banked. Wins in this same block also die at 1 hp near the center: 90 of 95 deaths at hp 1, and 86 of 95 within Chebyshev 4. The parser reproduces the 20:32 first-50 table (place 1 mean stars 7.214, place 4 mean stars 1.750), so this is the same definition.

Mean `rejected` events go the other way: 13.518 on place 1 and 9.420 on place 4. Last place is not a burst of rejected commands.

## What this is

sc1’s `lowRetreatHp` is 0, so the v7 ring-exit is off. The losses that finish last are still short on stars and kills, and a larger share of them open with a naked 1 hp death near center before a star chain starts. That was already true in the first 50. Opponent ratings on the frozen board are also higher after that block (mean opponent 2167.01 in the first 50, 2334.84 on the next 224), which is the mix the tier-adjusted rating is for. A ring-exit remains a candidate to measure offline. It is not a measured fix, and it is not a reason to replace the kept tip from this cycle.

Speech on these exports is the greeting `sc1` only, so the traces do not name the rule that fired. Raw exports were hashed into `2026-11-07_12hkt_sc1_matches.jsonl` and were not committed.
