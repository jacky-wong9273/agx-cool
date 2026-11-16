# 財多身子弱: a behavior-cloning paradigm, not a fit

**No fit, no weights, no tip.** This note seals paradigm `caiduo-hbc-line-v1` before any gradient. The machine-readable protocol is `2026-11-14_caiduo_hbc_line.json`. The why and the feature layout are `docs/poker/CAIDUO_HBC_LINE.md`. PR [#216](https://github.com/jacky-wong9273/agx-cool/pull/216) (head `469098592955611acfeaeb63d3717cf79def7cad`) is the measurement. It is not edited. PR [#214](https://github.com/jacky-wong9273/agx-cool/pull/214) (head `e1c1bcbc25c546852247a0a105b3439d38a068d2`) is the coarse-bucket measurement. It is not edited.

## Why

Jacky's bar is an exact requested action on at least 90% of decisions and 0 legality faults, on the expanded holdout and on the original four. The closed rules miss it on the data they were fit to, so more seats of the same buckets will not pass.

| Measurement | Exact requested | Where it is |
| --- | ---: | --- |
| Coarse `(street, facing, position)`, original four | 655/1813 | PR 214. Closed full-action cells at n ≥ 8: 0 |
| Rich ladder, discovery resubstitution | 10100/17535 | PR 216. In-sample ceiling of that ladder |
| Rich ladder, L2 cells n ≥ 8, modal full action | 3396/4964 | 158/460 cells closed |
| Rich ladder, L4 cells n ≥ 8 | 0 closed / 81 | Modal coverage 7291/17497 |
| Rich ladder, expanded holdout | 3950/7838 | Type 5556/7838, applied exact 3843/7838, legality 0 |
| Same policy, original four | 912/1813 | Type 1289/1813, applied exact 882/1813, legality 0 |
| Holdout by street | 3244/4636, 471/1836, 138/891, 97/475 | preflop, flop, turn, river |
| Both requested `raise`, `to` matches | 430/2036 | Then 131, 364, 455, 656 in the gap buckets 1–10, 11–50, 51–200, >200 |

On the expanded holdout, 2282 of the 3888 misses are the wrong type (7838 − 5556) and 1606 are the right type with the wrong `to` (5556 − 3950). Those 1606 are the same 2036 − 430 raise-size misses. Turn type is 623/891 while turn exact is 138/891, so the turn is mostly sizing. Flop type is 917/1836 and river type is 223/475, so those streets miss the type as well.

A key of hole cards, board, action history, stacks, pot, `toCall`, and button, checked on discovery after the #216 score, still has 3 disagreeing keys (raise versus call on two, raise-to 201 versus 203 on one). The mass inside those keys was not reported. Adding `recent` and the hand index makes all 17535 discovery keys unique. The hand index will not recur, so it is not a feature.

The recipe is hierarchical behavior cloning: a 1-layer GRU over the current hand's public actions, then a 6-way legal type head and a size head that emits integer `to` inside `[minRaiseTo, maxRaiseTo)`. The label is the requested action. Applied actions are scored and are not the label. Offline RL is the wrong objective because the bar is an exact action, not chips. Opponent source and weights are not available and are not an input. Nothing here claims the seat is a neural net.

The live row cited by #216, `2026-11-14T02:03:49.033930+08:00`, `x-request-id` `706111b61ca142fdb0a82531f03c073d`, is still rank 2, rating 2576.61, `win_rate_percent` 40, `is_mine` false, entry `1793c2a2-0309-4ada-b684-63f7b36033f2`, competition `b70f410e-2e0b-5136-8883-2e81f340cb7e`. This note does not re-read the board. The tank row with the same display name is a different entry and stays out of the sample. The format is six-max cash.

## What

The #216 split is reused. Discovery jobs, sorted by job id, with `i % 5 == 0` are the inner validation (8 jobs, 3877 decisions). The other discovery jobs train (29 jobs, 13658 decisions). The 17 holdout jobs (7838 decisions), including the original four (1813), are not a training input and are not an early-stopping input. Ids and sha256 values are in the JSON. Inner place counts are 6 ×3, 2 ×2, 4 ×2, 3 ×1, and 1 and 5 ×0. That skew is left as the job-id rule produced it.

The first fit needs the 54 account-key `training.jsonl` files re-fetched and matched to those sha256 values (about 44490632 bytes). They are not in git. Unauthenticated `training.jsonl` is HTTP 404. No new job is required. A later sample is a new sealed protocol. Jobs outside `2026-11-12T22:43:14.939321+00:00`–`2026-11-13T18:03:19.176703+00:00` are a different population until a protocol says so, because the job has no player version id.

The network is about 77415 parameters (GRU hidden 64, trunk 128). The run aborts if the count falls outside 70000–90000. AdamW, fp32, batch 256, at most 40 epochs, cosine learning rate 3e-4 → 3e-5, seed 20261114, on one RTX 4080, allocator capped at a quarter of the card. Wall time from the first gradient is killed at 30 minutes. That ceiling is not a measured runtime. A model this size is a few minutes of GPU time once the files are local. This note does not start the GPU.

`train/tank-v10` is a league PPO job aimed at the same card. A later run exits if `nvidia-smi` shows `tank.v10` or `poker/v10/train`. It does not kill that process, does not checkout `train/tank-v10`, and does not share a virtualenv or a checkpoint directory with it.

### Gates

The 90% bar is not lowered. G2 is the intermediate gate. G3 is Jacky's bar, scored once.

| Gate | Requirement | What it is |
| --- | --- | --- |
| G0 | sha256, row counts, six players, 0 illegal labels, key not logged | Before any gradient |
| G1 | Train exact requested ≥ 0.70 and legality 0 | Fit sanity on the frozen checkpoint |
| G2 | Inner exact ≥ 0.70, type ≥ 0.85, postflop exact ≥ 0.45, both-raise `to` ≥ 0.50, legality 0 | Earns one holdout look |
| G3 | Expanded holdout ≥ 7055/7838 exact and original four ≥ 1632/1813 exact, legality 0 on both | Unchanged 90% bar |

Requested type, exact applied action, applied type, street rates, and raise-`to` gap buckets are reported and are not the pass bit. `measure.py` passes only when `exact_n / n >= 0.9`, so 7054/7838 and 1631/1813 fail.

90% is not a realistic first-run target. The ladder is 3105 exact hits short of 7055. Even a perfect preflop (4636/4636) would still need 2419/3202 postflop exact hits, and the ladder has 706. A size error that stayed at 1606/5556 of type-matched decisions would leave exact accuracy near 0.64 if type accuracy reached 0.90. There is no version id on the job, and three discovery keys already disagree under a rich public key. A first run that clears G2 has done what this paradigm can promise. Clearing G3 would mean the public line almost determines the requested action on these 17 jobs and that the source held still. That is allowed to happen. It is not the plan. A miss does not become a mock and does not tip.

## Risks, in short

The source may have changed inside the measured window. A mixture is irreducible. The observation string is `rsi-poker-4.0` on 17535/17535 and 7838/7838 decisions while metadata `rules_version` is `rsi-poker-4.1` on 54/54 files; neither string is a feature, and a different metadata rules version aborts. Training on the applied action would learn `raise` for the 717 requested all-ins. The hand index is forbidden because it made every discovery key unique. The 4080 may be busy with tank v10. This paradigm waits.
