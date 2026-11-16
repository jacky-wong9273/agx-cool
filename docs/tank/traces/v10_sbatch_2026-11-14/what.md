# What: tank v10 sbatch, 2026-11-14

Base: `train/tank-v10` at `0edd34936ed59b7628e5bd900d6007c6a12f591e`. The locked header was copied from `docs/TRAINING_SBATCH.md` at `561ba1df2f5361c3a72d31e7d39b1da27ef4a3e5`. No `sbatch` was run. No weights were produced.

## Files

| Path | Role |
|---|---|
| `tank/v10/probe.sbatch` | Stage 0 through the Stage 1 learning gate. 4 CPUs, 10 hours, partition `batch`, job name `tank-v10-probe`. Sources `deps.sh` before the bench. |
| `tank/v10/train.sbatch` | Stage 2. 4 CPUs, 48 hours, job name `tank-v10-main`. Reads the learning gate before preflight, and sources `deps.sh` after that gate and before train. |
| `tank/v10/deps.sh`, `tank/v10/deps.py` | Install numpy, quickjs==1.19.4, the cu124 torch wheel and Node 20.20.2 into the active conda env when missing or wrong, then re-check. |
| `tank/v10/job.py` | `apply-workers` writes the run-local config. `require-gate` is the stop. |
| `tank/v10/tests/test_job.py` | Worker choice, gate failure, the locked header, and the install-then-recheck rules. |
| `tank/v10/README.md` | The submit lines, then the commands each sbatch runs. |
| `docs/TRAINING_SBATCH.md` | The 2026-11-02 text, unchanged, with a tank v10 section after it. |
| `docs/tank/V10_IMPLEMENTATION.md` | Section 7 now points at these submits. |

## Header, in both scripts

```bash
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=<10:00:00 or 48:00:00> --mail-type=ALL
#SBATCH --job-name=<tank-v10-probe or tank-v10-main>
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base
cd "$HOME/tank"
```

## Host commands

`0edd3493` is the parent of this branch. The sbatch files, including the install step, are on `cursor/tank-v10-sbatch-7aa9`. Submit that checkout:

```bash
git fetch origin cursor/tank-v10-sbatch-7aa9 && git checkout cursor/tank-v10-sbatch-7aa9
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/probe.sbatch
```

After `runs/probe1/gate_learning.json` records a passing `stage1_learning` gate:

```bash
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/train.sbatch
```

## Order inside `probe.sbatch`

0. `. tank/v10/deps.sh` — install and re-check numpy, quickjs==1.19.4, cu124 torch, Node 20+
1. `python3 -m tank.v10.bench --out runs/bench.json`
2. `python3 -m tank.v10.job apply-workers` from `tank/v10/config.probe.json` into `runs/probe1/config.json`, unless that run already has a checkpoint
3. `python3 -m tank.v10.probe --run runs/capacity`
4. `require-gate` on `runs/capacity/probe.json` / `stage1_capacity`
5. `python3 -m tank.v10.preflight` with that bench and that gate
6. `python3 -m tank.v10.train` on the run-local probe config (`--resume` when `ckpt.pt` is present)
7. `python3 -m tank.v10.evaluate` writing `runs/probe1/gate_learning.json`, then `require-gate` on `stage1_learning`

## Order inside `train.sbatch`

1. `require-gate` on `runs/probe1/gate_learning.json` / `stage1_learning`
2. `require-gate` on `runs/capacity/probe.json` / `stage1_capacity`, and the bench file must exist
3. `. tank/v10/deps.sh` — the same install and re-check, after the gates
4. `apply-workers` from `tank/v10/config.json` into `runs/main1/config.json`, unless that run already has a checkpoint
5. `preflight` with both gates
6. `train` (`--resume` when `ckpt.pt` is present)
7. With `EVAL=1`, validation evaluate and `export` to `runs/main1/tank_v10_export.js`

## Checks run for this note

`bash -n` on both sbatch files and on `tank/v10/deps.sh`. `python3 -W error -m unittest tank.v10.tests.test_job`: 20 passed. The other v10 test modules import torch, which this VM does not have, so they were not re-executed. The 2026-11-02 document is a byte prefix of `docs/TRAINING_SBATCH.md`. No GPU job, no tip.
