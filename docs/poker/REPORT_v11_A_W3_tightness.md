# W3 candidate: holdout agreement is real, and the live policy is tight

**Date:** 2026-11-11. **Not a tip.** MAIN v10 stays live. This file does not change `poker/runscript.js` and does not contain weights.

**Candidate:** `w3_candidate.json`, format `v11a-residual-1`, dims `[49, 64, 64, 6]`, 7,750 parameters, stage `W3_candidate`, sha256 `6a119ecc93e6fcb05176630c9f291ceb1201b514daa0fde803b09221c887a1c1`. Init was `w2_kept.json` sha256 `091ca4c56e547a5e28f52aa0263e67271a9a17f5e9ff5ed8d368628efb578beb` (23 frozen L1 units, 5 frozen L2 units). Fit report and agreement file carry the same weight hash. The weight file is not committed.

**Code this was fit with:** `poker/v11a/train_w3.py` on `cursor/impl-poker-v11-plan-a-20261106-a79e` before the snapshot fix in this change. Serve path: `policy.decide` and the JS `decide_` in `act_template.js`.

## Verdict

The served policy of this file is a tight preflop policy. Re-exporting it or reloading it will not change that. The holdout number 0.970 is the accuracy of the same weights on features that include actions which had not happened yet when v10 chose the label.

One next action: rerun corpus + fit with the decision-time snapshot now in `train_w3.py`, same init and same hyperparameters, then gate G2 on a G1 frequency pass. Details under "Next action".

## Root cause

`poker/v10/poker.py` `play_hand` keeps one `acts` list for the whole hand and puts that same list on every view:

```python
view = { ..., 'actions': acts, ... }
a = yield s, view, mask
# later
acts.append({...})
```

`train_w3.Recorder` stored that view object. `phase_corpus` calls `row_of` only after `run_deals` returns, so every stored `actions` list is the finished hand. The hero's own raise, and every later bet, are already in the list when `phi` and `teacher.project` run.

Those two functions both read `actions`:

- `phi` writes preflop-raise one-hots (`pfr0`..`pfr3p`), raises-this-street, and "hero was the last aggressor".
- The teacher is H1-v7 run on the same view, so its class changes when the future history changes. That class is also the prior (`kappa * onehot(k_T)`, kappa = 2) and a one-hot inside `phi`.

The label is the action v10 returned at the decision, before those appends. The fit then learns "predict v10's action from a history that already contains it."

At G1/G2 the bot sees only the prefix. `policy.decide` and JS `decide_` were already doing that. On a real first-in prefix the fitted net's fold logit is often pinned at the +4 clip. A teacher fold then scores `2 + 4 = 6`, and no other class can pass it (clip is 4). A teacher open is overturned to fold unless that raise class clears +2. The live range is a tighter subset of H1-v7′.

The same weights, scored on a copy taken at the decision, do not have the 0.97 agreement. Scored on the finished history, they do.

## Evidence

### This file plays the G1 policy with no JS in the loop

Parsed the candidate in process and played it with `h0.run_b6` against the Python H1-v7 port, seeds 9102, 9112, 9122, 9132, 9142, 240 hands each. Reference was in-process W0 (zeros, H1-v7′).

| | VPIP | PFR | PF-fold | paired vs W0 |
| --- | ---: | ---: | ---: | --- |
| Python replay | 9.1667% | 7.5833% | 90.3254% | −410.42 mbb, SE 373.50, −1.10 SE |
| Submitted G1 vs C2 (`planA_js`, same seeds) | 9.1667% | 7.5833% | 90.3254% | −410.42 mbb, SE 373.50, −1.10 SE |

Seed 9102 matches the JS smoke on the nose, including −1,600 mbb and paired −1,143.75 mbb. Illegal actions 0, premium first-action folds 0, floor-scope folds 0. Training `fwd` and `residual.forward` / `residual.delta` agree to 0.0 max-abs on this file, and `predict` agrees with `policy.decide` on the replayed views. The JS export and the Python policy are the same function on this file.

G1 vs v10 on the same smoke: candidate VPIP 9.17%, PFR 7.58%, PF-fold 90.33%; v10 VPIP 25.83%, PFR 24.33%, PF-fold 72.74%; paired −157.79 mbb, SE 267.38, −0.59 SE. `g1.pass` false.

### G2, fresh seed 15000, 3,000 deals, 7 panels

Candidate `planA_js:w3_candidate.json` vs v10. Composite mean −179.03 mbb, SE 76.35, LCB90 −304.63. `g2.pass` false. `fat_dom` is not computable offline. Premium folds 0 on every panel.

| Panel | cand VPIP / PFR / PF-fold | v10 VPIP / PFR / PF-fold | paired mbb (SE) |
| --- | --- | --- | ---: |
| h1v7x5 | 10.13 / 8.95 / 89.31 | 25.26 / 23.98 / 73.35 | +206.61 (81.28), +2.54 SE |
| v8x5 | 8.88 / 8.88 / 85.11 | 25.61 / 25.61 / 70.53 | +917.96 (198.45), +4.63 SE |
| v9x5 | 10.31 / 10.14 / 88.65 | 25.98 / 25.84 / 72.96 | +1,627.88 (204.67), +7.95 SE |
| v10x5 | 11.86 / 9.38 / 87.72 | 24.91 / 22.19 / 74.20 | +773.26 (180.75), +4.28 SE |
| esc5x5 | 7.22 / 7.22 / 91.33 | 22.04 / 22.04 / 73.55 | −1,591.62 (193.38), −8.23 SE |
| mixed5 | 8.84 / 8.67 / 88.13 | 24.56 / 24.37 / 72.01 | −761.57 (162.49), −4.69 SE |
| base5 | 6.70 / 6.70 / 82.08 | 22.78 / 22.78 / 69.23 | −2,425.75 (318.26), −7.62 SE |

The candidate is the tight one on every panel, including the panels it wins. The wins are against fields that pay a tight range; esc5x5, mixed5, and base5 are where that range gives the money back.

### The 0.970 figure is the leaked history

Supplied holdout, which this diagnosis did not recompute from the original `corpus.npz`: agreement 0.9701818181818181 on n = 16,500 (preflop 0.9693707354056104, n = 13,190; postflop 0.9734138972809667, n = 3,310). Plan bars `preflop_ge_0.95` and `postflop_ge_0.85` are true on that file. Corpus: seed 31000, 3,000 deals/panel, 7 panels, 166,493 rows, label source v10 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, content sha256 `8098688aeca37029958ffeaecafc5b2931edbd20bca21ea6a9dd90ea920b4b01`. Label counts are dominated by folds (87,797 of 166,493).

Replayed the corpus writer on fresh deals and featurized each decision twice: once on the object `Recorder` used to keep (the finished list), once on a copy taken before returning from `act`.

80 deals, h1v7x5, seed 31000, v10 hero, all 6 seats, 457 decisions. Every decision in this sample is preflop:

| | rate |
| --- | ---: |
| Action list longer after the decision | 457 / 457 |
| `phi` changed | 249 / 457 |
| Teacher class changed | 45 / 457 |
| W3 argmax flipped | 86 / 457 |
| Agreement on the finished history | 0.9759 |
| Agreement on the decision-time copy | 0.8118 |
| v10 voluntary actions (raise or call) | 126 |
| W3 matches those labels on the finished history | 0.913 |
| W3 matches those labels on the decision-time copy | 0.317 |
| W3 folds those voluntary labels on the decision-time copy | 0.683 |

Features that move, and how often: `st_raises` 249, `pfr1` 234, `pfr0` 218, `last_aggr` 119, `t_rm` 45, `t_fold` 39, `pfr2` 36, `pfr3p` 10, `t_rl` 6. The `t_*` rows are the teacher one-hot. `last_aggr` flips on because the hero's own raise is now the last aggressive action.

Same 20-deal slices, seeds matching the corpus panel bases (31000 / 34000 / 35000 / 37000). Agreement is leaked history, then decision-time copy:

| Panel | rows | leaked | decision-time |
| --- | ---: | ---: | ---: |
| h1v7x5 | 113, all preflop | 0.973 | 0.832 |
| v10x5 | 181 (129 preflop) | 0.994 | 0.906 |
| esc5x5 | 125 (122 preflop) | 0.984 | 0.800 |
| base5 | 227 (123 preflop, 36 flop) | 0.978 | 0.806 |
| base5 flop only | 36 | 0.917 | 0.556 |

The base5 flop cell is small. It sits next to the supplied field-trace number, which is a different set of real decision-time views: MAIN v10 hash-verified traces, flop agreement 0.5286195286195287 (n = 1,485), preflop 0.8552168815943728 (n = 10,236). Those traces do not go through `Recorder`. They are the spot the served net actually sees, and the flop match is already far from the corpus flop 0.9570724841660803.

Worked example from the 80-deal h1v7x5 run. SB, Qh8c, pot 150, to call 50. v10 raises to 275, which projects to `raise_m`. At the decision the history has 4 actions; after the hand it has 6.

| | teacher | W3 | pfr0 | pfr1 | st_raises | last_aggr |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Decision-time prefix | raise_m | fold | 1 | 0 | 0 | 0 |
| Finished history | fold | raise_m | 0 | 1 | 0.25 | 1 |

The finished row is a hit. The prefix, which is the row G1 plays, is a fold of a hand v10 opened. The same pattern shows up on BTN ThJh, BTN A5s, HJ A9o, CO A7o.

On a uniform 169-class unopened grid (6 positions, one combo per class; combo-weighting is the G1 replay above, this grid only shows the logit): H1-v7′ raises 19.1% and W3 raises 9.5% (3.7% `raise_m` + 5.8% `raise_l`). W3 stays with the teacher on 83.4% of cells, overrides a teacher fold on 1.2%, and overrides the teacher into a fold on 9.7%. Median fold-logit on that grid is +4, the clip.

## Next action

Rerun W3 once, from a checkout that contains `snapshot_view`, and do not put this candidate back into the harness.

1. `python3 poker/v11a/train_w3.py check` must report `recorder_snapshot.prefixes_frozen: true` and `optimizer_steps: 0`. That test plays one hand, keeps the engine's list, and requires the recorded prefixes to keep the lengths they had inside `act`. It fails if `Recorder` stores the live list again.
2. Submit the existing job, not a new training method: `sbatch poker/v11a/w3.sbatch` with `V11A_INIT` pointing at the same registered `w2_kept.json` (`091ca4c56e547a5e28f52aa0263e67271a9a17f5e9ff5ed8d368628efb578beb`) and `V11A_CORPUS_SEED=31000`. Leave epochs 40, batch 1024, lr 0.001, weight decay 0.0001, patience 5, init scale 0.1, fit seed 0, frozen units taken from that init. The GPU on the lock line is unused; the fit is numpy. Do not point `--corpus` at content sha `8098688aeca37029958ffeaecafc5b2931edbd20bca21ea6a9dd90ea920b4b01`.
3. Before any G2, run G1 on the new file: seeds 9102–9142, 240 hands, against 5×H1-v7. Pass is the plan's frequency bar: VPIP and PFR inside 15.8–34.2, PF-fold below 85, illegal 0, premium folds 0. This candidate fails that bar at 9.17 / 7.58 / 90.33. A new file that is still near those three numbers has not learned v10's opens; stop there and do not start the 3,000-deal panels.
4. The holdout printed by `report` is only meaningful after step 1, because it scores whatever features the corpus stored. On a clean corpus the plan bars are still preflop ≥ 0.95 and postflop ≥ 0.85, and the falsifier is still preflop < 0.80. Also read agreement on the non-fold labels. On the leaked h1v7 slice above, that slice was 0.913 in the report's sense and 0.317 on the prefix the bot plays. If the new holdout clears 0.95 only because both sides fold, G1 will catch it.

Nothing in this retry edits the 7,750 numbers by hand. If the new file clears the G1 frequencies and still loses G2, that is a later question (menu, width, the frozen motifs). It is not a reason to ship `6a119ecc…`.
