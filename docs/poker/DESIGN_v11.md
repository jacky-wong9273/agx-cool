# DESIGN — poker-v11 (selection, pool, sample, logging)

**Status:** LOCKED with `docs/poker/INTENT_v11.md` (Jacky GO 2026-10-31, [PR #109](https://github.com/jacky-wong9273/agx-cool/pull/109) @ `f6ab4f5`). Implemented on [PR #110](https://github.com/jacky-wong9273/agx-cool/pull/110) into `train/poker-v11`. The full trainer design, with the v10 sections kept and edited where v11 differs, is `poker/v11/DESIGN.md` on that branch. This file is the summary on the docs branch.  
**Not the tip.** MAIN v10 `net3_h505000` stays live. `poker/runscript.js` is untouched.  
**Amendment B §5b (post M7 pilot):** §8. Revised 2026-11-04 ~10:15 HKT after [REVIEW #115](REVIEW_v11_pilot_locks_second_opinion.md) (bc-4b44c6ad @ `741f082a`); Expert ACK §5b recorded 2026-11-04 10:18 HKT. This supersedes the §8 body from `7fdee4ce`. §§1–7 are the design PR #110 shipped. Where §8 and §§1–7 disagree, §8 is the post-pilot delta. **Hold code** until Jacky GO on impl. **No tip. No MAIN flip. No 20M from this note. No RESUME of the pilot 2M `latest.pt`.** `--pfsp-mbb-scale` stays 10,000. Soft size/SPR stays deferred.

## 1. What stays (V11-H3)

The learner and reward are v10's:

- **Trunk:** GRU 120 → 128 → Linear → GELU, 113,415 params; the JS tip recomputes the hand from h = 0.
- **Step rewards:** R1 fold −0.02, R2 free-check fold −0.20, R3 check +0.01; aux bonuses annealed to 1/5.
- **Credit:** terminal chip delta / 1000; γ = 1, λ = 0.95, clip 0.2, 3 epochs.
- **Guards:** the explore schedule and `fold_dist_abort`.
- **Off:** clamps and heat.

The optimizer sees the same reward as v10 on the PR #110 trainer. **Amendment B §5b (B5), code held:** soft size/SPR is deferred. Heat, reward-cap, spr-jam, and size-aux stay as shipped. The candidate −0.05 is a name only. See §8.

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

**Amendment B §5b (§8), code held.** B2 adds `esc5x5` as a fifth equal panel of the plain mean. On the pilot that leaves the A2 top-3 unchanged and moves best LCB +669.6 → −18.2. B1 splits tip HARD-BLOCK from pool admission. The table above is what PR #110 shipped.

## 3. Pool (V11-M3)

- **Base ids:** `h1v7`, `esc3/4/5`, `v8`, `discrete_v1`.
- **Pinned:** `v10_live`, the MAIN v10 net. Its export hashes to `main`'s `poker/runscript.js`.
- **`best:` ids:** up to 3 confirmed snapshots of this run. They refresh at every eval.
- **PFSP:** the v10 formula. Units are fixed per §4.

## 4. Units (V11-M4)

Platform mbb = delta × 10. `reward_xform.py::raw_mbb` and `league.py::observe_table` change, and `--pfsp-mbb-scale` goes 100 → 10,000. The PFSP weights on the final v10 table are identical to 1e-12. The spike threshold is gone with the spike gate.

**Amendment B §5b (B4), code held.** Escalator floor 0.40 → 0.20, cap stays 1.50, `--pfsp-mbb-scale` stays 10,000, power stays 1. Do not ship scale 2500. See §8.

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

**Amendment B §5b hygiene.** On `f111a25`, `panel.csv` is the `db56e74` body appended twice and `eval.csv` is the same copy twice with a second header. Dedupe both, or read `db56e74`, before any re-rank. See §8.

## 7. Launch

Jacky runs this on his GPU node. The sbatch format is locked: partition `batch`, `conda activate base`, tree `~/poker/poker/v11`. Do not ship `EDIT_PARTITION` and do not replace conda with a module or a venv. See [TRAINING_SBATCH.md](../TRAINING_SBATCH.md).

```bash
cd ~/poker/poker/v11 && mkdir -p runs/slurm
sbatch pilot_m7.sbatch                     # A0 A1 A2; --array=0-2%1 on one GPU; --array=3 adds O1
python3 pilot_compare.py runs/pilot_m7_A0 runs/pilot_m7_A1 runs/pilot_m7_A2 --fresh --workers 8 --out runs/pilot_m7_compare.json
ARM_ARGS="<adopted arm flags>" sbatch train.sbatch   # 20M table-hands, HOLD until Jacky's go
```

**Amendment B §5b (B7), code held.** A later 20M run is a fresh `--out` on the A2 flags, with `--hands` equal to the full budget. **No `RESUME=1` of the pilot 2M `latest.pt`.** No `--init-from` of that checkpoint unless Jacky names the file. Commit `train.log`. The 20M run waits for Jacky GO. See §8.

## 8. Amendment B §5b — post M7 pilot (docs only)

**When:** §5b revised 2026-11-04 ~10:15 HKT; Expert ACK recorded 2026-11-04 10:18 HKT (Asia/Hong_Kong). Supersedes the §8 text at `7fdee4ce` (09:52 HKT, scale 2500 and a live soft-size term).  
**Why:** [DIG #113](https://github.com/jacky-wong9273/agx-cool/pull/113) @ `d38db85` and [REVIEW #115](REVIEW_v11_pilot_locks_second_opinion.md) (bc-4b44c6ad @ `741f082a`). A2 beat A0 (paired +533 ± 85, LCB90 +393; split-gate vs A0 best still +352 ± 76, LCB90 +227). Equal-weight `esc5x5` does not change the A2 top-3 (paired span −2783..−2491; Pearson of 4-panel vs 5-panel LCB 0.991) and flips best LCB **+669.6 → −18.2**. A2 explored esc5 is only **−114**, so the 0.40 floor adds +0.012 (draw share 25.8% → 25.1% at floor 0.20). A scale cut that bites −114 also amplifies explored `v10_live` **−469**, and the escalator clamp does not apply to `v10_live`. Premium all-in is **0.787** (70491/89542). Existing spr-jam, size-aux, and heat flags do not move that rate.  
**What:** the rows below. Locked text is INTENT Amendment B §5b. **Hold code** until Jacky GO on impl.

| ID | Shipped in §§1–7 (PR #110) | Amendment B §5b |
| --- | --- | --- |
| **B1** | §2 gate: any premium (QQ+/AK) first-action fold on any panel rejects `best:` and tip | **Split tip HARD vs pool admission.** Tip / HARD-BLOCK: 0 premium first-action folds on the **composite** panels only (screen already uses `--panels`). Pool / `best:`: 0 composite folds may enter even if `discrete_v1x5` (or other diag-only) > 0. One composite-panel fold still rejects (A1 `net5@2M`, one v10x5 fold, LCB +761, stays out). A2 `net2@2M` LCB +669.6 (4 discrete-only) **must enter** the pool. Before re-rank: **dedupe** `panel.csv` / `eval.csv` after the `f111a25` double-append (or read `db56e74`); join `*_pf` to the npz; do not invent snapshot paths for unsaved nets. |
| **B2** | Composite = mean of four: `h1v7x5`, `v8x5`, `v10x5`, `mixed5`. Diagnostics: `discrete_v1x5`, `esc*x5` (confirm, 1,000 deals) | **Plain mean** of h1v7x5 + v8x5 + v10x5 + mixed5 + **esc5x5** (fifth **equal** panel). **No war-weights** — no coefficient is locked. Document the pilot arithmetic: A2 top-3 unchanged; best LCB **+669.6 → −18.2**; composite ≠ tip; “LCB90 > 0” is not a reading of the old +585. Diagnostics remaining: `discrete_v1x5`, `esc3x5`, `esc4x5`. Confirm-npz re-rank ≠ screen re-rank. |
| **B4** | Escalator floor 0.40 / cap 1.50. `--pfsp-mbb-scale` 10,000. `--pfsp-power` default 1 | Floor **0.40 → 0.20**, cap **1.50** unchanged. **`--pfsp-power` stays 1.** **`--pfsp-mbb-scale` stays 10000.** Floor-only edit on A2 ≈ 25.8% → 25.1% esc draw share. A later scale cut has to name the number and scope the bite so `v10_live` cannot dominate (explored esc5 −114 vs v10_live −469). Do **not** ship scale 2500 from the superseded §5. |
| **B5** | V11-H1: heat off, reward cap off, no SPR jam cap. Optimizer reward matches v10 | **DEFER** soft size/SPR for this land. Candidate mag **−0.05** @ open/stack ≥ 0.50 non-premium stays a name only. Do not flip `--reward-cap-bb`, `--spr-jam-cap-bb`, `--size-aux-coef`, or heat. Those skip premiums, hinge only on postflop short raises, or never see the all-in class. Heat OFF. Hard caps OFF. |

**Panel role after B2.** `esc5x5` joins `--panels` as a fifth equal member, so a later run scores it on the §2 composite schedule (500 deals on the screen, 3,000 on the confirm) with the standing unweighted mean and the per-panel SEs combined as they are now, over five panels. The pilot itself never screened esc5 (confirm only, 1,000 deals). A confirm-npz re-rank is not a screen re-rank. `discrete_v1x5`, `esc3x5`, and `esc4x5` stay report-only.

**Re-rank hygiene.** `f111a25` appended `panel.csv` twice and duplicated `eval.csv` with a second header. Dedupe both, or read `db56e74`, before any re-rank assert. Join `*_pf` to the npz. Split-gate #1/#2 (`net2@2M`, `net5@2M`) live only inside `latest.pt`. Smoke the three saved snapshot files in INTENT §2. Do not treat a `latest.pt` slice as one of those files.

**Also locked (same trunk):**

| ID | Design consequence |
| --- | --- |
| **B3** | `v10x5` stays in C. Spearman 0.40 on n=4 is a reason to enlarge the fresh set. Drop only if Spearman is still under 0.5 and esc5 and mixed stay in C. Adopting A2 does not depend on dropping `v10x5` (without it, 5-panel means go negative for gate-clean nets). |
| **B6** | Tip eligibility is multi-seed platform (d) plus war counters (seed 9102 and at least four fixed seeds Expert freezes; 240h vs H1-v7 spirit), including after esc5 joins C. The sign flip to LCB −18.2 is a label change. A later checkpoint has to beat the earlier one on that platform metric. Greedy and the panel composite are smoke evidence. **AD never tips.** |
| **B7** | Fresh `--out`. A2 flags (`--tables 128 --accum 16 --adv-norm batch`). `--hands` is the full budget so anneal matches the horizon. **No `RESUME=1` of pilot 2M `latest.pt`** (update 977 at a 20M target reopens cosine t≈0.053, lr ~3e-4, ε 0.14, and reloads Adam). No `--init-from` of that checkpoint unless Jacky names the file. Commit `train.log`. |

**Unchanged:** GRU H=128 GELU; R1 −0.02 / R2 −0.20 / R3 +0.01; esc-PFSP seating with the B4 floor only; A2 arm; heat OFF; hard caps OFF; `--pfsp-mbb-scale` 10000; `--pfsp-power` 1; `v10_live` pin; 120-d; JS recompute on the tip path.

*No tip from this DESIGN delta. Hold train code until Jacky GO. Composite ≠ tip go.*


