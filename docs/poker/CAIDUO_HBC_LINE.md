# 財多身子弱 — hierarchical behavior cloning on the public line

**Status (2026-11-23):** This file is the sealed v1 protocol. Three fits of the line have been measured, and each missed the bars. Job 141877 (`caiduo-hbc-line-v3`) is a G0-passing miss, recorded in `docs/poker/TRAINING_PARADIGM.md`. The forward plan does not revise this recipe and does not add a v4. The 2026-11-23 menu count and engine diff (`docs/poker/traces/2026-11-23_menu_engine_reads/`) do not revise this protocol, and neither does the later legal-label correction (`docs/poker/traces/2026-11-23_engine_label_correction/`). The locked CFR blueprint (`docs/poker/traces/2026-11-23_cfr_blueprint/`, `poker/cfr_blueprint/`) is a different trainer and does not revise this protocol, this split, or this sbatch. No weights are in git. `poker/runscript.js` is unchanged. No tip. `docs/poker/MODEL.md` and `docs/poker/REPORT.md` stay the shipping log. This file remains the note for the unshipped clone protocol.

The protocol that a later run of this line must follow is `docs/poker/traces/2026-11-14_caiduo_hbc_line.json` (`paradigm_id` `caiduo-hbc-line-v1`). If a sentence here and a field there disagree, the JSON is the protocol. The forward plan is a different document and does not replace this JSON.

## Why

Poker rank 2 on `poker-4-cash` / `rsi-poker-4.1` (`b70f410e-2e0b-5136-8883-2e81f340cb7e`) is 財多身子弱, entry `1793c2a2-0309-4ada-b684-63f7b36033f2`. The read cited by unmerged PR [#216](https://github.com/jacky-wong9273/agx-cool/pull/216) at `2026-11-14T02:03:49.033930+08:00` (`x-request-id` `706111b61ca142fdb0a82531f03c073d`) is rank 2, rating 2576.61, `win_rate_percent` 40, `is_mine` false. The same display name on tank is entry `d2a6f4d7-7ef0-48cc-8cb2-c652d1d5aad5` and is a different competition. This paradigm does not sample it.

Two closed-rule measurements already failed Jacky's bar (exact requested action at least 90%, and 0 legality faults, on the held-out jobs):

- Unmerged PR [#214](https://github.com/jacky-wong9273/agx-cool/pull/214) (head `e1c1bcbc25c546852247a0a105b3439d38a068d2`) bucketed `(street, facing, position)`. Full-action cells with n ≥ 8 that are closed: 0. Coverage of those closed cells: 0/5743 discovery and 0/1813 holdout. Discovery-mode exact action on the four holdout jobs: **655/1813**. Always predicting `raise` already matches 830/1813 requested types.
- Unmerged PR [#216](https://github.com/jacky-wong9273/agx-cool/pull/216) (head `469098592955611acfeaeb63d3717cf79def7cad`, branch `cursor/caiduo-rich-features-ea88`) sealed a richer legal-observation ladder before download and before the fit. Discovery resubstitution of that ladder is **10100/17535** exact. Expanded holdout exact requested action is **3950/7838**, requested type **5556/7838**, exact applied action **3843/7838**, legality faults **0**. The original four under the same frozen policy are **912/1813** exact, type **1289/1813**, applied **882/1813**, legality **0**. Street holdout exact: preflop **3244/4636**, flop **471/1836**, turn **138/891**, river **97/475**. Where both the seat and the ladder requested `raise`, `to` matches **430/2036**.

10100/17535 is the ladder's accuracy on the decisions it was fit to. Adding more seats of those same buckets cannot turn that resubstitution into a 90% rule. On discovery, hand-class cells with n ≥ 8 (level L2) are closed on 158/460 cells and their modal full action covers 3396/4964 decisions. The coarser level L4 (street, position, raise count capped at 3, facing) has **0/81** closed cells at n ≥ 8.

The same note records a post-score check on discovery only: a key of hole cards, board, action history, stacks, pot, `toCall`, and button still has 3 keys that disagree (raise versus call on two keys, and raise-to 201 versus 203 on one). Adding `recent` plus the hand index makes all 17535 discovery keys unique, with 0 disagreements. The decision mass inside the three colliding keys was not reported. The hand index does not recur in a later match, so that unique key is not a policy.

Those traces support a learned function of the public line. They do not identify the seat's implementation. Job `19893030-539e-4465-ad03-6f5b880ab76e` has no source hash and no player version id (`x-request-id` `5e5c848da0ff4806af10212e5a58d8f1`). Opponent source and weights were not downloaded and are not a training input.

## What

Learn a small policy that maps the seat's recorded public observation, including the current hand's action list, to the **requested** action object. The action is factored: a legal action type, then an integer `to` only when the type is `bet` or `raise`. Train it by behavior cloning on the 29 discovery jobs named below. Select the epoch on 8 other discovery jobs. Score the sealed #216 holdout once, and only after the inner gates pass. The 90% bar is unchanged. A first run is unlikely to clear it. The intermediate gates are in the recipe below. This document does not start that run.

Past poker self-play (`poker/v8`, `poker/v9`, `poker/v10`) and tank league training (`train/tank-v10`) are different objectives. They are not the starting architecture. Unmerged PR #208 is not this design and is not modified.

## Why these errors need a learned line

On the expanded holdout the ladder's mistakes split cleanly, because a fold, check, call, or all-in has no `to`. Type agreement minus exact agreement is the count of raises whose type matched and whose `to` did not:

| Piece | Count | Share of 7838 |
| --- | ---: | ---: |
| Exact requested action | 3950 | 0.504 |
| Type miss | 7838 − 5556 = 2282 | 0.291 |
| Type match, `to` miss | 5556 − 3950 = 1606 | 0.205 |

1606 is also 2036 − 430, the raises where both sides said `raise` and `to` differed. The gap buckets on those 2036 are 430 exact, 131 within 10 chips, 364 within 11–50, 455 within 51–200, and 656 larger than 200.

Street by street, type minus exact is 549 preflop (3793 − 3244), 446 on the flop (917 − 471), 485 on the turn (623 − 138), and 126 on the river (223 − 97). The turn is mostly a sizing failure after the type is already right (623/891 type, 138/891 exact). The flop and the river miss the type as well (917/1836 and 223/475).

The 90% bar needs at least 7055/7838 and 1632/1813, because `measure.py` passes only when `exact_n / n >= 0.9` (7054/7838 = 0.899974 and 1631/1813 = 0.899614). The ladder is 3105 exact hits short of 7055 on the expanded holdout. If every preflop decision became exact (4636/4636), the postflop block of 3202 decisions (1836 + 891 + 475) would still need 2419 exact hits, which is 0.755 of postflop. The ladder's postflop exact count is 706/3202. Preflop alone cannot carry the bar, and postflop alone cannot either: 706 postflop hits would require 6349/4636 preflop hits.

A conditional size error of 1606/5556 = 0.289, left unchanged, would cap exact accuracy near 0.64 even if type accuracy reached 0.90. The type head and the size head both have to move. That is the reason for one network with two heads, trained by cloning the requested action, rather than another modal table or a chip-return objective.

Offline RL and the in-repo self-play trainers optimize chips. A strong chip policy can still miss this seat's sizes. The v10 4080 run that collapsed toward a foldbot is a different failure mode of that objective, and it is not evidence about 財多身子弱. There is no reward in this recipe.

## Observation

The input is `recorded_policy_input` on schema `agent-tournament.training-export.v3`. The export seat is `observation.me.player`. It must equal metadata `seat` and the decision `seat`. `me.seat` is the chair. It equals `me.player` on 2936/17535 discovery decisions and 1291/7838 holdout decisions, so the chair is not the player id and is not a feature.

The sealed ladder used street, position, a 169 hand class or a coarser group, a raise count capped at 3, a facing bit, an active-player bin, an SPR bin, a pot-odds bin, a made-hand category, and a flush-draw flag. It left out exact hole suits, exact board cards, who acted, bet sizes, prior-street lines, unbinned stacks and pot, `minRaiseTo` / `maxRaiseTo`, and `recent`. This recipe uses those pre-bin fields and does not feed the bins back in.

Chip scale, chosen per hand before any label is read: `level.bb` when that field is a positive number; otherwise `me.stack + me.invested` on the first decision of the hand. G0 aborts the fit if that scale is not constant across the hand. Amounts below are divided by that scale. No mean or variance is estimated on the dataset.

**Action token**, one per earlier action in `observation.actions`, excluding the decision being labeled. Length cap 48, keeping the latest 48. An empty list produces a zero GRU state.

| Piece | Shape |
| --- | --- |
| Type embedding | 8 rows (pad, fold, check, call, bet, raise, allin, unused), dim 24 |
| Street embedding | 5 rows (pad, preflop, flop, turn, river), dim 12 |
| Actor position embedding | 7 rows (pad, BTN, SB, BB, UTG, HJ, CO), dim 12 |
| Self bit | 1 if the actor's player index equals `me.player` |
| Size fraction | `to / scale` when the action has integer `to`, else 0 |
| Projection | linear 50 → 48, GELU |

The actor position is `players[].position` for the action's `seat` (or `player`, if that is the key the export uses). G0 aborts when an action has no actor field, no `street`, no `type`, or a bet, raise, or all-in with no integer `to`.

**`recent`.** Include the last three elements only when every element is an object whose keys are a subset of `{seat, player, street, type, to, position}`, encoded with the same tables and a flag bit so the projection input is 51 rather than 50. If `rotationHand == 1`, drop `recent`. The in-repo public-observation helpers treat that hand as a seating boundary and read `recent` as empty. If the objects contain any other key, drop `recent`, record the key set, and continue. `rotationHand` is not embedded. The hand index is not a feature. Dropping `recent` is allowed because #216 declared it out of the scored ladder and the three-key check did not report how many decisions `recent` would have separated. Stuffing an unknown object into the net is not allowed.

**Static vector**, concatenated with the GRU's final hidden state (64):

| Block | Width | Contents |
| --- | ---: | --- |
| Hole | 34 | Two cards, higher rank first, suit order `shdc` on a tie. Each card is a 13-rank one-hot and a 4-suit one-hot. |
| Board | 90 | Five slots. Each slot is a present bit, a 13-rank one-hot, and a 4-suit one-hot. Missing slots are 0. |
| Street | 4 | preflop, flop, turn, river |
| Chips | 11 | pot, toCall, stack, bet, invested, minRaiseTo, maxRaiseTo, and `max(0, hi−lo)`, each over scale; canRaise; `log1p(stack / max(pot, 1))`; `toCall / max(pot + toCall, 1)` |
| Hero position | 6 | BTN, SB, BB, UTG, HJ, CO |
| Legal | 6 | fold, check, call, bet, raise, allin |
| Opponents | 60 | Five seats after `me.player`, modulo 6. Each is stack, bet, invested (over scale), state one-hot (`in`, `folded`, `allin`), and position one-hot. |

`lo = minRaiseTo`, `hi = maxRaiseTo − 1`. Static width is 211. With the GRU state the trunk input is 275.

G0 aborts if `me.cards` is not length 2, the board is longer than 5, there are not six players, `players[i].seat` is not `i`, a player state is outside `in` / `folded` / `allin`, or any seat is missing `position`, `stack`, `bet`, or `invested`. The opponent block walks that seat index. Opponent hole cards are not in the export (0 such fields on the #214 sample) and are not a feature. Public-replay showdown holes are not a feature.

## Action and the legal constraint

Six types stay separate: fold, check, call, bet, raise, allin. Merging check with call, or bet with raise, would fail an exact type match whenever the legal list contains only one of the pair. The #216 confusion matrices contain no requested `bet` on 17535 discovery decisions or 7838 holdout decisions. The class stays in the head because `legal` can still list it. Predicting `bet` where the seat requested `raise` is a miss.

The mask is the intersection of `observation.legal` and the #216 size rule. `bet` and `raise` are off unless `canRaise` is true and `hi >= lo`. Logits of masked types are set to −1e9 before the softmax. The argmax is taken over the masked logits.

Decode:

- fold, check, call, allin emit `{type}` and no `to`.
- bet or raise emit `{type, to}` with `to` an integer in `[lo, hi]`. Let `u = sigmoid(z)` and `raw = lo + u * (hi − lo)`. Then `to = min(hi, max(lo, floor(raw + 0.5)))`. Half-up, not banker's rounding. `to = maxRaiseTo` is outside the interval. That chip total is the allin type, not a sized raise.

Requested and applied differ on 717/25373 decisions in the #216 sample, and all 717 are a requested `allin` with no `to` applied as `raise`. The training label is the requested object. An applied raise is not a size target and not a type target. Scoring reports requested and applied separately.

A requested bet or raise whose `to` is outside `[lo, hi]`, or a requested type absent from the mask, is `label_illegal`. G0 requires that count to be 0 on the train split and on the inner split. Those rows are not clamped into a different label.

## Network and loss

| Module | Shape |
| --- | --- |
| Token projection | 50 → 48 (51 → 48 if a `recent` flag is in use) |
| GRU | 1 layer, input 48, hidden 64, bias on, packed so pad steps do not move the state |
| Trunk | 275 → 128 GELU dropout 0.1, then 128 → 128 GELU dropout 0.1 |
| Type head | 128 → 6 |
| Size head | 128 → 1, the logit `z` |

Dropout is off when scoring. With `recent` excluded the parameter count is 77415:

- embeddings 8×24 + 5×12 + 7×12 = 336
- projection 50×48 + 48 = 2448
- GRU 3×(48×64 + 64×64 + 2×64) = 21888
- trunk 275×128 + 128 + 128×128 + 128 = 51840
- heads 128×6 + 6 + 128 + 1 = 903

A `recent` flag changes the projection by 48 parameters. Before the first optimizer step the run prints the parameter count and aborts if it is outside **70000–90000**. That band is the capacity lock. It is wide enough for the flag and too tight for a second layer or a hidden size of 256.

Loss, mean over the batch, fp32:

- `L_type` is masked cross-entropy of the six logits against the requested type.
- `L_size` is binary cross-entropy with logits of `z` against `u* = (to − lo) / (hi − lo)` when `hi > lo`, and against 0 when `hi = lo` and `to = lo`. The mean is over rows in the batch whose requested type is bet or raise and whose `to` lies in `[lo, hi]`. A batch with no such row contributes 0.
- `L = L_type + L_size`.

No label smoothing, no class weights, no value head, no entropy bonus, no chip reward. Check is 124/7838 of the expanded holdout. A class weight would spend capacity on that cell and move the unweighted exact rate, which is the bar. Size loss is teacher-forced by the requested type, so the size head trains on raises the type head currently misses. At decode time the size head is read only when the predicted type is bet or raise.

## Data protocol

#216 sealed its split at `2026-11-14T02:09:23.528697+08:00`, before the new downloads and before its fit. This paradigm reuses that split and does not refit it.

| Role | Jobs | Decision rows | How it is chosen |
| --- | ---: | ---: | --- |
| Train | 29 | 13658 | Discovery jobs whose 0-based index in job-id order has `i % 5 != 0` |
| Inner validation | 8 | 3877 | Discovery jobs with `i % 5 == 0` |
| #216 holdout | 17 | 7838 | Unchanged, includes the original four (1813 rows) |

Job-id order is UTF-8 sort, the order already stored in the #216 protocol. The eight inner ids are:

- `0a60a789-43ae-47c1-ab4e-820705ab1312`
- `19893030-539e-4465-ad03-6f5b880ab76e`
- `34382b10-80a5-48d0-820d-02f40e56236f`
- `58f84e98-9793-4aad-ac22-54356e888043`
- `76c07dc7-1cf6-4704-8abb-a052082d0ba0`
- `991e36eb-266a-4991-96db-be35a499f400`
- `c79fbea3-a1ff-40f9-989a-480eb60258e1`
- `ea5fd2e0-27d7-4e58-a6a3-2debb14aa267`

The original four holdout ids stay inside the 17: `030bee54-25ce-4eaa-82e6-2d1215bccef6`, `437cfc0a-a1df-48f6-9cac-da5224ce5c9e`, `63b30272-66da-46fd-986d-25d28f335a97`, `8008d0e0-739a-4ccd-8225-674d768bdad5`. The full 54, with seat, place, sha256, and role, are in the trace JSON.

Inner place counts under this rule are place 6 ×3, place 2 ×2, place 4 ×2, place 3 ×1, and places 1 and 5 ×0. The rule does not look at place or at actions. It is not rebalanced after a loss.

Leakage rules:

1. A holdout file may be hashed at G0. Its decision rows are not parsed into a tensor until G3, and G3 runs only after G1 and G2 pass on a frozen checkpoint.
2. The train process receives train paths only. The inner-val process receives inner paths and a checkpoint. They do not share a shuffling buffer.
3. No statistic is fit on more than the train rows. The features above have no fitted normalizer.
4. Epoch selection uses inner-val exact requested action. It does not use the holdout. Architecture, widths, loss weights, and the learning rate are sealed here and are not chosen on inner-val either. Inner-val chooses the epoch only.
5. The hand index, job id, `finished_at`, place, match outcome, display name, and `me.seat` are not features. Place is the result of the match.
6. Decisions are weighted equally. The bar is per decision. Jobs are not reweighted, and decisions from one hand stay independent examples because each example already contains that hand's earlier actions.
7. The #216 ladder's leave-one-job-out number (2467/5743 on the original 12 discovery jobs) chose that ladder. It does not choose this network.

**Labels and replays.** The supervised target is the decision's requested `action` in the account-key `training.jsonl` public projection. `applied_action` is scored beside it. `GET https://agx.cool/api/v1/jobs/{id}/replay.json` is the public replay this repo already uses. A replay act is a check against the public table, which is the applied action where requested and applied differ. It is not a training label. Showdown hole cards are not features. The replay check runs on train and inner ids only, before the first gradient, and only for board cards and the seat's public action list. If the body is not the expected public-replay shape, record the top-level keys and skip the check. Do not invent a mapping. Holdout replays stay unread until G3.

**What the first fit needs.** The 54 jsonl files are not in git. They are about 44490632 bytes. Re-fetch them with the account-key GET. Unauthenticated `training.jsonl` is HTTP 404. Match every sha256 to the #216 manifest (copied into the trace JSON) before G0 continues. A mismatch aborts. No new job is required for this first fit.

**A later sample.** If this paradigm fails G2, the #216 holdout stays unopened and a successor may still use it once, provided the successor is written down before its own fit and does not depend on a holdout score. If this paradigm opens the holdout and misses, that score is spent. A successor then seals a new holdout from job ids outside these 54 and does not score the #216 holdout again.

Additional jobs, when a successor asks for them, come from the same official list: `GET /api/v1/matches?game_id=poker&competition_id=b70f410e-2e0b-5136-8883-2e81f340cb7e&q=財多身子弱`, exact display name, six participants, succeeded, rated, replay available. Exclude all 54 ids. The #216 search `total` was 4462, so more seats exist. Seal the new ids, seats, and sha256 before any gradient that sees them. Prefer jobs whose `finished_at` lies inside `2026-11-12T22:43:14.939321+00:00` through `2026-11-13T18:03:19.176703+00:00`, the span of the 54. A job outside that span is a different population until proven otherwise, because there is no player version id. Do not pool it silently. Identity on a public participant is the exact display name at the seat. Public participants have no `entry_id`. The export renames seats to Participant 1–6. The link remains match-list name → requested seat → `me.player`.

`win_rate_percent` is the first-place rate, with a k-way tie counted as 1/k, integer half-up. It is not a training target.

## Recipe on one RTX 4080

| Knob | Value |
| --- | --- |
| Device | CUDA, one RTX 4080, fp32 |
| Seed | 20261114 for Python, NumPy, and PyTorch |
| Optimizer | AdamW, learning rate cosine from 3e-4 at epoch 1 to 3e-5 at epoch 40, betas 0.9 and 0.999, weight decay 0.01 on matrices and embeddings, no decay on biases |
| Batch | 256 decisions, uniform over train decisions, keep the last short batch |
| Steps | 13658 decisions → 54 steps per epoch, 40 epochs maximum (2160 train steps) |
| Clip | Global grad norm 1.0 |
| Early stop | Inner-val exact requested action, patience 5 epochs, minimum absolute improvement 0.005, legality faults must be 0 or the epoch is ineligible |
| Memory | `torch.cuda.set_per_process_memory_fraction(0.25)` so this process stays near 4 GiB on a 16 GiB card |
| Kill | Stop the process if wall time from the first gradient exceeds 30 minutes |

The 30-minute figure is a ceiling, not a measurement. A 77k-parameter GRU at this batch is a few minutes of 4080 time once the jsonl is on local disk. Hashing about 44 MB is seconds. No timing in this file was measured on a GPU. This PR does not start one.

Checkpoints stay outside git, outside `tank/`, and outside `poker/v10/runs/`. Each file records the epoch, the seed, the parameter count, the paradigm id, the train and inner metrics, and the sha256 of the manifest that was matched. Keep `last` and `best`. `best` is the eligible epoch with the highest inner-val exact requested rate, tie-broken by higher inner-val type agreement, then lower mean absolute `to` gap on rows where both sides requested raise, then the earlier epoch. Weights are not committed.

Deterministic algorithms are requested. If PyTorch refuses, record the exception, set cuDNN deterministic, and still run once. A second seed is a new paradigm, not a silent rerun whose better holdout score is kept.

### Gates

G0, before any gradient. Abort on any failure.

- All 54 sha256 values match the trace JSON. Row counts are 13658 / 3877 / 7838, and the original four sum to 1813.
- Trailer `complete` is true, trailer sha256 matches the decision-row bytes, metadata schema is `agent-tournament.training-export.v3`, metadata `rules_version` is `rsi-poker-4.1`, `observation_semantics` is `recorded_policy_input`, decision `fault` fields are 0.
- The observation's own `rules` string is recorded and is not a feature. On the #216 sample it was `rsi-poker-4.0` on every decision. A different metadata `rules_version` aborts.
- Every file has six players and `players[i].seat == i`. `label_illegal` is 0 on train and on inner.
- The account key is read from the environment variable `agx_cool_api_key`. It is not printed and not written into the repo, the log, or the checkpoint.

G1, on the train split, using the frozen `best` checkpoint. Legality faults 0. Exact requested action at least 0.70. That threshold sits above the ladder's discovery resubstitution of 10100/17535 = 0.576. It is not a refit of the ladder on these 29 jobs, and it is not the bar.

G2, on the inner split, same checkpoint. All of the following:

- legality faults 0
- exact requested action at least 0.70
- requested type at least 0.85
- postflop exact requested action at least 0.45
- where both the seat and the net requested `raise`, exact `to` at least 0.50

G2 is the gate that earns a look at the holdout. 0.70 exact is above the ladder's expanded-holdout 0.504 and above its discovery resubstitution 0.576. 0.45 postflop is about double the ladder's 706/3202 = 0.220 and is still well under the 0.755 postflop share a perfect preflop would need for a 90% overall. 0.50 size agreement, conditional on both saying raise, is about double 430/2036 = 0.211. 0.85 type is above the ladder's 5556/7838 = 0.709. These numbers are stop/go checks. They are not a replacement bar.

G3, once, on the sealed holdout, same checkpoint. Pass only if both of the following hold, which is Jacky's bar, unchanged:

- expanded holdout exact requested action `>= 0.9` (at least 7055/7838) and legality faults 0
- original four exact requested action `>= 0.9` (at least 1632/1813) and legality faults 0

Report, and do not fold into the pass bit: requested type, exact applied action, applied type, the four street rates, and the raise-`to` gap buckets. Type agreement is not a pass. Applied agreement is not a pass. A G3 miss is a measurement. It does not lower the bar, does not tip, and does not authorize a second checkpoint on this holdout.

### Whether 90% is a realistic first-run target

No. The bar stays at 90% exact requested action and 0 legality faults on both holdout sets. Planning as if the first run will clear it would ignore the measurement.

What the traces do support is that a function of the public line can beat the ladder. The ladder's own fit is 10100/17535, and a richer key on discovery leaves only three disagreeing keys. That is why the recipe is worth running. What they do not support is treating 90% as the expected first score:

- The holdout is 3105 exact hits short of 7055, and 1606 of the current misses are integer `to` errors on raises whose type was already right. One chip off is a miss. The discovery key check already contains a 201-versus-203 collision, and the number of decisions in that key was not reported.
- Postflop is 3202/7838 of the holdout and the ladder is exact on 706 of those. Both preflop and postflop have to move.
- There is no player version id across a window of about nineteen hours. A mixed source is an error no architecture removes.
- Train is 13658 decisions from 29 jobs. A net that memorizes those lines will pass a casual train loss and fail G2. G2 exists so that failure stops before the holdout is spent.

A first run that passes G2 and then misses G3 is a successful experiment and a failed mock. A first run that fails G2 does not get a G3 number. Neither outcome is a tip.

## Risks

**Source drift.** `GET /jobs/19893030-539e-4465-ad03-6f5b880ab76e` has no source hash and no player version id. The 54 jobs finish from `2026-11-12T22:43:14.939321+00:00` through `2026-11-13T18:03:19.176703+00:00`. The seat's code may have changed inside that window. The three colliding discovery keys are compatible with a small mixture or with state this feature set still omits. They are also compatible with label noise of two chips. This paradigm does not choose among those readings and does not claim the seat is a neural net, a solver, or a rule set.

**Mixed-policy irreducible error.** If two policies share a window, exact accuracy cannot exceed a mixture of them. The traces do not estimate that mixture. G3 can fail for that reason with a net that cloned one of the policies perfectly.

**Feature or legal mismatch.** Metadata says `rsi-poker-4.1` and the observation string says `rsi-poker-4.0` on every measured decision. The recipe treats that as a recorded fact, not as a feature. A later export that moves `minRaiseTo` or that uses a different `to` interval will not match the #216 legality predicate (`type` in `legal`, and for bet or raise `canRaise` and `minRaiseTo <= to < maxRaiseTo`). G0 stops rather than adopting a new predicate. `me.seat` versus `me.player` is the same class of mistake: using the chair mixes players across rotations.

**Requested versus applied.** Training on the applied raise would teach `raise` on the 717 all-in requests. The heads are sized to emit `allin` with no `to`. A checkpoint that emits `raise` to `maxRaiseTo` fails both the requested exact score and the legality predicate.

**Memorization.** Adding the hand index made 17535 discovery keys unique. That feature is forbidden. So are job id and place. The parameter band is the other half of the same control.

**The same 4080 as tank v10.** `train/tank-v10` is a league PPO trainer whose README targets one RTX 4080 and whose preflight requires CUDA. Poker self-play jobs under `runs/full_4080_*` have used that card for multi-hour runs. This paradigm does not start GPU work, does not checkout `train/tank-v10`, and does not install into that checkout's environment. A later run, before the first gradient:

1. Reads `nvidia-smi`. If a process command contains `tank.v10`, `poker/v10/train`, or `poker.v10`, the run exits. It does not kill that process and it does not set the GPU to exclusive mode.
2. Uses its own virtualenv and its own checkpoint directory.
3. Caps its allocator at a quarter of the card. If that reservation cannot be made, the run exits. Sharing the card with a live tank learner is not the plan. The plan is to wait until the card is free. The cap is there so a mistake cannot take the whole device.

**What a pass would still not be.** A G3 pass would be an action match on 17 held-out jobs. It would not be a claim about the seat's source, a leaderboard result, or a license to edit `poker/runscript.js`. Live poker stays where #216 left it.

## Prerequisites

- Official API only: `https://agx.cool/api/v1`. Account-key GET for `training.jsonl`. The key stays in `agx_cool_api_key`.
- Local copies of the 54 public projections, sha256-matched to PR #216 head `469098592955611acfeaeb63d3717cf79def7cad`. About 44.5 MB. Not in git.
- One NVIDIA RTX 4080, CUDA PyTorch in a virtualenv that is not the tank v10 checkout, card free of `tank.v10` and `poker/v10/train`.
- No new download for the first fit. A successor that wants more seats seals them first, inside the finished-at span above unless it declares a new population.

## Files

| Path | Role |
| --- | --- |
| `docs/poker/CAIDUO_HBC_LINE.md` | This why and what |
| `docs/poker/traces/2026-11-14_caiduo_hbc_line.md` | Trace note |
| `docs/poker/traces/2026-11-14_caiduo_hbc_line.json` | Sealed protocol: ids, hashes, widths, gates |

PR #216 is not modified. `poker/caiduo_rich/measure.py` stays on that branch. No trainer is added here.
