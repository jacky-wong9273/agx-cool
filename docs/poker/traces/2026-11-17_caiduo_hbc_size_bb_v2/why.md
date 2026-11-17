# Why size-bb-v2 missed the bars

Paradigm `caiduo-hbc-line-v2` on commit `98376dbd956a1fd1269585df31adac258dc09eaa`. The fit is Slurm job 141271. Job 141270 exited on `cd ~/poker` and is not a training result. The counts below are in `diagnosis.json` in this directory. The epoch files they come from are `runs/caiduo-hbc/runs/size-bb-v2/` and `runs/caiduo-hbc/runs/first-fit/`. The 54 vendored projections and the 54 files under `runs/caiduo-hbc/data` have the same sha256. Holdout decisions were not parsed. The checkpoints were read on CPU. They are not a tip and they are not an initialization for another fit.

No gate moved. G2 still needs 2714/3877 exact, 3296/3877 type, 763/1694 postflop exact, and, at the epoch-8 both-raise denominator, 515/1029 both-raise exact.

## The run

G0 passed. Rows are 13658/3877/7838. `recent_flag` is false. The net has 77415 parameters. Replay checked 37 and skipped 0. The trainer id is `caiduo-hbc-line-v2`. The trace id on the rows is `caiduo-hbc-line-v1`. The manifest sha256 is `1c22184fadb49eedf06930a9300d7e2a03d026ea49da6e80cac4260094eb8f70`.

Training stopped on patience after epoch 10: five epochs without a 0.005 gain in inner exact. `result.json` records best epoch 8, 540 steps, G1 false, G2 false, G3 null. Legality faults are 0 on every scored epoch of both runs.

Epoch 8, the kept checkpoint:

| Split | Exact | Type | Postflop exact | Both-raise exact | Both-raise mean abs gap |
| --- | ---: | ---: | ---: | ---: | ---: |
| Train | 5193/13658 | 8836/13658 | 861/5695 | 15/3658 | 234.4 chips |
| Inner | 1341/3877 | 2367/3877 | 246/1694 | 3/1029 | 253.2 chips |

The inner both-raise gap buckets are 3 exact, 59 in 1–10, 287 in 11–50, 372 in 51–200, and 308 above 200.

The v1 first fit, kept at epoch 14, is inner exact 1583/3877, type 2921/3877, postflop 308/1694, both-raise 0/1338, mean abs gap 190.7 chips. Train exact is 5965/13658 and train type is 10656/13658. v1's best both-raise exact on any epoch is 6/1540 (epoch 17). v2's best is 6/1000 (epoch 5).

## The v2 loss did move chip error

`loss_size` is the mean of `log1p(|raw - target| / bb)` on labeled raises, with `raw = lo + sigmoid(z) * (hi - lo)` and `bb = 100` on every row. It fell from 1.118 at epoch 1 to 0.701 at epoch 8 and 0.675 at epoch 10. That is the penalty the v2 note specified, and the logged value followed it.

A forward of the committed weights on the 1818 inner raises:

| Checkpoint | Bias (chips) | Mean abs | Median abs | Corr(pred, target) | Pred std / target std | Decoded exact |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| v2 epoch 8 | −147.9 | 169.8 | 60.9 | 0.816 | 244 / 519 | 5, of which 3 also have the right type |
| v2 epoch 10 | −93.8 | 143.5 | 49.9 | 0.860 | 312 / 519 | 6, of which 4 also have the right type |
| v1 epoch 14 | −11.6 | 164.1 | 90.9 | 0.863 | 383 / 519 | 0 |
| v1 epoch 19 | −33.3 | 157.1 | 81.0 | 0.868 | 379 / 519 | 4, of which 3 also have the right type |

The loss made residuals visible, and epoch 10 is a smaller continuous error than v1's epoch 19. Exact stayed in the single digits because the median residual is still about 50 chips. Exact needs the decoded integer, which is a half-chip window. One chip of error is `log1p(0.01) ≈ 0.010`. The fit never entered that window on more than a handful of raises. Patience watches the integer, so it stopped a loss that was still falling.

`float32(lo + u* * (hi - lo))` is at most 0.000193 chips from the labeled `to` on 6198 train raises and 0.000156 chips on 1818 inner raises. No row is half a chip off, so `floor(raw + 0.5)` of the true target is the labeled `to`. Every scored epoch has 0 legality faults.

## Exact fell because the type head stalled

Inner exact at the kept checkpoints is 1341 versus 1583, a gap of 242. Unsized exact is 1338 versus 1583. Raise-type hits are 1029 versus 1338. Raise exact is 3 versus 0. The exact gap is the unsized actions the type head missed. Size exact did not add decisions.

At the same epoch the two curves already differ. Epoch 10 inner exact is 1290 versus 1512, and inner type is 2449 versus 2898. Epoch 8 inner exact is 1341 versus 1281, while inner type is 2367 versus 2779. v2's kept epoch is the one where exact happened to be a bit higher and type was already several hundred decisions behind.

Inner type by epoch, v2 then v1: epoch 1 is 2176 versus 2105, epoch 2 is 2327 versus 2366, epoch 3 is 2274 versus 2438. After epoch 2 the v2 count stays between 2247 and 2449. The v1 count climbs through 2898 at epoch 10 and 3023 at epoch 19. Of the 554-count type gap at the kept checkpoints (2921 − 2367), 499 are preflop (1642/2183 versus 1143/2183). Postflop exact was already 308/1694 in v1 and is 246/1694 in v2. Both are under 763/1694.

On one train batch of 256 rows (112 raises), the seed is `20261114 + 1`, the same order epoch 1 uses. Trunk gradient L2 from the size term over trunk gradient L2 from the type term:

| Weights | Size term | Dropout off | Dropout on, mean of 8 masks | Mask range |
| --- | --- | ---: | ---: | ---: |
| Untrained init | v2 log1p | 0.90 | 0.86 | 0.73–1.05 |
| v2 epoch 8 | v2 log1p | 11.80 | 6.00 | 2.79–8.61 |
| v2 epoch 10 | v2 log1p | 5.58 | 2.81 | 1.55–5.23 |
| v1 epoch 14 | v1 BCE | 0.0076 | 0.015 | 0.011–0.020 |

At the start of v2 the two trunk gradients match. At the kept checkpoint the size term is several times the type term on every sampled dropout mask. v1's BCE size term is about one percent of the type term, which is the gradient form of the earlier measurement that a one-chip BCE move is about `3e-7`. The type curve flattening after epoch 2 lines up with a size term that took over the shared trunk. The ratio is not a constant, so it does not by itself name a coefficient.

## The modal size is a min-raise, and the sigmoid sits 14 chips above it

Inner raises: 1818. The legal window is about 95 bb wide (`width` p50 9549 chips, `bb` 100). Chips above `minRaiseTo` have mode 0, and that mode is 280/1818. The median is 170 chips. A constant prediction of the minimum raise therefore matches 280 sizes. The train-cell modal offset matches 226/1818. The rounded cell mean matches 83/1818. The published cell lookup, recomputed here, is inner exact 1685/3877, postflop 270/1694, both-raise 201/1147. The recomputed type count is 2631/3877; the v2 note printed 2649/3877.

On the 280 inner min-raises the v2 epoch-8 head predicts +13.8 chips, mean sigmoid 0.00143, mean logit −7.19, and 0 exact. The measured jacobian `sigmoid(z) * (1 - sigmoid(z)) * width / bb` on those rows is 0.137 bb per logit. The same log1p residual on a head whose logit is already in big blinds has jacobian 1. The min-raise gradient of this sigmoid is about 1/0.137 ≈ 7.3 times smaller than that unit-blind jacobian. v1's epoch-14 head sits +76.6 chips above the same 280 rows, also with 0 exact.

The rest of the v2 epoch-8 inner raises, by target chips above `lo`:

| Target above lo | n | Bias | Mean abs | Within half a chip |
| --- | ---: | ---: | ---: | ---: |
| 0 | 280 | +13.8 | 13.8 | 0 |
| 1–100 | 455 | −20.6 | 33.0 | 3 |
| 101–300 | 419 | −60.9 | 92.9 | 2 |
| 301–800 | 489 | −158.6 | 183.0 | 0 |
| >800 | 175 | −915.8 | 922.3 | 0 |

The head tracks the small raises and misses the tail by about 9 bb. `d(log1p r)/dr = 1/(1+r)` is about 0.10 at a 9 bb residual, so the logged penalty compresses those rows. v1's tail bias on the same 175 rows is −419.9 chips. v2's small-raise residuals are smaller than v1's, v2's tail residual is larger, and the small-raise fit still stops 13.8 chips short of the mode that would create exact matches.

## What was tried on the frozen features, and why none of it is a recipe

These are linear readouts of the 211 static features on the 6198 train raises, scored on the 1818 inner raises. They are not a LineNet, not a gate, and not a run. Inner mean abs error stays about 140–153 chips in every one.

| Readout | Inner exact | Of which min-raises |
| --- | ---: | ---: |
| Ridge, L2 1, closed form | 123/1818 | 119/280 |
| Adam, log1p, 800 steps, seeds 0, 1, 2 | 160, 133, 32 | 143, 118, 11 |
| Adam, Huber with delta 1 bb, seeds 0, 1, 2 | 112, 111, 112 | 105, 105, 105 |
| Adam, softplus then log1p, seed 0 | 9/1818 | 0/280 |

A linear blind offset can land on the min-raise, which the sigmoid does not. Almost every exact hit in the table is that one chip value. The other sizes stay about 1.5 bb off, which is the same neighborhood as the trained heads. log1p on the linear map swings from 32 to 160 exact across three seeds. Softplus misses the min-raise entirely. Huber is stable and still only the min-raise.

A constant min-raise already scores 280/1818 before any of these fits. None of the readouts beat that constant on exact size, and 280/1818 is not 515/1029 both-raise exact even if the type head were perfect on those rows.

## No locked next recipe

The failure is two measured mechanisms plus a residual the features do not give to a linear size map.

The sigmoid-fraction head has a vanishing jacobian on the modal action, so 280 min-raises at offset 0 score 0 exact while the prediction is 13.8 chips high. A big-blind offset removes that vanishing. On the static features it recovers on the order of 100 of those 280 and leaves the other sizes at about 150 chips of error.

The log1p term at the kept checkpoint sends several times as much gradient into the shared trunk as the type loss does. v1's BCE sent about one percent. That lines up with inner type stalling near 2400 after epoch 2 while v1 climbed past 3000. Stopping the size gradient, scaling it by a constant, or balancing it per batch are three different controls. The batch ratio also moves with dropout (2.8 to 8.6 at epoch 8), so the measurements do not pick the constant.

Longer training of this same head is the run v1 already finished: 19 epochs, both-raise exact at most 6, min-raises still 61 chips high at epoch 19. Patience is doing what the sealed rule says. The bars stay at 0.70, 0.85, 0.45, and 0.50. This checkout does not name a new run directory and does not ask for a 4080 job.
