# v10 official-trace fine-tune: review and a revised paradigm

3 December 2026. Written on `cursor/tank-v10-finetune-paradigm-review-1ea0`, which starts at `71d5d7c` (the tip of PR #246). This document was committed before any trainer or evaluate change on that branch. Nothing here was trained, exported, tipped or played on the farm.

## Answer first

1. **The three flies could not have improved the actor, because the official traces hold no information about any decision other than the one the actor made.**
   - MAIN plays the argmax export, so every logged decision is the base actor's own top choice.
   - Measured agreement of `a9759ab1` with the v12 traces was 0.999946 on held-out rows and 1.0 on train rows (`warm_run.json` `reported.holdout_agree_before`, `reported.train_agree_before`), and 0.999955 in the third fly (`adv_fly.json` `reported.holdout_agree_before`).
   - Under that logging, three things follow:
     - The true advantage of every logged decision is exactly zero.
     - The Φ-GAE "advantage" the third fly trained on is, in expectation, an error of Φ as a value function, and it depends only on the state.
     - The ratio `π/π_league` in the surrogate is not an importance weight.
   - NLL on these rows is self-imitation. The advantage objective is self-imitation weighted by Φ's error. Neither can tell a better policy from a worse one (section 4.1).
2. **The play readings agree with "no effect".**
   - Of the four 200-seed readings, one is below zero, and their mean is +0.012 (worse).
   - The −0.0125 that selected the v13 weights is what the best of three no-effect screens reads on average: −0.0129, with a chance of about 0.50 (section 4.2).
3. **Live data cannot settle it at the current rate.**
   - v13 minus v12 live mean place is −0.023 ± 0.101.
   - Seeing a 0.1-place difference needs about 1,445 matches per arm, which is five days of every match per arm (section 2.2).
4. **Revised paradigm: official traces are a measurement, not a gradient.**
   - They serve for provenance (the live export is the actor we think it is), monitoring (live place with error bars) and diagnosis (where places are lost).
   - Learning stays in the simulator, starting from the live actor, and only after it is measured that simulator training still improves.
   - The trainer refuses a fine-tune it cannot identify and writes an audit instead (section 8).
5. **Success test.**
   - The tip bar is unchanged: 1200 validation seeds, calibration pool, `ub < 0` against `a9759ab1…`, clean.
   - A pre-registered head-to-head reading is reported next to it.
   - Live play is a non-inferiority monitor (section 6.4).

## 1. Sources and how they are cited

| Short name | Path |
|---|---|
| `review.json` | `docs/tank/traces/2026-12-03_finetune_review/review.json`, written by `review.py` in the same directory (`what.md` there lists the keys) |
| `adv_fly.json` | `docs/tank/traces/2026-12-03_finetune_review/adv_fly.json`: the third fly as reported in the 3 Dec brief |
| `warm_run.json` | `docs/tank/traces/2026-12-02_finetune_warm/warm_run.json`: the second fly and its validation chunk |
| `first_run.json` | `docs/tank/traces/2026-12-01_finetune_first/first_run.json`: the first fly |
| v12 window | `docs/tank/traces/2026-12-01_08hkt/` (official MAIN v12, 30 Nov 08:00 to 1 Dec 08:00 HKT) |
| 2–3 Dec window | `docs/tank/traces/2026-12-03_08hkt/`: v13 in `jobs/` and `training/`, v12 in `excluded/v12/` |

A citation such as `review.json` `corpora.v13_2dec.place` is a JSON path in that file. A decision is cited by job id, `training.jsonl` line (line 1 is the metadata record) and tick.

## 2. The traces

### 2.1 Three windows

| | v12, 30 Nov–1 Dec | v12, 2 Dec until 17:40 HKT | v13, 2 Dec 17:45 HKT to 3 Dec 08:00 HKT |
|---|---|---|---|
| `review.json` key | `corpora.v12_1dec` | `corpora.v12_2dec` | `corpora.v13_2dec` |
| matches / decisions | 231 / 109,650 | 117 / 55,609 | 171 / 83,145 |
| places 1/2/3/4 | 50/64/66/51 | 25/30/26/36 | 37/48/45/41 |
| mean place (se) | 2.511 (0.070) | 2.624 (0.105) | 2.526 (0.083) |
| win rate | 0.216 | 0.214 | 0.216 |
| ended at time limit / last standing | 157 / 74 | 77 / 40 | 131 / 40 |
| points at our last decision | 19.5 | 18.6 | 19.2 |

The v13 window has 49 distinct opponents in 171 matches; the v12 1 Dec window has 55 (`field.distinct_opponents`). The field varies a lot by opponent.
- We finish behind `jay-weves` in 0.73 of 22 shared v13 matches.
- We finish ahead of `Attack Only` in 0.74 of 19 (`corpora.v13_2dec.field.by_opponent`).

### 2.2 v13 against v12 on live

- **Mean place.** v13 minus both v12 windows is −0.023, se 0.101 (`place_differences.v13_minus_v12_both`).
- **Same actor, two days.** The two v12 windows differ by +0.113, se 0.126 (`place_differences.v12_2dec_minus_v12_1dec`). Day-to-day field changes are as large as anything a version change has shown.
- **Behaviour.**
  - No command type changed its per-decision share by more than 0.0035 between v12 and v13.
  - Every |z| is below 1.9 (`action_rates.v13_minus_v12_both`).
  - This fits the third fly's held-out change of 2.46% of decisions (`adv_fly.json` `reported.holdout_agree_after` 0.975408).
- **Power.** The per-match place sd is 1.081. Two independent arms need these numbers of matches each for 80% power at one-sided 5% (`live_power.matches_per_arm_for_80pct_power`):

  | Place difference | 0.2 | 0.1 | 0.05 | 0.025 |
  |---|---|---|---|---|
  | Matches per arm | 362 | 1,445 | 5,780 | 23,119 |

  MAIN plays 288 matches a day.

So live data does not say whether v13 is better or worse than v12. This matches the brief: v13 is not proven better than the league weights.

### 2.3 Where places are lost

- **Elimination before the end.** A seat is eliminated before the end when it is not the winner of a `last_standing` match, or when its last decision is more than 40 ticks before the end of a time-limit match with at most one life left (`corpora.*.elimination.rule`).
  - In v13, this holds for 29 of 41 fourth places, 20 of 45 thirds, 13 of 48 seconds and 0 of 37 wins (`corpora.v13_2dec.elimination.by_place`).
  - In the v12 1 Dec window it holds for 40 of 51 fourth places and 0 of 50 wins.
  - Example: job `9abcf09f-f846-4d1e-bff2-731a556668e8`, line 310, tick 707. Our last decision has 1 life and 2 hp; the match ran to tick 1200 and we finished 4th (`corpora.v13_2dec.elimination.example_place_4_time_limit`).
- **Deaths.** Deaths seen per match rise from 1.35 at place 1 to 1.98 at place 4 (`corpora.v13_2dec.deaths.seen_deaths_per_match_by_place`).

Most last places are run-outs of lives, not lost point races. This is a diagnosis for the simulator curriculum and the evaluation tables (section 6.2). It is not a training label.

### 2.4 The outcome signal the third fly trained on

`review.py` recomputes the third fly's advantage with the trainer's own code:
- `official.outcome_track` supplies Φ from the board and `u` from the ranks.
- `ppo.gae` uses a zero critic residual and λ 0.98 per tick.
- `official.split_holdout` makes the 80/20 split by time.

On the v12 window it gives 22,446 held-out rows, the number the fly reported (`advantage.v12_1dec.holdout_rows`; `adv_fly.json` `reported.holdout_rows`). On the v13 window:

- **By place.** The mean normalised advantage is +0.259, +0.096, −0.097 and −0.310 for places 1 to 4 (`advantage.v13_2dec.by_place`). The sign mostly follows the outcome of the match.
- **Persistence.**
  - The autocorrelation is 0.955 at lag 1, 0.599 at lag 10, 0.292 at lag 20 and −0.021 at lag 50 decisions.
  - The integrated autocorrelation time is 29.6 decisions (31.2 on the v12 window).
  - So 16,862 held-out rows are about 569 independent ones; on v12, 22,446 rows are about 719 (`advantage.*.integrated_autocorrelation_decisions`, `holdout_effective_rows`).
- **Predictable from the state alone.** Mean advantage by state, from `advantage.v13_2dec.state_binned_mean_a`:

  | State feature | Value | Mean advantage |
  |---|---|---|
  | Our hp | 1 (12,340 rows) | −0.499 |
  | Our hp | 3 | +0.163 |
  | Seats ahead of us on points | none (we lead) | −0.250 |
  | Seats ahead of us on points | all three | +0.308 |
  | A hit taken this decision | yes | −0.229 |

  A linear fit on nine coarse state features, without the action, explains 11.7% of the held-out variance (7.4% on v12; `advantage.*.state_only_r2_on_holdout`).
- **Two decisions.**
  - Job `3b0cfd76-42e6-445d-a722-38bc866526cc`, line 80, tick 176. We lead 15 to 6, 6 and 4, so Φ = 0.983, but we have 1 hp. The advantage is −0.52 and the match ended 4th (`advantage.v13_2dec.earliest_lead_of_6_with_a_below_minus_half_in_a_3rd_or_4th`).
  - Job `599279d2-4b40-4b42-b15b-21bd3cf8f203`, line 63, tick 130, commands aim, turn, go. This is the most negative held-out v13 advantage, −5.33. The next decision, at tick 161, records a hit from seat 2 and our death (`advantage.v13_2dec.most_negative_holdout_decision`).

### 2.5 A loader defect on the 3 Dec corpus

`official.load_matches` keeps the manifest jobs that carry `included_in_corpus: true`. The 3 Dec manifest has no such key (its job rows carry `source_hash` and `version`; `docs/tank/traces/2026-12-03_08hkt/manifest.json` `jobs[0]`). So all 171 v13 files are rejected as `not_in_manifest`, and a fly on this corpus would have stopped with no matches. This is fixed on this branch (section 8).

## 3. The three flies

| | First (`first_run.json`) | Warm (`warm_run.json`) | Advantage (`adv_fly.json`) |
|---|---|---|---|
| Objective | NLL of the logged decision, lr 3e-5 constant | place-weighted NLL, warmup then cosine 1e-4 to 1e-5 | clipped advantage surrogate on Φ-GAE, KL controller |
| Train rows | 71,050 | 71,050 | 87,204 |
| Held-out NLL before → after | 0.384891 → 0.381379 | → 0.381260 | → 0.387899 |
| Held-out agreement with the logged decision before → after | not reported | 0.999946 → 0.97110 | 0.999955 → 0.975408 |
| Held-out KL after | 0.003437 (`reported.log[3].minibatch_kl`) | 0.003233 | 0.002572 |
| Play | none | validation seeds 0–199: Δ +0.03, lb +0.0015 (worse) | dev seeds 0–199, epochs 1/2/3: Δ +0.02875 (lb > 0), −0.0125 (ub +0.0125), +0.0025 |
| Outcome | not submitted | not submitted | epoch 2 tipped as MAIN v13 with the 1200-seed bar overridden; no 1200-seed result exists |

## 4. Why there was no improvement

### 4.1 No counterfactual in the data

Let `h` be what the actor conditions on at a decision (the observation and the front end's memory). The export plays `a = μ(h)`, the argmax of the base actor. Let `u` be the final place utility and `V(h)` the actor's expected `u` from `h` on.

- **The true advantage is zero.** Because `a` is a function of `h`, `Q(h, μ(h)) = V(h)`, so `A(h, a) = 0` for every logged decision. No logged state shows any other option, and the data cannot say whether any option would have been better.
- **What the fine-tune estimated.**
  - The estimate is `Â_t = Σ_k λ^(tick_k − tick_t) δ_k`, with `δ_k = Φ_(k+1) − Φ_k` and `u − Φ` at the end (`finetune.advantages`).
  - Write `Φ = V + e`, where `e` is Φ's error as a value function. `V` is a martingale along the actor's own play.
  - Therefore `E[Â_t | h_t]` is the λ-discounted expected change of `e` from `h_t` on, which is a function of `h_t` alone. At λ = 1 it is exactly `V(h_t) − Φ(h_t)`.
  - Φ reads only the points (`state.potential`). It cannot see hp, lives in hand or position, which is why `e` is large and predictable from the state (section 2.4: hp 1 at −0.50, leading at −0.25).
- **What the update did with it.**
  - In expectation the surrogate's gradient is `Σ_t E[Â_t | h_t] ∇ log π(μ(h_t) | h_t)`.
  - It lowers the actor's own choice wherever Φ over-predicts, for example when leading or damaged, and raises it where Φ under-predicts.
  - Which option takes over at a lowered decision is set by the network's other logits, not by any data about that option.
  - In job `3b0cfd76…` at tick 176 (line 80), any decision would have been pushed down: Φ said 0.983 with our tank at 1 hp.
- **The ratio is not an importance weight.**
  - In PPO, `r = π/π_old` corrects for sampling from `π_old`. Here the decisions were not sampled from `π_league`.
  - The logged decision had behaviour probability 1, and every other option had 0. The correct weight for any other option is undefined (no samples), so the clipped surrogate optimises against a distribution that never produced the data.
- **NLL is self-imitation.**
  - Every train label was already the argmax (`warm_run.json` `reported.train_agree_before` 1.0), so the optimum is the same policy, made sharper.
  - In the warm fly, held-out NLL fell 0.9% while 2.9% of held-out decisions stopped being the logged one (`warm_run.json` `derived.holdout_decisions_changed`). Those decisions moved because shared weights moved.
  - Place weights scale whole matches. That is a weight on states, not a contrast between options.

The same holds for every v13 trace. The new loader and audit check this on the host before any update (section 8).

### 4.2 Selection on noise

- **The held-out gain could not rank epochs.**
  - The gain `G = mean((r − 1)·â)` on held-out rows (`finetune.measure`) inherits section 4.1: it rewards moving away from the logged decision where Φ over-predicted.
  - It is an average over about 719 independent decisions (section 2.4).
  - The third fly ended at `G` = 0.0011 (`adv_fly.json` `reported.holdout_gain_after`).
  - `G` ranked epoch 1 best (`reported.best_epoch_by_holdout_gain`). Play ranked it worst: +0.02875, with lb > 0.
- **The screen picked the best of three.**
  - The 200-seed dev screen kept the lowest of three deltas.
  - With no true effect and se 0.0152, the expected lowest of three is −0.0129, and the chance that it reads −0.0125 or lower is about 0.50 (`review.json` `flies.adv_selection`). The three screens share seeds and the reference arm, so the true chance is somewhat lower.
  - The chosen epoch's ub was +0.0125 (`adv_fly.json` `reported.screen.2.ub`).
- **All four play readings together:** +0.03, +0.02875, −0.0125 and +0.0025. The mean is +0.0122 and one is below zero (`flies.play_readings_delta`, `play_readings_mean`).

### 4.3 A step smaller than one league iteration

- **Data.** The third fly's 87,204 rows are 0.33 of one league iteration, which plays at least 262,144 decisions (`flies.adv_finetune_rows_over_one_league_iteration`; `tank/v10/config.json` `rollout.decisions_per_iteration`).
- **Movement.** Its held-out KL of 0.0026 is a quarter of the league's per-iteration KL target of 0.01 (`config.json` `ppo.kl_target`).
- **Scale of the league.** The league took 7,340 such iterations (2,000,107,094 decisions at iteration 7340, `docs/tank/FLY_v10_official_finetune.md`; `finetune.BASE_DECISIONS`), each with fresh samples and a full-state critic.
- **Detectability.** The 1200-seed bar has 80% power at Δ = −0.0176 (`warm_run.json` `derived.detectable.seeds_1200.delta_for_80pct_power`). A step of this size, even with a correct signal, would be hard to see on the bar. This is an inference from sizes; it was not measured.

### 4.4 The bar does not see the field

- **Pool versus live.**
  - On the calibration pool the league actor places 1.10 and wins 0.90 (`warm_run.json` `play.validation_chunk_first_0_seeds_200.place.ref`, `win_rate.ref`; `adv_fly.json` `reported.screen.2.place.ref` 1.10625).
  - Live it places 2.53 and wins 0.216 (`review.json` `corpora.v13_2dec`).
- **The pool is not calibrated.**
  - `docs/tank/V10_DESIGN.md` section 8 ("Pool calibration") requires the pool to come within 0.3 of a live place before an offline place is read as strength. The gap here is about 1.4.
  - `docs/tank/EVALUATION.md` section 9 already says offline does not predict live.
- **Consequences.** The bar can pass or fail without saying anything about the field. An improvement that only shows against the field would not show on the bar. The bar is still the right safety gate, because a candidate must not get worse against known bots, but it cannot be the only reading.

### 4.5 Summary

| Cause | Evidence | Consequence |
|---|---|---|
| Argmax logging of the actor being tuned | agreement 0.99995–1.0 | no option other than the logged one has data; any change is unsupported |
| Φ as the critic | state-only R² 0.117; hp-1 mean −0.50 | the advantage is Φ's error, not action quality |
| Selection by `G` and by the best of three screens | `G` ranked the worst epoch first; best of three ≈ the null expectation | noise was selected |
| Size | 0.33 of one league iteration; KL a quarter of one league step | even a correct step would be invisible to the bar |
| Pool not calibrated to live | 1.10 offline against 2.53 live | the bar and the field measure different things |

## 5. Methods: which apply here

| Method | What it needs | Here | Verdict |
|---|---|---|---|
| Behaviour cloning or self-imitation of own traces (flies 1–2; Oh et al. 2018) | labels better than the policy | labels are the policy's own argmax | no: the fixed point is the current policy |
| Outcome-weighted cloning: RWR (Peters & Schaal 2007), MARWIL (Wang et al. 2018), AWR (Peng et al. 2019), CRR (Wang et al. 2020), AWAC (Nair et al. 2020) | several options tried in similar states | one option per state | no: reduces to state-weighted self-imitation |
| PPO-style clipped surrogate on logged rows (fly 3; Schulman et al. 2017) | samples drawn from `π_old` with its probabilities | samples are `argmax π_old` | no: the ratio is not an importance weight and the advantage is Φ's error |
| Off-policy actor-critic with importance sampling: Off-PAC (Degris et al. 2012), Retrace (Munos et al. 2016), V-trace (Espeholt et al. 2018) | behaviour probability > 0 wherever the new policy puts mass | 0 for every non-argmax option | no: the weights are undefined |
| Support-constrained offline RL: BCQ (Fujimoto et al. 2019), BEAR (Kumar et al. 2019), CQL (Kumar et al. 2020), TD3+BC (Fujimoto & Gu 2021), IQL (Kostrikov et al. 2022) | varied behaviour to choose among | one option per state | no gain: kept inside the logged support, they return the logged policy |
| Off-policy evaluation: importance sampling (Precup et al. 2000), doubly robust (Jiang & Li 2016; Thomas & Brunskill 2016), FQE (Le et al. 2019) | overlap between the policies; coverage for FQE | none | no for comparing candidates; on-policy value of the live actor only |
| Model-based offline RL: MOPO (Yu et al. 2020), MOReL (Kidambi et al. 2020) | a model of the environment including the opponents | the simulator has the rules; the opponents are other entries, our exports show one seat, and cloning other bots is not allowed | no |
| Logged exploration with known probabilities (Li et al. 2010; Bottou et al. 2013; Swaminathan & Joachims 2015) | stochastic live play with logged probabilities | not the export today | identifiable, but not recommended now (section 6.6) |
| Continued simulator RL from the live actor (league continuation, self-play) | simulator, opponent mix, critic | all exist (`docs/tank/V10_SELFPLAY_FEASIBILITY.md`) | yes, once it is measured that the league still improves (section 6.5, M2) |
| Head-to-head evaluation tables (v10 opponents in `evaluate`) | v10 seats as opponents | not in `evaluate` today | yes: the secondary reading (section 6.4) |
| Live comparison of versions | about 1,445 matches per arm for 0.1 place | 288 matches a day | monitor only (`EVALUATION.md` section 9) |
| Averaging epoch weights (Wortsman et al. 2022) | candidates that each improve | none do | no |
| Search at decision time | CPU headroom | the 5.0 s / 50 ms / 1.0 s seat bar | no |
| A critic fitted on official outcomes | outcomes | available | diagnostic only: it learns the live actor's value, not which option is better |

## 6. Revised paradigm

### 6.1 Rules

1. A policy change must rest on counterfactual evidence: options tried with known probabilities, or simulator rollouts. Traces logged by an argmax export carry neither. They are not a training signal for the actor that played them.
2. A fine-tune's base must be the actor that played its traces, and the trainer checks this before any update. After v13 went live, official v13 traces belong to `582b829e…`, not to `a9759ab1…`.
3. A candidate is judged on pre-registered seeds by a test chosen before the run. No screen picks among candidates on the seeds that then judge them.

### 6.2 What official traces are for

- **Provenance.** Do the weights we hold reproduce the logged decisions? The trainer's audit reports agreement per head on every row (section 8). On the v12 traces it was 0.99995–1.0. A drop below 0.999 means the live export is not the weights we think, or `agent.js` differs.
- **Monitoring.** Live mean place, win rate and points per window, with se (section 2.1). This is a non-inferiority guard, not a judge of small effects (section 2.2).
- **Diagnosis.** Where places are lost (section 2.3: run-outs of lives decide most last places) and how the field is composed (section 2.1). These choose what the simulator trains against and which evaluation tables to add. They are not labels. This restores the original design, which already said "The actor never trains on official rows" (`docs/tank/V10_DESIGN.md` section 6, "What official data is used for"); section 4.1 gives the reason.

### 6.3 Where learning happens

Learning happens in the simulator, where any option can be tried in any state. It starts from the live actor with a weights-only load, under a bounded KL to that actor and an acceptance rule fixed before the run. It is gated by M2 (section 6.5).

### 6.4 Success test

- **Primary gate (unchanged; the usual tip bar).**
  - Candidate against `a9759ab1…`, both `boost:argmax`, on validation seeds 0–1199 with the calibration pool.
  - The run is six 200-seed chunks merged with `evaluate --merge`.
  - It passes only if `ub < 0` with 0 errors, faults and forfeits in both arms.
- **Secondary reading (pre-registered, reported next to the primary; not a gate unless Jacky adopts it).**
  - The same seeds with `--field v10:runs/main1/weights/latest.bin:boost:argmax`: every opponent seat is the league actor. The reference arm then places 2.5 when no ranks tie, which is the live level the calibration pool misses. Tied seats share the better rank (`tank/sim/arena.py` `placement`), so ties pull it below 2.5; Δ is the reading.
  - Report Δ and ub.
  - A candidate that passes the primary while the secondary has `lb > 0` (worse head-to-head) is flagged for Jacky's decision.
- **Live monitor.** The new version's live place is reported against the previous version's with se. At about 360 matches per arm it resolves 0.2 place (section 2.2).
- **When the paradigm has worked.** A simulator-trained candidate passes the primary. Until then, the honest status is that no improvement over `a9759ab1…` has been shown, and v13 is not proven better.

### 6.5 Order of work and decision rules

The exact commands are in `docs/tank/FLY_v10_official_finetune.md`.

- **M0, provenance audit of v13.** `finetune.sbatch` with the v13 pairing.
  - Expected: verdict `unidentified` and audit agreement ≥ 0.999. The trainer refuses agreement below 0.999.
  - A refusal means the live export does not play `582b829e…` as argmax. Stop and find out before any other step.
- **M1, v13 against `a9759ab1…`.** The primary and the secondary. This is the 1200-seed bar that was skipped at the tip.
  - It does not change v13's status.
  - It says whether v13 is worse on the bar (`lb > 0`), which is Jacky's call.
  - It also picks the start of the next step: the live actor, unless M1 shows it worse, in which case `a9759ab1…`.
- **M2, is the league still improving?** `a9759ab1…` against the newest snapshot at least 500 iterations older, read on the primary and on the head-to-head table (`--field` = that snapshot), plus the learning-curve trend in `runs/main1/log.jsonl`.
  - If either reading has `ub < 0`, condition 1 of `V10_SELFPLAY_FEASIBILITY.md` holds, and the warm-start continuation (section 7) is the next implementation.
  - If neither does, more of the same league is not expected to help. The next lever has to change what the simulator trains against, and that needs its own review.
- **Stage 2 (only after M2 passes; not on this branch).** The continuation, judged by section 6.4.

### 6.6 What would make trace fine-tuning identifiable, and why it is not recommended now

If MAIN played a stochastic export (`--mode sample`, or a mix of argmax and sampling) with each decision's probability logged, every alternative would have a known probability above zero. An importance-corrected or advantage-weighted update would then estimate a real improvement (Precup et al. 2000). The trainer keeps that path, and it opens only for an export registered as `sample` (section 8). It is not recommended now:

- **Cost.** Sampling plays non-argmax moves on live by design.
- **Volume.** 288 matches of about 486 decisions is about 140,000 decisions a day (`review.json` `corpora.v13_2dec.decisions_per_match`). That is about half of one league iteration, and with an autocorrelation time of about 30 decisions, about 4,700 independent decisions a day.
- **Verification.** Its gain would be against the live field, which the bar cannot see (section 4.4) and live play resolves only at about 0.1 place after about five days per arm.

Whether to change what MAIN plays is Jacky's decision. It is recorded here as the only way official traces could become a learning signal.

## 7. Self-play, revisited

- **The league is already self-play.** Half of its tables are four copies of the learner and a quarter seat past snapshots (`config.json` `league`). Here "self-play" means continuing that league from the live actor.
- **This review settles condition 2 of `V10_SELFPLAY_FEASIBILITY.md`** ("the cheaper lever has been read first"). On argmax traces the trace lever is unidentified (section 4.1), and its play readings were not better (section 4.2).
- **The case for continuation is stronger than for trace fine-tuning:** it is the only lever with counterfactual support.
- **Condition 1 (Stage 2 still improving) is unmeasured, and it decides whether continuation can help.** The calibration pool is near its ceiling (1.10), so the comparison must also be read head-to-head. M2 does this with `evaluate` and the new `--field` option.
- **Verdict.** Self-play is not implemented on this branch. Implement it after M2 passes. The implementation must then meet these requirements:
  - the six changes in `V10_SELFPLAY_FEASIBILITY.md` ("What would have to change");
  - a weights-only load of an exported net at a curriculum boundary;
  - Gaussian initialisation (never zeros), with a documented std, for any matrix that is created fresh. Today `model.py` `Critic` zero-initialises its value head (lines 170–171), which a fresh critic would have to change;
  - a sample cadence of at most one per 100 rounds in the first 1,000 rounds, then one per 1,000;
  - real directories, with no symlinks, in the train tree.

## 8. What this branch implements, and what it does not

Each item follows from a section above.

1. **Loader** (section 2.5). When no manifest job carries `included_in_corpus`, the allow-list is the manifest jobs whose `source_hash` is the requested hash. A test loads the real 3 Dec corpus and expects 171 v13 matches.
2. **Live-actor registry and pairing check** (rule 2 of section 6.1). `official.LIVE_ACTORS` maps each live MAIN export hash to the weights it plays, its mode and its loadout:
   - v12: `0330b221…` plays `a9759ab1…`;
   - v13: `3f7fbae5…` plays `582b829e…`.

   The trainer refuses a config whose base weights are not the actor that played its traces.
3. **Provenance audit and identification guard** (sections 4.1 and 6.2). After the label pass, the trainer measures the base actor's agreement with every logged decision, overall and per head.
   - For an argmax export it refuses agreement below 0.999.
   - Otherwise it writes `finetune.json` with verdict `unidentified` and the audit, and does not update.
   - The training path stays for an export registered as `sample` (section 6.6).
4. **`evaluate --field`** (section 6.4 secondary; M1, M2). Opponent seats are drawn from the given players instead of a scripted pool. Their sha256 enters the identity of the rows file and of the report, so resume and `--merge` refuse a different field.
5. **Config and sbatch.** These default to the v13 pairing (`582b829e…` on `docs/tank/traces/2026-12-03_08hkt`) and a new run directory. The sbatch reads the expected hash from the config. Its header, partition and conda lines are unchanged. A `candidate`'s `confirm` command keeps `a9759ab1…` (`runs/main1/weights/latest.bin`) as the reference when the fine-tune started from other weights, so the tip bar does not move with the start.

Not implemented: a new training objective; self-play or warm-start continuation (section 7); a stochastic export (section 6.6); any change to the tip bar, the seat bars, the lr cap or `SPLIT_LOCK.json`.

## References

- Bottou, L. et al. (2013). Counterfactual reasoning and learning systems. JMLR 14.
- Degris, T., White, M., Sutton, R. (2012). Off-policy actor-critic. ICML.
- Espeholt, L. et al. (2018). IMPALA. ICML.
- Fujimoto, S., Meger, D., Precup, D. (2019). Off-policy deep RL without exploration (BCQ). ICML.
- Fujimoto, S., Gu, S. (2021). A minimalist approach to offline RL (TD3+BC). NeurIPS.
- Jiang, N., Li, L. (2016). Doubly robust off-policy value evaluation. ICML.
- Kidambi, R. et al. (2020). MOReL. NeurIPS.
- Kostrikov, I., Nair, A., Levine, S. (2022). Offline RL with implicit Q-learning. ICLR.
- Kumar, A. et al. (2019). Stabilizing off-policy Q-learning via bootstrapping error reduction (BEAR). NeurIPS.
- Kumar, A. et al. (2020). Conservative Q-learning. NeurIPS.
- Le, H., Voloshin, C., Yue, Y. (2019). Batch policy learning under constraints (FQE). ICML.
- Li, L. et al. (2010). A contextual-bandit approach to personalized news article recommendation. WWW.
- Munos, R. et al. (2016). Safe and efficient off-policy RL (Retrace). NeurIPS.
- Nair, A. et al. (2020). AWAC. arXiv:2006.09359.
- Oh, J. et al. (2018). Self-imitation learning. ICML.
- Peng, X. B. et al. (2019). Advantage-weighted regression. arXiv:1910.00177.
- Peters, J., Schaal, S. (2007). Reinforcement learning by reward-weighted regression. ICML.
- Precup, D., Sutton, R., Singh, S. (2000). Eligibility traces for off-policy policy evaluation. ICML.
- Schulman, J. et al. (2017). Proximal policy optimization. arXiv:1707.06347.
- Swaminathan, A., Joachims, T. (2015). Counterfactual risk minimization. JMLR 16.
- Thomas, P., Brunskill, E. (2016). Data-efficient off-policy policy evaluation. ICML.
- Wang, Q. et al. (2018). Exponentially weighted imitation learning for batched historical data (MARWIL). NeurIPS.
- Wang, Z. et al. (2020). Critic regularized regression. NeurIPS.
- Wortsman, M. et al. (2022). Model soups. ICML.
- Yu, T. et al. (2020). MOPO. NeurIPS.
