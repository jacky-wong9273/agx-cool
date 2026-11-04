# poker-v11: v10 learner, duplicate-panel selection, MAIN v10 pinned

Offline trainer for Jacky's compute node. **Not a tip.** Does not replace `poker/runscript.js`, does not post to agx.cool, and does not move MAIN or TEST. MAIN v10 (`net3_h505000`) stays the live tip.

## Why

v10 was a real live improvement: +807 mbb/hand at n=435 against v9's −52.7 (docs/REVIEW_training_paradigm_reward_2026-10-31.md §1.2). What failed was around the learning loop, not the loop itself:

- the snapshot pick, a 200-hand fixed-deal self-play key whose rank correlation with a 3,000-deal duplicate panel was 0.02–0.17 (`docs/poker/traces/pretrain_2026-10-31/panel_stability.json`);
- a frozen pool that stopped changing at 770k of 20M hands (`pool_composition.json`);
- about 18 decisions per PPO update per net;
- a 100× unit error in every trainer mbb.

v11 fixes those and keeps the v10 reward term for term. Plan and evidence: `docs/poker/PLAN_v11_pretrain_2026-10-31.md` on the docs branch (PR #109). Design: [DESIGN.md](DESIGN.md).

## What changed from v10

| Plan ID | Change |
| --- | --- |
| V11-M1 | Folder `poker/v11`, `arch=poker-v11`. A v10 `latest.pt` does not resume. |
| V11-M2 | Snapshots are picked by a **duplicate panel paired against MAIN v10** (h1v7x5, v8x5, v10x5, mixed5, esc5x5, equal weight), ranked by the confirm LCB90 of the composite. Screen 6 nets at 500 deals on fresh seeds every 250k hands; confirm up to 2 at 3,000 deals on a fixed seed set; global top-3. The greedy self-play key, the baselines, and the spike gate are gone. Composite LCB is not a tip. |
| V11-M3 | `v10_live` (MAIN v10) is pinned in the frozen pool. `best:` refreshes from the confirmed league at every eval. |
| V11-M4 | Platform mbb = delta × 10 (v10 logged delta / 10). `--pfsp-mbb-scale` 10,000, so PFSP weights are numerically identical. |
| V11-M5 | A snapshot with any premium (QQ+/AK) first-action fold on a **composite** panel cannot enter `best:`. Diagnostic folds (`discrete_v1x5`, esc3x5, esc4x5) are reported and do not veto. VPIP/PFR/committed share are reported. |
| V11-M6 | `train.log` (first line `======== VERSION poker-v11 ========`), `eval.csv` every 1,000 hands, `panel.csv`. |
| V11-M7 | `--adv-norm running`; `pilot_m7.sbatch` (arms A0/A1/A2); `pilot_compare.py`. |
| V11-O1 | `--init-from v10mix`, opt-in. The default start stays Gaussian; O1 is pilot arm A3. |
| held | No anti-war lever, reward cap, SPR jam cap, heat, or trimmed metric (V11-H1/H2). R1–R3, aux, escalators, GRU, features unchanged (V11-H3). |

## Frozen pool

`frozen/PROVENANCE.md` has sources and sha256 for every file.

- `h1v7` rule bot, `esc3`/`esc4`/`esc5` escalators (unless `--no-escalators`).
- `v8` MAIN v8 `net1_h1440000`, `discrete_v1` TEST v1 `net4_h14000`.
- `v10_live` MAIN v10 `net3_h505000`, pinned. Its export hashes to `poker/runscript.js` on `main`.
- `best:` up to 3 confirmed snapshots of this run.

## Order of runs

1. **Pilot (V11-M7), must run first.** `sbatch pilot_m7.sbatch` runs A0, A1, A2 at 2M table-hands each. Optional `sbatch --array=3 pilot_m7.sbatch` runs the O1 arm.
2. **Read it.** `python3 pilot_compare.py runs/pilot_m7_A0 runs/pilot_m7_A1 runs/pilot_m7_A2 --fresh --workers 8 --out runs/pilot_m7_compare.json`. It prints the adopted arm (A1/A2 only if paired LCB90 vs A0 > 0), wall-clock per arm, and the M2 overfit falsifier.
3. **Full run (HOLD until Jacky's go).** `ARM_ARGS="<adopted arm flags>" sbatch train.sbatch`: 20M table-hands, `runs/full_4080_v11`.

Exact commands each script runs (checked with a `python` shim):

```text
A0  python -u train.py --hands 2000000 --seats 6 --device cuda --panel-every 250000 --panel-workers 3 --ckpt-every 5000 --out runs/pilot_m7_A0 --tables 8 --accum 4 --adv-norm batch --seed 20261018 --panel-seed 91110001 --confirm-seed 91119001
A1  ... --out runs/pilot_m7_A1 --tables 8 --accum 4 --adv-norm running --adv-beta 0.99 --seed 20261018 --panel-seed 91110001 --confirm-seed 91119001
A2  ... --out runs/pilot_m7_A2 --tables 128 --accum 16 --adv-norm batch --seed 20261018 --panel-seed 91110001 --confirm-seed 91119001
A3  ... --out runs/pilot_m7_A3 --tables 8 --accum 4 --adv-norm batch --init-from v10mix --seed 20261018 --panel-seed 91110001 --confirm-seed 91119001
full python -u train.py --hands 20000000 --seats 6 --device cuda --panel-every 250000 --panel-workers 3 --ckpt-every 5000 --out runs/full_4080_v11
```

Submit on Jacky's GPU node from the tree. The sbatch format is locked (`-p batch`, `conda activate base`, `~/poker/poker/v11`); do not edit the partition or the conda lines. See `docs/TRAINING_SBATCH.md`.

```bash
cd ~/poker/poker/v11 && mkdir -p runs/slurm
sbatch pilot_m7.sbatch                  # one GPU: sbatch --array=0-2%1 pilot_m7.sbatch
sbatch --array=3 pilot_m7.sbatch        # optional O1 arm
```

`--cpus-per-task=4`, so panel workers are 3. If the queue kills a job, resubmit the same `OUT` and the same `HANDS` with `RESUME=1`. Do not resume a pilot 2M `latest.pt` into a 20M `--hands`; that run is a fresh `--out`. Running several trainers on one box by hand needs `OMP_NUM_THREADS=1`, or torch thread oversubscription slows the panels by orders of magnitude.

## Where a run writes

| Path | What | Commit after the run? |
| --- | --- | --- |
| `runs/<run>/train.log` | stdout + stderr; first line names the version; a line every 1,000 hands, a `PANEL` line every eval | yes (M6) |
| `runs/<run>/eval.csv` | rolling platform mbb per net every 1,000 hands | yes (M6) |
| `runs/<run>/panel.csv` | one row per (eval, stage, net): composite, SE, LCB90, gate, and per panel paired mbb, SE, absolute mbb, VPIP, PFR, committed/VPIP, premium folds, committed vs other mbb | yes (M6) |
| `runs/<run>/best3.json` | league (top-3 by confirm LCB90) with panel and behaviour blocks, gate rejects, last screen, MAIN v10 reference, final confirm of all 6 nets, wall and panel seconds | yes (M6) |
| `runs/<run>/panel/*.npz` | per-deal confirm arrays (needed by `pilot_compare.py`) | pilot: yes; full run: league + final only |
| `runs/<run>/snapshots/netK_h*_lcb*.pt` | league snapshots only (`arch: poker-v11`) | the picked one |
| `runs/<run>/latest.pt` | resume (nets, optimisers, PFSP, league, panel state, adv stats, rng) | optional |
| `runs/<run>/gaussian_net0.pt`, `export_net0.pt` | init and end-of-run net0 for export `--check`; not picks | no |

## Panel cost

Measured 3,487 hands/s on one CPU core. At the defaults a screen is 84,000 hands (about 24 s) and a confirm is 96,000 hands per net (about 28 s), so an eval is about 1.3 min single-core, and a 20M run (80 evals plus the final 6-net confirm) adds about 2 h single-core. `--panel-workers` divides that.

## CPU smoke

```bash
python3 train.py --hands 400 --tables 4 --accum 2 --panel-every 200 --panel-screen-deals 20 \
  --panel-confirm-deals 40 --panel-diag-deals 10 --spike-min-hands 0 --ckpt-every 400 \
  --out runs/smoke_v11 --device cpu --seats 6
python3 export_js.py --ckpt runs/smoke_v11/gaussian_net0.pt --out export/smoke_gaussian_net0.js --check
```

On this tree (CPU, 2026-11-01): illegal 0; two panel evals (3–4 s each), the league filled, gate rejects logged (random-init nets fold premiums). A `--resume` to 408 hands continued the league. Export `--check`: 1,163 KiB (cap 4,096), 718 views, logit max-abs 9.95e-8, 0 action mismatches, 0 illegal, act mean 0.160 ms, worst 7.3 ms. `export/smoke_gaussian_net0.js` is that file and is not a tip.

## Tests

From `poker/v11/`:

```bash
python3 test_gae.py
python3 test_league.py
python3 test_h1v7.py
python3 test_cuts.py
python3 test_rnn_fold.py
python3 test_v11.py
node test_mask.js
```

`test_v11.py` covers the unit fix (the final v10 PFSP table gives the same weights to 1e-12), the panel port (LIVE on 5×H1-v7 at 3,000 deals reproduces the offline −580.1 ± 132.1), MAIN v10 vs itself = 0, paired/composite math, the premium gate, `--init-from v10mix`, `--adv-norm running`, a trainer smoke, and `pilot_compare.py`.

## v10 notes that still hold

Trunk, step rewards, clamps, heat, `fold_dist_abort`, counters, the continuous raise head, and the JS export are the v10 ones; see [DESIGN.md](DESIGN.md). `--hands` is table-hands; seat-hands per bot = `--hands / 2`; 20M table-hands = 10M seat-hands per bot. A ReLU MLP `.pt` does not load.
