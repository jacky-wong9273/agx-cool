# v10 official-trace fine-tune: review of the first two flies and the third-fly design

This note reviews the first two official-trace fine-tunes and records the pre-run design of the third (advantage) fly. **Current status (official MAIN version 13):** That third fly subsequently ran on 2 Dec 2026 as Slurm job `146788` (`runs/finetune_official_2026-12-01_adv/`), stopped on `holdout_plateau` at epoch 3, selected epoch 2 (`582b829e…`) on the 200-dev-seed screen, and was tipped on Jacky's direct instruction as official MAIN **version 13** (`tank/runscript.js`, sha256 `3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04`; see `docs/tank/MODEL.md` and `docs/tank/REPORT.md`).

Everything from "What the first fly was" through "What was checked in this review" was written before the second (warm) fly and is kept as written. The sections from "The warm fly" onward review that fly and describe the third. Their summary: **the warm fly is the reference case showing that NLL-only fine-tuning on our own argmax was not meaningful.** The third fly therefore changes the objective to the league's outcome advantage. It also chooses epochs by held-out advantage and by play against the league weights, and it keeps the league weights when nothing beats them.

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

## The warm fly

Data: `docs/tank/traces/2026-12-02_finetune_warm/warm_run.json`. `reported` and `play` hold the figures as reported. `derived` holds arithmetic on them. The trainer was `501b9d4` with the second-fly schedule above, written to `runs/finetune_official_2026-12-01_warm/`.

| | before (epoch 0) | after (epoch 3) | JSON path |
|---|---|---|---|
| holdout NLL | 0.384891 | 0.381260 (−0.94%) | `reported.holdout_nll_*`, `derived.holdout_nll_gain_relative` |
| train NLL | 0.373426 | 0.348567 (−6.66%) | `reported.train_nll_*`, `derived.train_nll_gain_relative` |
| train − holdout gap | 0.011465 | 0.032693 | `derived.train_minus_holdout_gap` |
| holdout agreement with the league's argmax | 0.999946 | 0.97110 | `reported.holdout_agree_*` |
| train agreement | 1.0 | 0.98229 | `reported.train_agree_*` |
| holdout KL to `a9759ab1` | 0 | 0.003233 (108% of target, 72% of ceiling) | `reported.holdout_kl_after`, `derived.holdout_kl_over_*` |

The run stopped on `kl` after 3 epochs. 5 steps were undone and the rate scale ended at 0.19753 = 1.5⁻⁴ (`reported.stop`, `kl_undone`, `lr_scale`). The run kept epoch 3 by lowest holdout NLL. The export `80bfe2b8…` passed the seat gates, and nothing was submitted.

Play against the league weights (`play`):

- A 4-seed smoke had 0 errors, faults and forfeits (`play.smoke_4_seeds`).
- The first 200-seed validation chunk (`play.validation_chunk_first_0_seeds_200`, first = 0, 2209 s on 2 workers) gave delta **+0.03** (se 0.01732, lb **+0.0015**, ub 0.0585). Mean place was 1.13375 against 1.10375, win rate 0.88125 against 0.900, and mean points 36.11 against 37.05. Delta is candidate minus league mean place, so positive is worse. On those 200 seeds, the warm weights placed worse than the league at one-sided 95%.
- The other chunks (first = 200 to 1000) were still running on gpu2gate1. **No 1200-seed result is assumed here.** The 1200-seed bar is unchanged: ub < 0 against `a9759ab1`.

### What it shows

1. **A longer, hotter schedule bought no holdout NLL.** The warm fly had 3.3 times the first fly's peak rate (1e-4 against 3e-5), a warmup and a backoff. It reached a holdout NLL gain of 0.94%, against 0.91% for the first fly (`derived.first_fly_holdout_nll_gain_relative`). Over the same span, the train NLL fell 6.66% and the train–holdout gap nearly tripled. The extra steps fitted the 185 train matches. They did not find anything that carried to the 46 held-out matches.
2. **The decisions that changed were not chosen.** The labels are the league actor's own argmax (point 5 under "What the log says about learning"). The place weights are all ≥ 0. Every gradient therefore pushes the already-chosen decision up, and nothing in the loss says that any decision should change. Even so, 2.89% of held-out decisions (533 of 18,444) and 1.77% of the train decisions the update was fitting now leave the label (`derived.holdout_decisions_changed*`, `train_decisions_changed*`). A row's own gradient and the KL term both pull it toward its label. A flip can therefore only be a side effect of shared parameters, where rows weighted 1.0 tip near-ties on other rows. The loss contains no outcome that says the new choice is better.
3. **The KL budget went to confidence.** KL reached the 0.0045 ceiling five times in three epochs while the holdout NLL moved 0.0036. The budget was spent on making the existing choices more certain on train rows, which is what point 1 measures.
4. **The selection rule could not see play.** "Best" was the lowest holdout NLL, and on these labels NLL measures agreement with MAIN v12 (the first-fly review, point 5). The one play measurement so far leans worse.

The warm fly is therefore the reference that **NLL-only fine-tuning on our own argmax is not a meaningful step**. By its own measures it succeeded: NLL went down, the gates passed, and the KL stayed under the ceiling. It still shipped a policy that differs from MAIN v12 on about 3% of decisions in no chosen direction. The first play chunk against the league is worse. A third fly with the same objective and a different schedule would repeat this. What has to change is the objective and the selection.

## The third-fly objective: the league's advantage on official outcomes

`tank/v10/finetune.py`, `objective: "advantage"` in `config.finetune.json`.

**Reward.** This is the league's own reward (`tank/v10/ppo.py`, `tank/v10/state.py`):

- the score potential \(\Phi_t = \tfrac13 \sum_{j \ne \text{me}} \tanh\big((P_\text{me} - P_j)/4\big)\) at each of our decisions (`state.potential`);
- the place utility \(u = (\#\text{seats behind} - \#\text{seats ahead})/3\) at the end (`state.utility`, from `outcome.ranks`).

Every seat's points come from the observation's `board` rows `[seat, points, lives, alive]`, which `tank/sim/arena.py` writes into every observation (`official.outcome_track`). The trainer refuses a match whose `board` does not list four seats or disagrees with `me.score`. All 231 matches and all 109,650 rows passed that check (`advantage_signal.json` `rows`, `board_rejected` = `[]`).

**Advantage.** \(A\) is `ppo.gae` with the critic \(U = \Phi\):

\[
A_T = u - \Phi_T, \qquad A_t = (\Phi_{t+1} - \Phi_t) + \lambda^{\,\text{tick}_{t+1} - \text{tick}_t} A_{t+1}, \qquad \lambda = 0.98 \text{ per tick}
\]

λ is the league's `ppo.lambda` in `tank/v10/config.json`. The league critic is Φ plus a learned residual (`ppo.evaluate`). That residual reads the full simulator state (`ppo.CRITIC_KEYS` from `state.Encoder`), which an official trace does not carry, and its weights live in `runs/main1/ckpt.pt`, not in the actor bin. \(U = \Phi\) is that critic with its residual at zero. \(A\) is centred and scaled on the train rows: \(a = (A - \bar A_\text{train}) / \operatorname{sd}(A_\text{train})\).

**Loss.** This is the league's clipped surrogate on the logged decision, with the league KL penalty:

\[
L = -\operatorname{mean}\big[\min(r\,a,\ \operatorname{clip}(r, 0.8, 1.2)\,a)\big] + \beta\, \mathrm{KL}(\pi \,\|\, \pi_\text{league}), \qquad r = \pi(\text{logged}) / \pi_\text{league}(\text{logged})
\]

Here \(\pi(\text{logged})\) is the likelihood of the label mask (`Actor.imitate` `ll`), and clip 0.2 is the league's `ppo.clip`. Place-4 matches stay in the update. The train rows are therefore the 71,050 rows of the earlier flies plus 16,154 place-4 rows: 87,204 in all, 85 steps per epoch with a 164-row tail (`standin_run.json` `finetune_rows`, `zero_weight_rows_in_update`, `schedule`; the label pass does not depend on the weights).

**Why this objective, from the data** (`docs/tank/traces/2026-12-02_finetune_warm/advantage_signal.json`):

- **It is signed.** Rows with \(a < 0\) push the logged decision down, and that is the only way a fine-tune can move an argmax on purpose. Normalised advantage by place (`by_lambda.0.98.by_place.*.normalised_mean`) is +0.253, +0.084, −0.093 and −0.325 for places 1 to 4. The share of rows above 0 (`share_above_0`) is 0.539, 0.497, 0.401 and 0.313. Losses push down more than they pull up, and wins the reverse.
- **It is local.** With λ = 0.98, the variance inside matches is 22 times the variance between match means (`within_match_var` 0.02964 against `between_match_var` 0.001331). The signal therefore comes mostly from what happened to Φ in the ticks after each decision, not from the match's final place. With λ = 1.0 the ratio is 0.50 (`by_lambda.1.0`), so a place-only signal would be dominated by match outcome. That is the outcome-weighted NLL problem in another form, and it is why λ stays at the league's 0.98.
- **It is sparse.** Φ changes between 5.7% of consecutive decision pairs (`decisions_followed_by_a_phi_change`). Kills, stars and lives are rare events, and most decisions get credit only through the λ-decayed trace.
- **It brings new information.** These are outcomes of our own decisions against the official field, which the league never trained against. No other bot's actions are labels.

**Limits.**

- The logged decisions are argmax, not samples from \(\pi_\text{league}\). The ratio is therefore not an importance weight, and the surrogate is a trust-region policy-improvement heuristic, not an unbiased estimate of improvement.
- On a confident decision with \(\pi_\text{league}(\text{logged}) \approx 1\), \(r\) cannot rise much, so a positive \(a\) adds little there. A negative \(a\) can lower it.
- With 231 matches and Φ as the only critic, \(A\) carries the noise of the other seats' play: the raw sd is 0.178 (`by_lambda.0.98.raw_train_std`).

This is why play decides, not the surrogate.

`objective: "nll"` is still available and is the place-weighted NLL of the first two flies.

## Selection and acceptance

**Held-out gain.** After each epoch the trainer measures, on the 46 held-out matches (22,446 rows including place 4),

\[
G = \operatorname{mean}_\text{holdout}\big[(r - 1)\, a\big]
\]

This is the unclipped surrogate's improvement over the league weights: the first-order term of the performance-difference identity (Kakade and Langford 2002), the quantity TRPO and PPO maximise. At epoch 0, \(r = 1\), so \(G = 0\) exactly (`tests/test_finetune_outcome.py`, `test_gain_is_zero_at_the_league_weights`). It is a cheap proxy for one reason: it uses matches the update never saw. It is not an estimate of place, for the reasons under Limits above.

An epoch is a **candidate** only if \(G > 0\) and its holdout NLL is not 5% above the start. The 5% cap is unchanged and is still a drift guard. At most `screen.max_candidates` (3) candidates are kept, highest \(G\) first. Holdout NLL, KL and agreement are logged as diagnostics, but none of them can make an epoch a candidate. `holdout_changed` is \(1 - \text{agree}\). `holdout_changed_adv` is the mean \(a\) of the logged decision on the rows whose argmax changed; a negative value means the changes moved away from decisions that went badly. `test_a_lower_holdout_nll_alone_is_not_a_candidate` checks the warm-fly failure directly. On rows where the holdout NLL falls but \(G < 0\), the advantage objective keeps epoch 0, and the NLL objective picks a later epoch.

**Play screen.** The candidates are played against the league weights on `screen.seeds` (200) **dev** seeds in the calibration pool, with one shared league arm. The function is `finetune.screen`, which runs `evaluate.play_arms` and `evaluate.summarize`, with the estimator of `docs/tank/EVALUATION.md` section 11. The rows go to `screen_rows.jsonl` as seeds finish. The screen uses dev because `tank/v10/splits.py` marks dev "tuning … reusable, never confirmatory", and choosing among epochs is tuning. The validation seeds then confirm on seeds the choice never saw. The trainer refuses a screen on validation or test (`check_screen`).

The **verdict** is `candidate` only if the lowest paired delta among candidates with 0 errors, faults and forfeits is below `screen.max_delta` (0). Then `weights/latest.bin` is that epoch and `finetune.json` `confirm` holds the 1200-seed command. Otherwise the verdict is `keep_league`. In that case there is no `latest.bin` and no export, and `finetune.sbatch` exits 0 with the base league weights unchanged. A run with no candidate at all is also `keep_league`, without playing.

**What the screen can and cannot do.** Data: `warm_run.json` `derived.detectable`, from the warm chunk's per-seed sd of 0.245.

- At 200 seeds the se is 0.0173. A candidate as bad as the warm chunk (true delta +0.03) passes a single-candidate screen with probability about 4%.
- A candidate equal to the league passes about half the time, and more often when three candidates are tried.
- The screen is therefore a filter against clearly worse candidates and a play-based choice among epochs. The winning screen delta is biased low by that choice. **It is not the acceptance test.**

**Acceptance is unchanged:** 1200 validation seeds against `a9759ab1`, with one-sided 95% ub < 0. At that size the se is 0.0071, ub < 0 needs an observed delta below −0.0116, and 80% power needs a true delta of about −0.0176 place. A candidate exactly as good as the league passes 5% of the time. One that is 0.005 place worse passes under 1% of the time (Φ(−2.35)). It is that bar, not the screen, that stops "slightly worse" from being tipped.

## The trainer schedule

The warm fly spent its run against the KL ceiling: five undos in three epochs (`warm_run.json` `reported.kl_undone`). With the penalty fixed at 0.8, the only response to KL above target was the hard ceiling, which undoes a step and cuts the rest of the schedule by 1.5. The schedule therefore shrank by a factor of five in three epochs.

The third fly adds a **proportional KL controller** (Ziegler et al. 2019, "Fine-Tuning Language Models from Human Preferences", the adaptive KL coefficient). After every kept step:

\[
\beta \leftarrow \operatorname{clamp}\Big(\beta\,\big(1 + K\,\operatorname{clip}\big(\tfrac{\mathrm{KL} - \text{target}}{\text{target}}, -0.2, 0.2\big)\big),\ 0.8,\ 16\Big), \qquad K = 0.1
\]

(`finetune.kl_control`; `update.kl_adapt` 0.1, `kl_coef` 0.8 as the floor, and `kl_coef_max` 16.)

- β moves by at most 2% per step, so it follows the KL trend rather than single minibatches.
- β never drops below 0.8, so the penalty is never weaker than in the first two flies.
- Reaching the cap of 16 would take about 150 consecutive steps at least 20% above target (1.02¹⁵⁰ ≈ 19.5).

**The drift guards are unchanged:**

- `kl_target` 0.003;
- the 0.0045 ceiling with undo, ÷1.5 backoff and stop after 4 cuts;
- the 5% holdout-NLL cap;
- `lr` below the league's 3e-4.

The controller can only add penalty, so it cannot let the actor drift further than the warm fly could.

Mechanics check: `docs/tank/traces/2026-12-02_finetune_warm/standin_run.json`, a random stand-in actor on all 231 matches. In epochs 4 to 8 the holdout KL stayed at 0.0029–0.0031 while β moved between 0.87 and 1.19. Over 680 steps no step was undone (`log`, `kl_undone`). This says nothing about how `a9759ab1` will behave, which is why the hard ceiling stays.

The rest of the schedule is the warm fly's:

- peak 1e-4 with a one-epoch warmup;
- a cosine to 1e-5;
- at most 8 epochs, 1024-row full minibatches;
- patience 2, now counted on \(G\).

## What the third fly can and cannot show

- `finetune.json` `verdict` is `keep_league`, `candidate`, or `screen_pending` if the screen died. Resume a dead screen with `--screen-only`; it reuses `screen_rows.jsonl`.
- **`keep_league` is a valid outcome.** It means that either no epoch had a positive held-out gain or no candidate beat the league weights on dev seeds. The base league weights stay unchanged, and the run leaves only diagnostics.
- **`candidate` is not a tip.** It means a candidate is worth the 1200-seed validation run. Only `ub < 0` in that run says the fine-tune plays better than `a9759ab1`.
- Whatever the verdict, `holdout_gain_after`, `holdout_changed_adv_after` and `advantage.train_by_place` describe what the update did. Holdout NLL and agreement describe how far it moved from MAIN v12.

## What was checked for the third fly

- `python3 -m unittest discover -s tank/v10/tests -t .` passes.
- `tests/test_finetune_outcome.py` covers:
  - Φ and u from boards;
  - refusal of a board that disagrees with `me.score`;
  - `advantages` against hand-computed `gae`;
  - every official board in the first 12 matches;
  - the controller's step, floor and cap;
  - the refused objective, controller and screen settings, including a validation or test screen and `max_delta` > 0;
  - \(G = 0\) at the league weights;
  - candidates for better outcomes;
  - no candidate from a lower NLL alone;
  - place-4 rows in the update;
  - a candidate equal to the league kept as `keep_league` after real play, with the screen resumed from its rows;
  - the lowest clean delta below 0 becoming `latest.bin` with the `confirm` command;
  - a tampered candidate refused;
  - `run` end to end on six real official matches.
- `tests/test_finetune.py` checks:
  - the third-fly config: objective advantage, dev screen, the unchanged KL and NLL knobs, and the new `run`;
  - that the sbatch exits before export unless the verdict is `candidate`.
- `standin_run.json`: `run` and the screen on all 231 matches on CPU in 92 s plus 11 s for an 8-seed screen. `--screen-only` reproduced the verdict from the rows file in 1.4 s.
- No farm job, no GPU job and no third fly were started by the commit that added the third-fly design (job `146788` ran afterward on 2 Dec 2026; see `docs/tank/REPORT.md`).
