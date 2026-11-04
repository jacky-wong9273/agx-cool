# DESIGN — poker-v11 (selection, pool, sample, logging)

**Status:** LOCKED with `docs/poker/INTENT_v11.md` (Jacky GO 2026-10-31, [PR #109](https://github.com/jacky-wong9273/agx-cool/pull/109) @ `f6ab4f5`). Implemented on [PR #110](https://github.com/jacky-wong9273/agx-cool/pull/110) into `train/poker-v11`. The full trainer design, with the v10 sections kept and edited where v11 differs, is `poker/v11/DESIGN.md` on that branch. This file is the summary on the docs branch.  
**Not the tip.** MAIN v10 `net3_h505000` stays live. `poker/runscript.js` is untouched.  
**Amendment B (post M7 pilot):** §8. Docs landed 2026-11-04 09:52 HKT with INTENT Amendment B (Expert ACK §5 ~09:45 HKT). §§1–7 are the design PR #110 shipped. Where §8 and §§1–7 disagree, §8 is the post-pilot delta. **Hold code** until second-opinion cloud **bc-4b44c6ad** returns and Jacky GO on impl. **No tip. No MAIN flip. No 20M from this note. No RESUME of the pilot 2M `latest.pt`.**

## 1. What stays (V11-H3)

The learner and reward are v10's:

- **Trunk:** GRU 120 → 128 → Linear → GELU, 113,415 params; the JS tip recomputes the hand from h = 0.
- **Step rewards:** R1 fold −0.02, R2 free-check fold −0.20, R3 check +0.01; aux bonuses annealed to 1/5.
- **Credit:** terminal chip delta / 1000; γ = 1, λ = 0.95, clip 0.2, 3 epochs.
- **Guards:** the explore schedule and `fold_dist_abort`.
- **Off:** clamps and heat.

The optimizer sees the same reward as v10 on the PR #110 trainer. **Amendment B (B5), code held:** one soft size term is added; heat and hard caps stay off. See §8.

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

**Amendment B (§8), code held.** B2 puts `esc5x5` in the plain-mean composite. B1 splits the premium-fold gate into a tip HARD-BLOCK and a pool admission rule. The table above is what PR #110 shipped.

## 3. Pool (V11-M3)

- **Base ids:** `h1v7`, `esc3/4/5`, `v8`, `discrete_v1`.
- **Pinned:** `v10_live`, the MAIN v10 net. Its export hashes to `main`'s `poker/runscript.js`.
- **`best:` ids:** up to 3 confirmed snapshots of this run. They refresh at every eval.
- **PFSP:** the v10 formula. Units are fixed per §4.

## 4. Units (V11-M4)

Platform mbb = delta × 10. `reward_xform.py::raw_mbb` and `league.py::observe_table` change, and `--pfsp-mbb-scale` goes 100 → 10,000. The PFSP weights on the final v10 table are identical to 1e-12. The spike threshold is gone with the spike gate.

**Amendment B (B4), code held.** Escalator floor 0.40 → 0.20, cap stays 1.50, `--pfsp-mbb-scale` 10,000 → 2,500, power stays 1. See §8.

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

**Amendment B (B7), code held.** A later 20M run is a fresh `--out` on the A2 flags, with `--hands` equal to the full budget. **No `RESUME=1` of the pilot 2M `latest.pt`.** Commit `train.log`. The 20M run waits for Jacky GO after the Expert smoke. See §8.

## 8. Amendment B — post M7 pilot (docs only)

**When:** 2026-11-04 09:52 HKT (Asia/Hong_Kong). Expert ACK of §5 picks ~09:45 HKT the same morning.  
**Why:** [DIG #113](https://github.com/jacky-wong9273/agx-cool/pull/113) `docs/poker/DIG_v11_pilot_2m_train.md` @ `d38db85`. The M7 pilot adopted A2 (paired +533 ± 85 vs A0, LCB90 +393; fresh Spearman 1.00). The confirm gate counted diagnostic `discrete_v1x5` folds, so the pool froze (A0 at `net5@250k` LCB +57.7, A1 empty, A2 `net2@2M` LCB +669.6 kept out on four discrete-only folds). Gate-clean nets still lose `mixed5` on both seeds and about −2,600 paired on `esc5x5`. Escalator PFSP weights sat on floor 0.40 because `--pfsp-mbb-scale` 10,000 barely moves the weight, and A2’s premium all-in rate was 0.79 with sized-raise 0.05.  
**What:** the four trainer deltas below, plus the B3/B6/B7 policy rows. Locked text is INTENT Amendment B. This section is the design reading of that text. **Hold code** until **bc-4b44c6ad** returns and Jacky GO on impl.

| ID | Shipped in §§1–7 (PR #110) | Amendment B |
| --- | --- | --- |
| **B1** | §2 gate: any premium (QQ+/AK) first-action fold on any panel rejects `best:` and tip | **Split tip HARD vs pool admission.** **Tip / HARD-BLOCK:** 0 premium (QQ+/AK) first-action folds on the four **composite** panels only. **Pool / `best:` admission:** allow confirms with **0 composite** folds even if `discrete_v1x5` (or other diag-only) > 0. Selection-panel folds on h1v7 / v8 / v10 / mixed still reject. Before any rerun: re-rank saved `panel/*.npz` under this split (incl. A1 weights in `latest.pt`). Concrete: A2 `net2@2M` LCB +669.6 (4 discrete-only folds) **must enter** pool under B1. |
| **B2** | Composite = mean of four: `h1v7x5`, `v8x5`, `v10x5`, `mixed5`. Diagnostics: `discrete_v1x5`, `esc*x5` (confirm, 1,000 deals) | **Plain mean** of h1v7x5 + v8x5 + v10x5 + mixed5 + **esc5x5** (equal weight). **No war-weights** in v1 — esc5’s −2.6k already pulls; weighted C only if re-rank still harvests wars. Diagnostics remaining: `discrete_v1x5`, `esc3x5`, `esc4x5` (report only). |
| **B4** | Escalator floor 0.40 / cap 1.50. `--pfsp-mbb-scale` 10,000, so the v10 PFSP weights match to 1e-12. `--pfsp-power` default 1 | Floor **0.40 → 0.20**, cap **1.50** unchanged. `--pfsp-mbb-scale` **10000 → 2500**, **power 1** (not power 2). 500 mbb loss ≈ +0.20 before clamp. Revisit power 2 only if the next run still floor-pins. Esc share can rise when learners lose to esc / v10_live; seating alone is not curriculum. |
| **B5** | V11-H1: heat off, reward cap off, no SPR jam cap. Optimizer reward matches v10 | Soft penalty **−0.05** (GAE-after-scale) when **open-to / startingStack ≥ 0.50** for **non-premium**. **AA/KK/QQ premium-skip** (full EV). **No dual SPR≤2 rail in v1.** Heat still OFF. Reward-cap / spr-jam hard cap still OFF. Optional harder non-premium open-fraction rail only if the soft penalty fails smoke. `roll_mbb` stays raw. |

**Panel role after B2.** `esc5x5` is a composite panel, so it uses the §2 composite schedule: 500 deals on the screen, 3,000 on the confirm. `discrete_v1x5`, `esc3x5`, and `esc4x5` stay on the diagnostic schedule (confirm, 1,000 deals, report only). SE of C stays the standing combination of the per-panel paired SEs, over the five composite means.

**B1 and B2 stay side by side.** B1’s fold sentence names the four selection panels h1v7 / v8 / v10 / mixed, and it names `discrete_v1x5` as diag-only. B2’s score sentence adds `esc5x5` to the plain mean. Both sentences are the lock. If the second opinion wants one combined rail, that counter comes back with **bc-4b44c6ad**, is folded with AD, and lands in the INTENT before Jacky GO impl.

**Also locked (same trunk):**

| ID | Design consequence |
| --- | --- |
| **B3** | `v10x5` stays in C. An n=4 Spearman under 0.5 is a reason to enlarge the fresh set, not a reason to drop the panel. Drop only if Spearman is still under 0.5 and esc5 and mixed stay in C. Adopting A2 does not depend on dropping `v10x5`. |
| **B6** | Tip eligibility is multi-seed platform (d) plus war counters (seed 9102 and at least four fixed seeds Expert freezes; 240h vs H1-v7 spirit): mean platform mbb, multi_allin_war, \|Δ\|≥10k, near_shove; truncated-core secondary. A later checkpoint has to beat the earlier one on that platform metric. Greedy and the panel composite are smoke evidence. **AD never tips.** |
| **B7** | Fresh `--out`. A2 flags (`--tables 128 --accum 16 --adv-norm batch`). `--hands` is the full budget so anneal matches the horizon. **No `RESUME=1` of pilot 2M `latest.pt`.** Commit `train.log`. |

**Unchanged:** GRU H=128 GELU; R1 −0.02 / R2 −0.20 / R3 +0.01; esc-PFSP seating (with the B4 clamp and scale); A2 arm; heat OFF; hard caps OFF; `v10_live` pin; 120-d; JS recompute on the tip path.

*No tip from this DESIGN delta. No train-code land in the docs PR. Composite ≠ tip go.*

