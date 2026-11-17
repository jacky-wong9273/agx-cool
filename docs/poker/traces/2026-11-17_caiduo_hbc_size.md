# 2026-11-17 — first fit missed, size loss changes

Paradigm `caiduo-hbc-line-v2`. Parent `caiduo-hbc-line-v1` stays sealed at `docs/poker/traces/2026-11-14_caiduo_hbc_line.json` (sha256 `1c22184fadb49eedf06930a9300d7e2a03d026ea49da6e80cac4260094eb8f70`). This note does not rewrite that file, `docs/poker/CAIDUO_HBC_LINE.md`, or `docs/poker/traces/2026-11-14_caiduo_hbc_line.md`. The numbers below are also in `docs/poker/traces/2026-11-17_caiduo_hbc_size.json`.

No tip. No GPU job from this checkout. Holdout decision rows stay unparsed. PRs #219 and #220 stay unmerged. The bars do not move.

## Why

Jacky ran the first fit on the RTX 4080 SUPER from `c0cf0af1008904be739168b45c19b3065a6a4dc4`, the head of unmerged PR #220. The preserved log is a correct run of that tree. G0 copied 54 files, fetched 0, hashed the manifest to `1c22184fadb49eedf06930a9300d7e2a03d026ea49da6e80cac4260094eb8f70`, counted 13658/3877/7838 rows, and built the 77415-parameter net (`recent_flag` false). Replay checked 37 and skipped 0. The printed learning rates match `learning_rate()` in this tree, including epoch 14 at `0.00023249999999999996` and epoch 19 at `0.00018127245183446856`.

Training stopped at epoch 19 because inner exact had gone five epochs without a gain of 0.005. The best epoch was 14. Inner exact was `0.4083053907660562`, which is 1583/3877. The G2 bar is 0.70, and the integer that clears it is 2714/3877. Mean loss was still falling (epoch 14 `0.6979666275006754`, epoch 19 `0.658819991129416`) while exact sat in the 0.37–0.39 range and then slipped. Legality faults were 0. G1 was false, G2 was false, G3 was null.

The preserved stdout does not contain type, postflop, or both-raise rates. That is how `fit.py` printed an epoch at `c0cf0af1`: one line with inner exact, legality, and stall. `train_epoch` printed loss, learning rate, steps, and parameter count. The type, postflop, and both-raise counts were written into `work/score_inner_{epoch}.json` and into `best.pt`, which stayed on the 4080 at `$HOME/caiduo-hbc/runs/first-fit` and were not attached. Those three rates cannot be read back from the log.

G1 false with 0 legality faults and the G0 row count means the best checkpoint's train exact was under 0.70. The train fraction itself is only in `history.jsonl` on the 4080. The label mix already says both gates need exact raises: unsized actions are 7460/13658 of train and 2059/3877 of inner, both under 0.70. If every unsized inner label were already exact, the size head would still have to hit 655/1818 inner raises.

The v1 size term was BCE-with-logits of `sigmoid(z)` against `u* = (to - minRaiseTo) / (maxRaiseTo - 1 - minRaiseTo)`. On this corpus `level.bb` is 100 and the legal window is wide. Inner raises: 1818 rows, median window 9549 chips, median `u*` 0.019010, 1445 of 1818 at or under 0.05. A one-chip miss moves that BCE by about `3.43e-7` at the median. A 100-chip miss moves it by about 0.00258. The loss drop from epoch 14 to 19 was 0.039, so the optimizer could keep reducing the fraction loss without moving the integer `to` that exact match counts. Decoding `logit(u*)` in float32 lands on the labeled `to` for all 6198 train raises and all 1818 inner raises, so the decoder is not the miss. More epochs of the same BCE do not close 1583/3877 to 2714/3877.

The features are not a noisy duplicate of the label. On train plus inner, 17512 keys of the rounded static vector and the token list disagree on 9 keys and 18 rows. The chip gaps on those keys are 2, 5, 6, 10, 19, and 20, plus three type disagreements. Last action never equals the requested label. Token length stays under the cap of 48 (inner p90 is 11). The target is a function of the features on almost every row.

A cell lookup is only a diagnostic, not a model and not a new gate. The cell is street, hero position, whether `toCall > 0`, prior bet/raise/all-in count capped at 3, and the 169 hand class, fit on train and applied to inner. Unseen cells predict fold. Train resubstitution is 9911/13658. Inner is 1685/3877 exact, 2649/3877 type, 270/1694 postflop, 201/1147 both-raise. Cells with at least eight train rows score 382/541 on the inner rows that fall in them. That is the same neighborhood as the net's 0.408, and it is not a pass of 0.70. The published ladder, fit on all discovery, was 3950/7838 holdout exact and 430/2036 both-raise `to`. It is not remeasured here.

So this is a mis-specified size penalty on a target the features mostly determine. It is not a bad job, a schedule bug, a decode bug, or a reason to lower a bar. G1 failed as well, so the gap is not only inner generalization. Capacity stays 77415. The learning rate, batch, patience, and early-stop rule stay as sealed.

## What

One modeling change. On bet and raise rows the size loss is the mean of `log1p(|raw - target| / scale)`. `raw` is the same pre-round value the v1 decoder used. `target` is the labeled `to`. `scale` is that hand's `level.bb`, which is 100 on every decision here, and it is not a statistic fitted on the dataset. The coefficient is 1. Empty size batches contribute 0. The type loss stays masked cross-entropy. The sigmoid, the clip, and the half-up integer decode stay as they were. A checkpoint from `caiduo-hbc-line-v1` is not loaded.

One logging change, so the next log is not blind. Each epoch prints `loss_type`, `loss_size`, train exact as a count, and the inner exact, type, postflop, and both-raise counts. The same fields go into `history.jsonl`.

The run directory is `$HOME/caiduo-hbc/runs/size-bb-v2`. `runs/first-fit` already contains `gradient_started.json` from v1, and the fit refuses a directory that has already started. This note does not start the job. Jacky submits `sbatch` when the 4080 is free of tank. This checkout does not.
