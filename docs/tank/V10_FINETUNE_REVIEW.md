# v10 official-trace fine-tune: first-fly review and the second-fly schedule

This note reviews the first official-trace fine-tune and states what the second fly changes. It does not record a second fly; none has been started.

The first-fly figures are in `docs/tank/traces/2026-12-01_finetune_first/first_run.json`, copied as reported. That fly ran `tank/v10/finetune.py` at `966ea71f8598ba902556e7903667eb864016db4c`. Line numbers below marked "966ea71 L…" refer to that file at that commit. The run directory and its weights are not in git.

## What the first fly was

The base was the league actor `runs/main1/weights/latest.bin`, sha256 `a9759ab1…`. The data was 231 official MAIN version-12 matches: 185 for the update and the newest 46 held out. Excluding the place-4 rows, which have weight 0, that gave 71,050 train rows and 18,444 holdout rows.

The update ran at a constant rate of 3e-5 with a fresh Adam, minibatch 1024, for 4 epochs of 70 steps: 280 steps in all. The loss was the place-weighted NLL plus 0.8 × KL to the frozen base. The guards are listed below.

- A KL ceiling of 1.5 × 0.003 = 0.0045 per minibatch (966ea71 L313).
- A 5% rise in holdout NLL (L327).
- `max_hours` 2 (L283).

| Epoch | train_nll | holdout_nll | holdout change | minibatch_kl | share of KL ceiling |
|---|---|---|---|---|---|
| 0 | | 0.384891 | | | |
| 1 | 0.365080 | 0.382681 | −0.002210 | 0.001580 | 35% |
| 2 | 0.359473 | 0.381684 | −0.000997 | 0.001977 | 44% |
| 3 | 0.354949 | 0.381299 | −0.000385 | 0.002384 | 53% |
| 4 | 0.350895 | 0.381379 | +0.000080 | 0.003437 | 76% |

The fly ended with stop `null` and the epoch-4 weights, sha256 `446804c9…`, in about 23 s.

## Why it was short

The configured schedule ran to the end, and none of the guards fired.

- 966ea71 L284 and L293 run `epochs` × ⌈71,050 / 1024⌉ = 4 × 70 = 280 steps. Stop `null` means L285–287 and L294–296 (`max_hours`), L313–315 (`kl`) and L327–331 (`holdout_nll`) never fired.
- Wall time was not binding: 23 s is 0.3% of the 2-hour `max_hours`.
- `seconds` is counted from `t0` at L251, which is before the label pass at L254. The 23 s therefore includes labelling, and the first-fly log cannot split labelling time from training time. The trainer now reports `label_seconds` and `train_seconds`.

## What the log says about learning

1. **The holdout gain stopped by epoch 3.** The per-epoch holdout changes in the table shrink by about half or more each epoch, and turn positive at epoch 4. The best holdout is at epoch 3: −0.003592, or −0.93% of the starting value.
2. **The train/holdout gap kept widening.** Holdout minus train goes 0.0176, 0.0222, 0.0264, 0.0305 over epochs 1 to 4. After epoch 2, further steps lowered the train NLL more than they lowered the holdout NLL.
3. **The saved weights were the last epoch, not the best one.** 966ea71 L332 keeps the weights of every epoch that passes the 5% check at L327. The epoch-4 weights were kept even though their holdout NLL was 0.00008 above epoch 3's. That gap is small. The real problem is the rule: the 5% threshold of 0.404136 sits 0.019245 above the start, which is 5.4 times the whole first-fly gain. The 5% check catches a blow-up; it cannot choose between epochs at this scale.
4. **KL kept rising and had not levelled off.** Per-epoch KL increments were 0.00158, 0.00040, 0.00041 and 0.00105. KL is read after the last step of each epoch (L310–311). Because of `range(0, n, mb)` at L293, that last step is always the 394-row tail batch, so the epoch-end KL is the noisiest reading of each epoch.
5. **The labels are the base actor's own play.** MAIN version 12 is the boost/argmax export of `a9759ab1` (`docs/tank/REPORT.md`, 2026-11-30 entry; `docs/tank/FLY_v10_official_finetune.md`, header). The trainer keeps only that code hash (`tank/v10/official.py`, `load_matches`). Every label is therefore what `a9759ab1` played under argmax. The label is a mask, so options that issue the same commands count as one decision (`tank/v10/model.py`, `Actor.imitate`). That has four consequences:
   - **NLL mostly measures sharpening.** Pushing probability onto choices the actor already ranks first lowers NLL on train and holdout alike, without changing any argmax decision. A falling holdout NLL is therefore expected from sharpening alone. It is not evidence that play improved.
   - **KL grows with sharpening too.** Part of the KL budget is spent on confidence rather than on changed decisions.
   - **Argmax play changes only where an update tips a near-tie.** The export plays argmax (`finetune.sbatch`, `--mode argmax`). Place weighting (1.0 / 0.35 / 0.05 / 0.0) tilts those tips toward decisions made in matches that placed well.
   - **The first-fly log cannot tell whether `446804c9…` plays differently from `a9759ab1`.** `Actor.imitate` returns `agree_*` (model.py, the return of `imitate`), but 966ea71 never logged it.

## Cold Adam

966ea71 L273 builds a fresh Adam at the full rate. Adam's first bias-corrected step is about ±lr for every parameter with a non-zero gradient, whatever the gradient's size (`eps` 1e-5). On step 1, all 84,226 actor parameters move by about the full rate before the second-moment estimate has seen any data. At 3e-5 that kick is small. At 1e-4 it is 3.3 times larger.

The league Adam moments in `runs/main1/ckpt.pt` (`opt_a`, `tank/v10/train.py` `save`) do not help here. They come from the PPO loss with minibatch 16384, so they are not a warm start for this loss. A linear warmup over the first epoch starts at 1.45e-6 and reaches 1e-4 at step 69.

## What 1e-4 would do under the 966ea71 rules

At a constant 1e-4, the first fly's integrated rate of 8.4e-3 is reached at step 84, early in epoch 2. The first fly's KL at that integrated rate was 0.0034, and still rising (epoch-4 row). If KL follows the integrated rate, as the four rows roughly do, the 0.0045 ceiling is crossed during epoch 2. Under 966ea71 L313–318 and L325–326, the first crossing ends the job. "12 epochs at 1e-4" would most likely run about 1.5 epochs and stop on `kl`.

This is an extrapolation from four points, not a measurement. The KL penalty in the loss could make KL level off instead.

## The hypothesis, item by item

The hypothesis was: start from `a9759ab1`, new run directory, LR 1e-4, about 12 epochs, linear warmup over the first epoch, keep `kl_target` 0.003 and the 5% holdout cap.

| Item | Decision |
|---|---|
| Start from `a9759ab1`, new run directory | Kept |
| Peak LR 1e-4 | Kept, as the peak of a warmup-then-cosine schedule |
| Linear warmup over epoch 1 | Kept |
| About 12 epochs | Revised to a cap of 8, with cosine decay to 1e-5, best-holdout selection, and patience 2 |
| `kl_target` 0.003, ceiling 1.5 × target | Kept |
| 5% holdout cap | Kept as a blow-up guard, with best-holdout selection added |
| KL overshoot ends the run | Revised: undo the step and back off the rate |
| Ragged last minibatch | Dropped: full minibatches only |
| Agreement and holdout KL | Added to the log and the report |
| Warm-start the league Adam state | Not done |

The reasoning for each item:

- **Start from `a9759ab1` in a new run directory.** `config.finetune.json` keeps `weights` and `weights_sha256`, and `run` becomes `runs/finetune_official_2026-12-01_warm`. `finetune.py` (`assert_fresh`) and `finetune.sbatch` refuse an output directory that already holds `weights/latest.bin` or `finetune.json`, so the first fly's `446804c9…` cannot be overwritten. `runs/main1` was already refused (`assert_out`).
- **Peak LR 1e-4.** This is a third of the league actor's starting rate of 3e-4 (`config.json` `ppo.lr_actor`), and the trainer still refuses an `lr` of 3e-4 or more. It is "not too small" in a measurable sense: the first fly needed three epochs to reach the integrated rate where its holdout stopped improving (6.3e-3). The new schedule reaches that at step 98, early in epoch 2, and spends the rest of its steps at falling rates.
- **Linear warmup over epoch 1.** See Cold Adam above.
- **At most 8 epochs, not 12.** Twelve epochs integrate 4.5e-2, 5.4 times the first fly. Eight integrate 3.0e-2, 3.6 times. Both pass the first fly's plateau point during epoch 2. With the KL ceiling unchanged, the KL limit or patience will very likely stop the run before epoch 8. Twelve would mostly add a slower cosine. Eight is a cap, not a target, and the evidence does not pin down a better number.
- **Keep `kl_target` 0.003 and the 1.5× ceiling.** These limit how far the actor can move from `a9759ab1` at all. The first fly ended at 76% of the ceiling, so **the second fly is a better-run version of the same small step, not a bigger step**. A bigger step would need a higher `kl_target`. That is not changed here, because nothing yet shows that a larger move helps play.
- **Keep the 5% cap, add best-holdout selection.** Because of point 3 above, the trainer now keeps the epoch with the lowest holdout NLL. Epoch 0, the unchanged `a9759ab1` weights, counts as a candidate, so the saved weights never have a higher holdout NLL than the start. After 2 epochs without a new best, the run stops with `holdout_plateau`. A 5% rise still stops with `holdout_nll`. The holdout is checked after every epoch, including a partial epoch cut short by `kl` or `max_hours`; 966ea71 L325–326 skipped the check in those cases.
- **KL overshoot backs off the rate.** At 966ea71 L313–318, the first overshoot ends the job. Now an overshoot undoes the step, restoring both the weights and the Adam state; L314 restored only the weights, which did not matter there because the job stopped. The rest of the schedule is then divided by 1.5. After 4 such cuts the rate is down to 0.198 of the schedule, and the fifth overshoot ends the run with `kl`. The ceiling itself is unchanged. The ÷1.5 step is the league's own rule (`tank/v10/ppo.py` L145 and L157).
- **Full minibatches only.** The first fly already used minibatches of 1024, and that size is kept. Each epoch now runs 69 full steps and skips 394 rows (0.55%). The order is reshuffled every epoch, so a different 394 rows are skipped each time. This matches the league update (`ppo.py` L96) and removes the noisy tail step from the end of every epoch.
- **Agreement and holdout KL added.** Every epoch row and `finetune.json` now carry three new measures:
  - `holdout_agree`: the share of held-out decisions where the actor's argmax falls inside the label;
  - `holdout_kl`: the mean KL to `a9759ab1` on the holdout;
  - before and after values for both, at the run level.

  Because the labels are `a9759ab1`'s own argmax, `holdout_agree_before` should be close to 1. If it is well below 1, the label pass and the deployed actor disagree, and that needs explaining before any fine-tune result is trusted. The fall from `holdout_agree_before` to `holdout_agree_after` approximates the share of held-out decisions whose deployed choice changed.
- **No league Adam warm start.** See Cold Adam above.

## The second-fly schedule

`tank/v10/config.finetune.json`:

| Field | First fly | Second fly |
|---|---|---|
| `lr` (peak) | 3e-5 constant | 1e-4 |
| `warmup_epochs` | none | 1 (69 steps, from 1.45e-6) |
| `lr_end` | none | 1e-5 (cosine) |
| `epochs` | 4 | 8, a cap |
| `minibatch` | 1024, ragged tail | 1024, full only |
| `kl_coef` / `kl_target` / `kl_stop` | 0.8 / 0.003 / 1.5 | unchanged |
| `kl_backoff` / `kl_backoffs` | none (first overshoot ends) | 1.5 / 4 |
| `holdout_nll_rise` | 0.05 | unchanged |
| `holdout_patience` | none | 2 |
| kept weights | last epoch | best holdout epoch, epoch 0 included |
| `run` | `runs/finetune_official_2026-12-01` | `runs/finetune_official_2026-12-01_warm` |
| `max_hours`, sbatch `--time` | 2, 04:00:00 | unchanged |

Integrated rate and end-of-epoch rate, assuming no backoff (`tank.v10.finetune.lr_at`, 69 steps per epoch). The first fly's total was 8.4e-3:

| Epoch | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| integrated rate | 3.5e-3 | 1.03e-2 | 1.65e-2 | 2.16e-2 | 2.54e-2 | 2.79e-2 | 2.93e-2 | 3.01e-2 |
| rate at end | 1.0e-4 | 9.6e-5 | 8.3e-5 | 6.5e-5 | 4.5e-5 | 2.7e-5 | 1.5e-5 | 1.0e-5 |

Seat bars are unchanged: 5.0 s / 50 ms / 1.0 s (`tank/v10/export.py` `LIMITS`; `finetune.py` `assert_bars`). The per-call cost depends on `agent.js` and the spec, not on the weights.

## What the second fly can and cannot show

- `finetune.json` `stop` will most likely be `kl` or `holdout_plateau`, with `best_epoch` naming the kept epoch. `null` means all 8 epochs ran.
- `holdout_nll_after` ≤ `holdout_nll_before` holds by construction. A `best_epoch` of 0 means the run found nothing better than `a9759ab1` on the holdout, and the output equals the league weights.
- The fine-tune alone does not show better play. Two numbers decide that:
  - the change from `holdout_agree_before` to `holdout_agree_after`, i.e. how much argmax play changed;
  - the paired 1200-seed validation of the output against `a9759ab1` (`docs/tank/FLY_v10_official_finetune.md`). In `evaluate.py`, `delta` is candidate minus reference mean place, and `ub` is its one-sided 95% upper bound. Read the output as no better than `a9759ab1` unless `ub` < 0.
- If agreement is essentially unchanged, the argmax export plays as MAIN version 12 does, whatever the NLL says.

## What was checked in this review

- `python3 -m unittest discover -s tank/v10/tests -t .` passes. `tests/test_finetune.py` covers:
  - the schedule shape;
  - the refused schedules;
  - full minibatches;
  - best-holdout selection back to epoch 0;
  - the KL backoff ending on `kl` after `kl_backoffs + 1` undone steps;
  - refusal of an existing fine-tune directory;
  - the sbatch defaults.
- `run()` ran end to end on the 231-match corpus on a 4-CPU VM without a GPU. It used a **random-init stand-in actor**, because the league weights are not in this checkout. It produced 185 / 46 matches, 71,050 / 18,444 rows, 69 steps per epoch with a 394-row tail, and an 8.0 s label pass. The backoff path fired, and all the new report fields were written. A second run into the same directory was refused. `tank.v10.export` on that output passed the seat gates. None of that run's learning numbers say anything about `a9759ab1`.
- No farm job, no GPU job and no second fly were started.
