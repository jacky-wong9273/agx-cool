# DESIGN — poker-v11 (selection, pool, sample, logging)

**Status:** LOCKED with `docs/poker/INTENT_v11.md` (Jacky GO 2026-10-31, [PR #109](https://github.com/jacky-wong9273/agx-cool/pull/109) @ `f6ab4f5`). Implemented on [PR #110](https://github.com/jacky-wong9273/agx-cool/pull/110) into `train/poker-v11`. The full trainer design, with the v10 sections kept and edited where v11 differs, is `poker/v11/DESIGN.md` on that branch. This file is the summary on the docs branch.  
**Not the tip.** MAIN v10 `net3_h505000` stays live. `poker/runscript.js` is untouched.

## 1. What stays (V11-H3)

The learner and reward are v10's:

- **Trunk:** GRU 120 → 128 → Linear → GELU, 113,415 params; the JS tip recomputes the hand from h = 0.
- **Step rewards:** R1 fold −0.02, R2 free-check fold −0.20, R3 check +0.01; aux bonuses annealed to 1/5.
- **Credit:** terminal chip delta / 1000; γ = 1, λ = 0.95, clip 0.2, 3 epochs.
- **Guards:** the explore schedule and `fold_dist_abort`.
- **Off:** clamps and heat.

The optimizer sees the same reward as v10.

## 2. Pick: duplicate panel (V11-M2, M5)

`panel_eval.py` ports `docs/poker/traces/review_2026-10-31/offline_rescore.py`. On PR #110 it reproduces that offline evidence bit for bit: LIVE on 5×H1-v7, seed 91020001, 3,000 deals = −580.1 ± 132.1.

| Piece | Spec |
| --- | --- |
| Deal | `make_deals(panel, n, seed)`, each deal played in 6 seat rotations, every actor greedy |
| Panels in the composite | `h1v7x5`, `v8x5`, `v10x5` (5 × MAIN v10), `mixed5` (5 distinct of h1v7, esc3/4/5, v8, discrete_v1) |
| Diagnostics only | `discrete_v1x5`, `esc*x5`, at confirm, 1,000 deals |
| Paired score | per deal, candidate minus MAIN v10 in the same seat on the same deal, platform mbb; mean, SE, LCB90 = mean − 1.645·SE |
| Composite | mean of the 4 panel means; SE combined from the per-panel paired SEs |
| Screen | every `--panel-every 250000` table-hands, all 6 nets, 500 deals on fresh seeds (`--panel-seed` + eval index) |
| Confirm | up to 2 nets whose screen composite is within 2 SE of the k-th best, 3,000 deals on the fixed `--confirm-seed` set; the final eval confirms all 6 |
| League | global top 3 by confirm LCB90, after `--spike-min-hands 50000` |
| Gate | any premium (QQ+/AK) first-action fold on any panel rejects the snapshot; the reject is logged |
| Reported | VPIP, PFR, committed per VPIP, mbb from committed vs other hands, per panel, in `panel.csv` and `best3.json` |
| Cost | about 3,500 hands/s/core; an eval is about 1.3 min single-core; a 20M run adds about 2 h single-core, divided by `--panel-workers` |

## 3. Pool (V11-M3)

- **Base ids:** `h1v7`, `esc3/4/5`, `v8`, `discrete_v1`.
- **Pinned:** `v10_live`, the MAIN v10 net. Its export hashes to `main`'s `poker/runscript.js`.
- **`best:` ids:** up to 3 confirmed snapshots of this run. They refresh at every eval.
- **PFSP:** the v10 formula. Units are fixed per §4.

## 4. Units (V11-M4)

Platform mbb = delta × 10. `reward_xform.py::raw_mbb` and `league.py::observe_table` change, and `--pfsp-mbb-scale` goes 100 → 10,000. The PFSP weights on the final v10 table are identical to 1e-12. The spike threshold is gone with the spike gate.

## 5. Sample (V11-M7) and init (V11-O1)

| Arm | Flags | Decisions per net per update (random init) |
| --- | --- | --- |
| A0 | `--tables 8 --accum 4 --adv-norm batch` | about 22.7 |
| A1 | A0 + `--adv-norm running --adv-beta 0.99` | about 22.7 |
| A2 | `--tables 128 --accum 16 --adv-norm batch` | about 1,470 |
| A3 (optional) | A0 + `--init-from v10mix` | about 22.7 |

All arms run 2M table-hands with the same `--seed 20261018 --panel-seed 91110001 --confirm-seed 91119001`. `pilot_compare.py` pairs each arm's confirm arrays against A0 per deal. It applies the decision rule (adopt only on paired LCB90 > 0) and the M2 falsifiers.

## 6. Logs (V11-M6)

| File | Content |
| --- | --- |
| `train.log` | first line `======== VERSION poker-v11 ========`; a line every 1,000 hands; a `PANEL` line every eval |
| `eval.csv` | rolling platform mbb per net every 1,000 hands |
| `panel.csv` | one row per (eval, stage, net): composite, SE, LCB90, gate, per-panel paired mbb and behaviour |
| `best3.json` | league with panel and behaviour blocks, gate rejects, last screen, MAIN v10 reference, final 6-net confirm |
| `panel/*.npz` | per-deal confirm arrays for `pilot_compare.py` |

## 7. Launch

Jacky runs this on his GPU node. The sbatch format is locked: partition `batch`, `conda activate base`, tree `~/poker/poker/v11`. Do not ship `EDIT_PARTITION` and do not replace conda with a module or a venv. See [TRAINING_SBATCH.md](../TRAINING_SBATCH.md).

```bash
cd ~/poker/poker/v11 && mkdir -p runs/slurm
sbatch pilot_m7.sbatch                     # A0 A1 A2; --array=0-2%1 on one GPU; --array=3 adds O1
python3 pilot_compare.py runs/pilot_m7_A0 runs/pilot_m7_A1 runs/pilot_m7_A2 --fresh --workers 8 --out runs/pilot_m7_compare.json
ARM_ARGS="<adopted arm flags>" sbatch train.sbatch   # 20M table-hands, HOLD until Jacky's go
```
