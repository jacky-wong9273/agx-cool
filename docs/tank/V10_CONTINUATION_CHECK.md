# v10 continuation: the failed in-run check, reviewed, and the play check that replaces it

Date: 4 Dec 2026. Checkout: `a7547537f42d05f51e22346f78e53325229cd082` on `cursor/tank-v10-finetune-paradigm-review-1ea0`, the tip of [#255](https://github.com/jacky-wong9273/agx-cool/pull/255). Scope: Multiplayer Tank Battle (`tank-3-melee`, `rsi-tank-3.1`), tank v10 only.

This page reviews the in-run check of `docs/tank/V10_FINETUNE_PARADIGM.md` section 11.4, which stopped `runs/continue_2026-12-03/` at iteration 240. It then fixes, before any further run, the check that replaces it. Nothing here resumes, evaluates, exports or tips that run. No GPU job was started.

## 0. Answer

1. **Implemented and applied correctly.** The check computed the pre-registered statistic with the pre-registered rule, and the run stopped as designed (section 2).
2. **Misspecified, and badly underpowered.** The statistic did not measure the policy MAIN plays, and its error was mostly an estimated baseline (section 3).
   - About 99% of the frozen seat's lead at the start comes from loadouts: it plays boost, and four in five learner seats play another one.
   - Switching the learners from sampling to argmax, with the same weights, moves the statistic by as much as the failed run's whole difference.
   - At the league's own late rate of improvement, the check had about 7% power (section 4).
3. **The near miss is not evidence of a gain.** The window sits at the start's own value, measured independently on 2,000 dev tables; the baseline read about 1.25 se high (section 5).
   - This is not applied to the failed run. It stays failed, is not resumed, and is not exported.
4. **Replacement: a pre-registered play check on the training path.** It plays the weights as exported (boost, argmax) against the start, paired on the same dev seeds (section 6).
   - Primary reading: head to head. Harm guard: the bar's calibration pool.
   - Interim looks can only stop the run; only the final look can pass. Weights no better than the start pass with probability at most 5%.
   - It is implemented in `tank/v10/playcheck.py`, run by `tank/v10/train.py` at the looks and at the end, and required by `tank/v10/guard.py` for any run from trained weights (section 7).
5. **Trace fine-tuning stays unidentified for argmax exports, so the check cannot sit there** (section 8).
   - A check reads a candidate; it cannot create a gradient that argmax traces do not contain. The check therefore sits on the continuation, the path that can move the policy.
   - The fine-tune's dormant sample path gets the same check, on one candidate. The best-of-three screen is retired.
6. **No fly is ready** (section 9).
   - At the late league's rate on the calibration pool, a continuation within the documented budget of 3×10⁸ decisions has about 15% power on the unchanged bar.
   - 80% power would need about 3,900 late-league iterations.
   - No new continuation config or sbatch path is shipped. The 1200-seed validation bar against `a9759ab1…` stays the tip bar: a passed play check is necessary, not sufficient.

## 1. Sources

| Short name | Path | What |
|---|---|---|
| run record | `docs/tank/traces/2026-12-04_continuation_check/run_reported.json` | `runs/continue_2026-12-03/run.json` as reported from the farm's Windows snapshot (`source`), and arithmetic on it (`derived`). The run directory is not in the repository. |
| measurements | `docs/tank/traces/2026-12-04_continuation_check/measure.json` | Matches played for this review on dev seeds: `E1_frozen_tables`, `E1_contrasts`, `E2_paired`, and the actor receipts `actors`. |
| design | `docs/tank/traces/2026-12-04_continuation_check/design.json` | Every derived number on this page, from the two files above. |
| file list | `docs/tank/traces/2026-12-04_continuation_check/what.md` | Files, actors, dev indices, and how to reproduce. |
| paradigm | `docs/tank/V10_FINETUNE_PARADIGM.md` sections 6.6, 10, 11 and 12 | The continuation's recipe and the old check, the closed knob and terrain levers, and why argmax traces are unidentified. |

Dev index `i` is match seed `121,000,000 + i`. This review played dev 10000–13399 and nothing else. The four actors are our own league exports, recovered byte for byte from their receipt commits (`measure.json` `actors`):

- `it1100`: `243461ee…`;
- `it2123`: `786d222c…`, live v11;
- `league`: `a9759ab1…`, iteration 7340, 2,000,107,094 decisions, live v12;
- `v13`: `582b829e…`, live MAIN v13, export `3f7fbae5…`.

## 2. What ran, and whether the check was applied correctly

All figures in this section come from `run_reported.json` `run`.

- **The run.** `tank/v10/config.continue.json` at `a7547537`, preflight passed with no waivers, on `gpu-4080-401` with 4 workers.
  - It made a weights-only start from `a9759ab1…`, with the league critic from iteration 7340.
  - It stopped at iteration 240 after 18,200 s, 65,654,851 decisions and 49,664 matches.
  - `check_failed` is true, and `latest.bin` is `9938f7bf…`.
  - `absent` lists `val_vs_league*.json`, `field_vs_league*.json` and `tank_v10_export.js`: nothing was evaluated or exported.
- **The check, as pre-registered** (paradigm 11.4). The statistic is the frozen seat's pairwise utility `u` at `frozen` tables.
  - Baseline: iterations 1–40, critic only.
  - Window: iterations 141–240.
  - Pass if `window − baseline < −1.645 se`, with se from the two periods' per-table variances.
- **The record** (`run.check`):

  | Period | Iterations | Tables | Mean `u` |
  |---|---|---|---|
  | Baseline | 1–40 | 1,055 | 0.3722 |
  | Window | 141–240 | 3,262 | 0.3339 |

  The difference is −0.0382 with se 0.0240, so z = −1.593 against the −1.645 required. The threshold is −0.0395, missed by 0.0012.
- **Recomputed.** `derived.recomputed` gives the same diff and z from the reported means and table counts. The rule, the window, the z and the warm-up match the paradigm and the config. The trainer stopped the run, wrote `check_failed`, and `continue.sbatch` exits 0 on it.
- **Tables per iteration.** The baseline averaged 26.4 frozen tables per iteration and the window 32.6, against the 32 pre-registered (`derived.tables_per_iteration`).
  - Before the first snapshot, `past` tables become `self` tables (`tank/v10/league.py` `table`).
  - Self tables have four learner seats, so an iteration of fixed decisions holds fewer matches.
  - This is as coded, not a defect. It is one reason the baseline was small.

So the check did what it was written to do. The rest of this page is about whether what it was written to do was right.

## 3. What the old statistic measures

E1 plays frozen tables exactly as `league.py` builds them: three learner seats and one frozen seat playing boost and argmax. It uses dev indices 10000–11999, with the same seat position, loadouts and rule variants per index in every condition, so conditions are paired table by table. In every condition both the learners and the frozen seat play the start weights `a9759ab1…`.

| Condition (`measure.json` `E1_frozen_tables`) | Learners play | Mean `u` of the frozen seat | Frozen place |
|---|---|---|---|
| `start_sample_random` (as in the run's warm-up) | sample, random loadouts | 0.3395 ± 0.0156 | 1.99 |
| `start_argmax_random` | argmax, random loadouts | 0.3022 ± 0.0159 | 2.05 |
| `start_sample_random_t0.8` | sample at temperature 0.8 | 0.3212 ± 0.0158 | 2.02 |
| `start_sample_boost` | sample, boost | 0.0035 ± 0.0167 | 2.49 |
| `start_argmax_boost` | argmax, boost (MAIN's own form) | 0.0107 ± 0.0166 | 2.48 |

Paired contrasts (`E1_contrasts`, `design.json` `old_statistic_decomposition`):

| Contrast | What changes | Difference in `u` | z |
|---|---|---|---|
| `loadout_boost` | learners on boost instead of a random loadout | −0.336 ± 0.022 | −15.0 |
| `sampling_off` | learners argmax instead of sampling, same weights | −0.037 ± 0.022 | −1.70 |
| `sharpening_t0.8` | learners at temperature 0.8, same weights | −0.018 ± 0.022 | −0.83 |
| `sharpening_t0.9` | learners at temperature 0.9 | +0.001 ± 0.021 | +0.05 |

What follows:

- **It reads loadouts MAIN does not play.**
  - `league.py` draws each learner seat's loadout from `SKILLS` = shield, boost, cloak, repair, pierce, so one learner seat in five plays boost.
  - The frozen seat's 0.34 lead at the start is almost all boost against the other four: with boost learners it is 0.004.
  - A continuation that only learned to play its weaker loadouts better would lower `u` without changing what MAIN ships.
- **It reads how the learners play, not only what they learned.** Turning sampling off, with no change of weights, moves `u` by −0.037. The failed run's difference was −0.038.
  - The continuation's entropy coefficient is a constant 0.002, so a run that only sharpened its sampling would show up here as a gain.
  - The argmax export would not change.
  - The paradigm named this caveat (11.4, "part of a gain can be sharpening") but did not size it.
- **Its error was mostly the baseline.** The test was unpaired: 1,055 baseline tables against 3,262 window tables on different train seeds. 76% of se² came from the baseline (`derived.variance.share_of_se2_from_baseline`).
- **The window read drifting weights.** Rollouts of iteration `i` are played by the weights after `i − 41` actor updates, so the window read weights 100–199 updates in. Under linear growth that is about 75% of the effect at `latest.bin` (`derived.window_reads_drifting_weights`).

## 4. Power of the old check

The league's own history gives the rate at which more of the same training moves each statistic. Each pair below plays the newer weights against the older ones (`E1_contrasts.league_*` for the old statistic, `E2_paired.*_vs_*` for the play readings; `design.json` `league_history`).

| Span | Iterations | Old statistic `u` | Head to head, place | Calibration pool, place |
|---|---|---|---|---|
| 1100 → 2123 | 1,023 | −0.102 ± 0.030 | −0.049 ± 0.034 | −0.033 ± 0.014 |
| 2123 → 7340 | 5,217 | −0.168 ± 0.030 | −0.259 ± 0.030 | −0.026 ± 0.013 |
| per 1,000 iterations, late span | | −0.032 | −0.050 | −0.0049 |

In the late span, 200 actor updates move the old statistic by −0.0065 at `latest.bin`, or −0.0048 averaged over the window. Against the check's se of 0.024 and threshold of −0.0395, that gives 7.4% power. Reaching the threshold at that rate takes about 1,224 iterations (`design.json` `old_check_power_at_the_late_league_rate`).

The paradigm sized the check for "each learner about 0.02 better" pairwise (11.4). That threshold, −0.041 in `u` over the window, is about six times what the late league's rate gives in 200 updates (−0.0065). Even a continuation that learned exactly as fast as the late league would almost surely have failed this check.

## 5. What the near miss justifies

- **As a test.** One-sided p = 0.056, and the likelihood ratio of "true difference = observed" against "no change" is 3.6 (`derived.power`). If the true change equalled the observed, a repeat would pass 48% of the time. That is weak evidence either way.
- **Against independent data.** E1 `start_sample_random` measures the same statistic for the start weights, in the warm-up's conditions, on 2,000 other tables: 0.3395 ± 0.0156 (`design.json` `old_statistic_at_the_start`).

  | Comparison | Difference | z |
  |---|---|---|
  | Run baseline − that value | +0.033 | +1.25 |
  | Run window − that value | −0.006 | −0.28 |
  | Window − the pooled start (baseline and E1 together) | −0.017 ± 0.017 | −0.99 |

  So the near miss is explained at least as well by a baseline that read high as by learning. The per-table variances agree (0.460 in the run, 0.489 on dev), so the comparison is like for like.
- **What it does not justify.**
  - Resuming, re-reading or exporting the failed run: the standing rule holds, and `continue.sbatch` exits 0 on `check_failed`.
  - Loosening 1.645.
  - Applying any part of this page's revised design to that run. Its `latest.bin` was not played for this review.
- **What it does justify.** Asking whether the check was the right instrument. The answer above comes from sections 3 and 4: measurements of the start weights and of the league's history, independent of the failed run's outcome. The same review would reach the same design had the run passed by 0.001. A pass would itself have been weak evidence, since sampling alone moves the statistic by 94% of the threshold.

## 6. The play check

### 6.1 What it has to measure, from first principles

1. **The policy that ships**: argmax with boost, as MAIN plays it. Not sampling, and not other loadouts.
2. **Against the start, paired.** Both arms play the same seeds and seat rotations with the same estimator as the tip bar (`evaluate.play_arms` and `summarize`).
   - Play is deterministic, so the start against itself reads exactly 0. `E2_paired.identity_field` shows delta 0 and sd 0 over 50 seeds.
   - With no baseline to estimate, the baseline variance of section 3 is gone.
3. **The weights at the decision.** Each look writes the weights it reads (`weights/look_<iteration>.bin`) and records their sha256. A pass requires `latest.bin` to be the final look's weights.
4. **Seeds no one has used for anything else.** The check reads dev seeds, never validation or test, which belong to the bar.

### 6.2 Readings

- **Head to head (primary).** The start takes all three opponent seats: the same table as `evaluate --field` with the start as the field. Self-play optimises against copies of itself, and this is where it shows.
  - From 2123 to 7340 it moved 0.43 sd per seed, against 0.095 on the pool (`design.json` `league_history.sensitivity_2123_to_7340_in_sd_per_seed`).
  - Its rate was steady: −0.048 and −0.050 place per 1,000 iterations in the two spans.
- **Calibration pool (harm guard).** This is the bar's pool. Its rate fell from −0.032 to −0.0049 per 1,000 iterations: the league already places about 1.11 there and wins about 90% (`E2_paired.league_vs_it2123_calibration.place`, `win_rate`). It can show harm, but it is too flat to be the primary reading.
- **Not field transfer.** 7340 beats 2123 head to head by 0.26 place, yet live v12 against v11 reads +0.061 ± 0.194 (paradigm 11.1). Head-to-head gains need not reach the field. That is why a pass sends a run to the bar and never replaces it.

### 6.3 Looks and decisions

- Interim looks are at iterations 240, 480 and 720 (`looks`). The final look is at the end of the run: the config's `iterations` or the decision cap, not `--iterations` or `max_hours`.
- **An interim look stops the run** when any of these holds:
  - a reading is worse than the start by `harm_z` = 2.576 se;
  - a match had errors, faults or forfeits, or a seed is missing;
  - from `futility_from` = 720, the head-to-head delta is not below 0.
- **The final look passes** only when all of these hold:
  - head-to-head `ub < 0` at z = 1.645;
  - pool `lb ≤ 0` at z = 1.645;
  - every match is clean.

  Otherwise it fails.
- A stop or a fail writes `check_failed` to `run.json`. Such a run is never resumed and is not evaluated or exported.
- **Error control.** Only one look can pass, and it is a one-sided 5% test, so weights no better than the start pass with probability at most 5% whatever the interim looks did.
- **Why 2.576 at interim looks.** Every look reuses the start's rows, so the looks share part of their noise. Three interim harm tests at 1.645 on a flat pool would stop about one learning run in eight for nothing (13%). At 2.576 that falls to about 1.4%, and a run that is getting worse still stops early (table below).
- **Why futility at 720 only.** If the gain grows linearly to the late rate, the head-to-head delta at 720 is below 0 with probability 0.96 at 1,000 seeds (`revised_check_and_bar.head_to_head_by_seeds.1000.futility_loss_at_720_if_linear`). An earlier futility look would cost more power.

### 6.4 Sizes and seeds

| Head-to-head seeds | se | Power at the late rate (−0.048 over 960 updates) | Effect for 80% |
|---|---|---|---|
| 400 | 0.030 | 0.48 | −0.075 |
| 600 | 0.024 | 0.62 | −0.061 |
| **1000** | **0.019** | **0.81** | **−0.047** |
| 1500 | 0.015 | 0.92 | −0.039 |

Source: `design.json` `revised_check_and_bar.head_to_head_by_seeds`, with sd 0.600 from `E2_paired.league_vs_it2123_field`.

1,000 seeds is the smallest size in the table with 80% power at the late rate. The pool reading uses 400 seeds: sd 0.270, se 0.0135.

The plan was simulated with every look and every decision. Each look's delta grows linearly with actor updates at the given rate. Each look's noise has a part shared with every other look, because the start's rows are reused. The shared part is 0.07 head to head and 0.55 on the pool, taken from the measured arms (`design.json` `plan_operating_characteristics`, 400,000 draws):

| True rates (head to head, pool) | Pass | Stopped for harm | Stopped for futility | Mean iterations |
|---|---|---|---|---|
| no change (0, 0) | 0.026 | 0.028 | 0.48 | 850 |
| late league (−0.050, −0.0049) | 0.75 | 0.010 | 0.038 | 984 |
| late head to head, pool flat | 0.73 | 0.014 | 0.038 | 982 |
| half the late head-to-head rate, pool flat | 0.27 | 0.016 | 0.18 | 939 |
| worse at the late rates | 0.000 | 0.30 | 0.67 | 698 |

With the shared part at 0.9 for both readings, no change passes 4.8% of the time and the late league 79%. With interim harm at 1.645, the late league passes 69% and a flat pool stops 13% of learning runs.

Seeds:
- head to head: dev 15000–15999;
- pool: dev 16000–16399;
- fine-tune check: dev 17000–17599 and 18000–18399.

These are disjoint from each other, from this review's dev 10000–13399, and from dev 0–199, which the earlier screens and the stage-1 gate used. `tank/v10/tests/test_continue.py` checks the overlaps.

### 6.5 Cost

A look plays 4,000 head-to-head matches and 1,600 pool matches for the candidate. The head-to-head time is taken at the training rollout's rate, which is an upper bound. The pool time is the warm fly's evaluate, scaled from 2 workers to 4. A look takes about 0.71 hours, and the start's arm is played once at the same cost.

1,000 iterations take about 21.1 hours at the failed run's 75.8 s per iteration, so a full run with four looks takes about 24.6 hours. That is inside `max_hours` 36 (`design.json` `farm_cost`).

### 6.6 The plan

This is the plan a continuation from `a9759ab1…` carries. A 40-iteration critic warm-up makes the final look read 960 actor updates. `run.iterations` is 1000, which at 273,562 decisions per iteration stays under the 3×10⁸ cap, and the run uses train seed 0, which no run has used. `tank/v10/tests/test_continue.py` parses the block below and checks it with `guard.check_config`.

<!-- play_check plan -->
```json
{"split": "dev", "z": 1.645, "harm_z": 2.576, "looks": [240, 480, 720], "futility_from": 720, "head_to_head": {"first": 15000, "seeds": 1000}, "pool": {"first": 16000, "seeds": 400, "pool": "calibration"}}
```

The frozen-seat statistic stays in `log.jsonl` and in each look's record, as `frozen_seat_diagnostic` with `"decides": false`. It decides nothing.

## 7. Where the check lives

- **`tank/v10/playcheck.py`.**
  - `check_plan` validates a plan: split dev or smoke, z ≥ 1.645, `harm_z` ≥ z, disjoint seeds inside the stream, looks after the warm-up and before the end, and futility on a look.
  - `reading` plays one reading. The start's rows are played once per run and resumed.
  - `decide` applies section 6.3.
  - `look` writes `check/look_<tag>.json` with both readings, the decision, and the sha256 of the candidate and the start.
- **`tank/v10/train.py`.**
  - A run with `play_check` looks at each planned iteration and at its end, saves before and after each look, and stops on `stop` or `fail`.
  - A job that dies during a look resumes it and plays only what is missing.
  - `run.json` carries `play_check` (status and looks) and `check_failed`.
  - A failed run is refused on resume.
- **`tank/v10/guard.py`.**
  - A run with `init_from` and a frozen share must carry a valid `play_check` and a critic warm-up of at least one iteration.
  - `continuation.check`, the frozen-seat check, is refused as retired, so `config.continue.json` cannot start a new run.
  - `play_check` without `init_from` is refused.
- **`tank/v10/continue.sbatch`.**
  - With its defaults it still exits 0 at once on the failed run.
  - It evaluates only when `play_check.status` is `passed` and `latest.bin` is the final look's weights.
  - A run cut by `max_hours` before its end prints that it should be resubmitted.
  - The bar and the `--field` reading after a pass are unchanged.
- **`tank/v10/finetune.py`**: section 8.

## 8. The fine-tune path

- **Argmax exports.** Every live export so far, v13 included, is argmax. Its traces show only the option taken, so they identify no direction to move, and the trainer refuses to update on them (paradigm 6.6, `finetune.identification`).
  - With no update there is no candidate, and a check has nothing to read.
  - A check cannot create the counterfactual such traces lack.
  - So the check that can move the policy is the continuation's (sections 6 and 7), not a trace fine-tune's.
- **Sample exports (dormant).** No live export is registered as `sample` in `tank/v10/official.py` `LIVE_ACTORS`, so this path has not run since the third fly. Its old screen read up to three epochs on 200 dev seeds and kept the best. That choice is biased toward luck: the expected minimum of three null screens is −0.0129, and the advantage fly's chosen −0.0125 sits at it (`docs/tank/traces/2026-12-03_finetune_review/review.json` `flies.adv_selection`). The new procedure:
  - The fine-tune keeps one candidate, chosen on the held-out traces rather than on play.
  - `finetune.check` reads that candidate once with the same play check and no interim looks, in the export's own loadout and mode.
  - The plan is `config.finetune.json` `check`: head to head on dev 17000–17599 (600 seeds, se ≈ 0.024, 80% power at −0.061) and the pool on dev 18000–18399.
  - On a pass the candidate becomes `latest.bin` with verdict `candidate`. Otherwise the verdict is `keep_league`.
  - A config with a `screen` block is refused as retired.
  - At 4 workers the check takes about 1.1 hours: 4,800 head-to-head and 3,200 pool matches, at the rates of section 6.5. The old screen's 3,200 pool matches took about 0.6 hours. The first fly trained in about 23 seconds (`docs/tank/traces/2026-12-01_finetune_first/first_run.json` `seconds_about`), so the 4-hour `finetune.sbatch` holds the check.
- The bar after either path is unchanged.

## 9. Is a new continuation fly justified? No.

- **The bar is what a continuation has to clear, and it is nearly flat.** On the calibration pool the late league moved −0.026 ± 0.013 place over 5,217 iterations, −0.0049 per 1,000 (`E2_paired.league_vs_it2123_calibration`).
  - At that rate, 960 actor updates give −0.0047.
  - The bar's se at 1,200 seeds is 0.0078 (sd 0.27), so its power is 15%.
  - 80% power needs −0.019. At the late average rate that is about 3,900 iterations: about 1.1×10⁹ decisions and 83 hours of training (`design.json` `revised_check_and_bar.bar`).
  - The rate is an average over 2123–7340 and fell between the two spans, so after 7340 it is likely lower.
- **The documented budget is 3×10⁸ decisions and 36 hours** (paradigm 11.3, condition 6).
  - A continuation flown now within it would pass the play check about 75% of the time, and then fail the bar about 85% of the time.
  - That costs about 25 hours of training plus the bar's evaluation to learn what the league's history already shows.
- **Not shipped.** There is no `config.continue2.json` and no new sbatch default. `tank/v10/config.continue.json` stays as the record of what flew, and the guard refuses it for any new run. `continue.sbatch` with its defaults exits 0.
- **What would justify a fly**, each needing its own review:
  1. A decision to fund a continuation long enough for the bar to see the late rate, about 4,000 iterations or more. That is several 48-hour jobs resuming one run directory, with this plan's looks spread over it. This is a budget decision, not a statistical one.
  2. A lever that changes what the simulator trains against, with evidence that it moves the pool reading (paradigm 11.4). The knob and terrain levers stay closed (paradigm sections 10 and 12); nothing here overturns them.
- **Since this review.** Jacky funded the first option. `docs/tank/V10_CONTINUATION_RESUME.md` fixes its budget (4,000 iterations, 80.3% bar power at the late pool rate), this plan's looks spread over the longer run, and its 48-hour jobs. It ships `tank/v10/config.continue_funded.json`. The tip bar, the play check's z and harm z, and its rules are unchanged.

## 10. What changed, and what did not

Changed:

| File | Change |
|---|---|
| `tank/v10/playcheck.py` (new) | The plan, the readings, the decision and the look record. |
| `tank/v10/train.py` | Looks at the plan's iterations and at the end; `play_check` in `ckpt.pt` and `run.json`; resume inside a look; the frozen-seat check is a diagnostic only. |
| `tank/v10/guard.py` | `play_check` required for runs from trained weights; `continuation.check` refused as retired; warm-up of at least one iteration. |
| `tank/v10/continuation.py` | Docstring only: the frozen-seat statistic is a diagnostic. |
| `tank/v10/finetune.py`, `config.finetune.json`, `finetune.sbatch` | One candidate and the play check; the screen is retired; `--check-only` replaces `--screen-only`. |
| `tank/v10/continue.sbatch` | Reads `play_check`; evaluates only the final look's weights; resubmit message for a cut run. |
| Tests | `test_playcheck.py` (new); `test_continue.py`, `test_finetune.py` and `test_finetune_outcome.py` updated. |

Not changed:

- `runs/continue_2026-12-03/`: not resumed, not resubmitted, not evaluated, not exported;
- `tank/v10/config.continue.json`;
- the tip bar: 1200 validation seeds, calibration pool, `ub < 0` against `a9759ab1…`;
- the export seat bars: 5.0 s, 50 ms, 1.0 s;
- the learning-rate cap, `0 < lr < 3e-4`;
- `tank/runscript.js` and `SPLIT_LOCK.json`;
- `evaluate.py` and `league.py`;
- model initialisation. It was not touched: the critic's value head stays N(0, 0.01²);
- official MAIN and TEST. Nothing is tipped.

## 11. Risks that stay

- **A head-to-head gain may not reach the field.** The league's own history shows this (section 6.2). The bar is the guard; the play check only stops runs that do not learn.
- **The rates are averages from two spans of one league.** A continuation with a fresh optimizer, constant entropy and a frozen share may learn faster or slower. The power figures assume the late average.
- **The looks reuse their seeds.** The simulation models the shared start arm. How alike successive candidates play is unknown, so the shared part is given at 0.07, 0.5 and 0.9; the type-I bound does not depend on it.
- **Farm cost is estimated.** Head-to-head matches are taken at the training rollout's rate, and pool matches from the warm fly at 2 workers scaled to 4.
- **The fine-tune check has never run on the farm.** Its path stays dormant until a sample export is live.

## 12. Reproduce

```bash
git checkout cursor/tank-v10-continuation-check-b5e0
python3 docs/tank/traces/2026-12-04_continuation_check/reported.py
python3 docs/tank/traces/2026-12-04_continuation_check/measure.py --workers 4   # after the git fetch in its docstring; about 1 hour on 4 CPUs; resumes
python3 docs/tank/traces/2026-12-04_continuation_check/design.py
python3 -m unittest discover -s tank/v10/tests -t .
```
