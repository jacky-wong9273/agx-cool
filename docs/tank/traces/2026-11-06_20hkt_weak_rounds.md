# sc1 first-50 weak rounds (candidate note, 2026-11-06 20:32 HKT)

This note is for the next cycle. It does not change `tank/runscript.js` and it was not posted.

The keep decision is the point rating in `2026-11-06_20hkt_sc1_first50_keep.json` (sc1 3200, v7 2120). The counts below describe the same 50 sc1 matches. Decision-row faults are 0 and outcome faults are 0, so this is not a correctness emergency.

## Place against the final observation

`final` is the last recorded `me` on our training export.

| Place | n | Mean stars | Mean kills | Mean deaths | Mean lives left | Mean score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 28 | 7.214 | 3.464 | 1.214 | 1.786 | 28.393 |
| 2 | 11 | 5.727 | 3.182 | 1.818 | 1.182 | 23.364 |
| 3 | 7 | 3.429 | 1.857 | 2.000 | 1.000 | 14.429 |
| 4 | 4 | 1.750 | 0.500 | 2.000 | 1.000 | 7.000 |

Last place is a short star count and a short kill count, with both spare lives spent.

## Where the four last-place matches died

The cell and hp below are from the observation **before** the `died` event. The observation that carries `died` is already the respawn cell. All eight deaths in these four matches are at hp 1 with `shieldHp` 0.

| Job | Created (UTC) | First death | Second death |
| --- | --- | --- | --- |
| `3be57eab-2a5c-4afc-92ac-688806515496` | 06:05:05Z | tick 131, cell [10, 9], stars 0, skillCd 58 | tick 606, cell [15, 5], stars 2, kills 1 |
| `042440ae-ecd1-4c9b-adc9-ac8b9b91a619` | 07:20:06Z | tick 193, cell [9, 11], stars 0, skillCd 11 | tick 468, cell [10, 11], stars 2, kills 0 |
| `6ce239f9-9ec9-4053-adc1-8a38fd8ead12` | 08:45:04Z | tick 172, cell [11, 11], stars 0, skillCd 14 | tick 333, cell [3, 6], stars 0, kills 0 |
| `5f5aaa58-251d-4217-a66b-1b427ba0d98a` | 09:10:09Z | tick 209, cell [10, 7], stars 1, kills 1, skillCd 33 | tick 529, cell [10, 12], stars 1, kills 1 |

Three of the four first deaths happen before any star, inside Chebyshev 4 of center, with the shield down and the skill on cooldown. Across all 50 sc1 matches, deaths are also mostly at hp 1 near center (place 1: 33/34 at hp 1, 30/34 within Chebyshev 4). Wins die later (mean tick 436, mean stars already taken 2.97) than last place (mean tick 330, mean stars 0.75).

## Hypothesis for the next cycle

sc1’s `lowRetreatHp` is 0, so the v7 ring-exit is off, and these losses are early 1 hp center deaths before a star chain starts. Wins in this same block also die at 1 hp near center, after more stars are already banked, so a ring-exit is a candidate to measure offline. It is not a measured fix, and it is not a reason to replace the kept tip from this cycle.

Speech on these exports is the greeting `sc1` only, so the traces do not name the rule that fired.

Raw exports for the four last-place matches:

| Job | sha256 | Bytes |
| --- | --- | ---: |
| `3be57eab-2a5c-4afc-92ac-688806515496` | `5ac849d597ef292a7dc22bd05692b9e1c78e2cca66e8e3ef62a56c2d1f320e46` | 287928 |
| `042440ae-ecd1-4c9b-adc9-ac8b9b91a619` | `018c9d7bf29e3477902ce8a799ec348042ecbf9038e313e38af75097e29b2f20` | 223595 |
| `6ce239f9-9ec9-4053-adc1-8a38fd8ead12` | `c4627814ea5769941ecdc53a052ae72c2d7be3dfea66439e1f5f52dace0532a2` | 180171 |
| `5f5aaa58-251d-4217-a66b-1b427ba0d98a` | `bd04eab9a8ab6cc2745af5cd6352ab63373e9bf8e91cf00f9a8765b0f494f211` | 228698 |

Files are `2026-11-06_20hkt_weak/<job>_training.jsonl`. The other 96 gate exports were read for hash, faults, and the table above. Their sha256 values are on each row of `2026-11-06_20hkt_sc1_first50_matches.jsonl`.
