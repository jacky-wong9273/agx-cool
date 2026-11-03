# GPU-node sbatch format (locked, Jacky 2026-11-02)

**Status:** locked by Jacky, own words, 2026-11-02 ~12:50 HKT. PA does not submit training. Jacky runs these on his GPU node (`gpu2gate1`).

`#SBATCH --partition=EDIT_PARTITION`, plus a `module load` / venv setup, **failed on that node**. Do not ship that pattern again. Do not invent another partition, another conda env, or a venv fallback.

## The format

```bash
#!/bin/bash
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base
# then cd to his tree and run
```

- Partition is **`batch`**. Never `EDIT_PARTITION`. Never leave the partition for someone to fill in.
- Always his Anaconda init and **`conda activate base`**. Do not replace those two lines with `module load` or a venv unless he asks.
- His comment on the reference scripts says the numbers (time, cpus) can be adjusted to the job. The partition and the conda lines cannot.
- Slurm opens `#SBATCH --output` in the directory you submit from, before the script's `cd`. `mkdir -p runs/slurm` there first.

## Trees

| Game | On the GPU node | What runs |
| --- | --- | --- |
| Poker | `~/poker/poker/v11` | `python -u train.py ...` (his v10 reference was `cd poker/poker/v10`) |
| Tank | `~/tank` is the repo root. The trainer is `~/tank/tank/v8/run.sh` | his reference is `cd tank` then `bash tank/v8/run.sh --full`. The extra top `tank/` folder is his, so he can tell the trees apart |

## A new sbatch is a cold start

`sbatch tank/v8/train.sbatch` and `bash tank/v8/run.sh --full` begin at round 1. They do not load a previous export. Path-warm writes `net_00`–`net_03` `.js` and `.weights.json` and does not write `checkpoints/last` or Adam.

Jacky (2026-11-03) is cold-restarting the v8.12a 40k with `BC_GATE=warn sbatch tank/v8/train.sbatch` because pilot `v812a-pilot-139954` cannot be continued. Future tank trains must load an exported net set and start at the next curriculum round (4001 after path-warm). That loader is not built. The requirement is in `docs/tank/PLAN_v8_12_pretrain_2026-10-31.md` and, on PR #111, in `docs/tank/v8/TRAINING.md` and `docs/tank/v8/INTENT_v8_12.md`.

## Submit (he runs these)

```bash
cd ~/poker/poker/v11 && mkdir -p runs/slurm && sbatch pilot_m7.sbatch
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v8/pilot.sbatch
```

Scripts that follow this format: `poker/v11/pilot_m7.sbatch`, `poker/v11/train.sbatch`, `tank/v8/pilot.sbatch`, `tank/v8/train.sbatch`, `tank/v8/gate.sbatch`.

## His two reference scripts

These are the files he sent (plain bash). New sbatch files copy this shape.

Poker:

```bash
#!/bin/bash

# Tell the system the resources you need. Adjust the numbers according to your need, e.g.
# -p batch - use partition/queue named batch
# --time=48:00:00 - set a time limit of 48 hours
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL

#If you use Anaconda, initialize it
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base

# cd your your desired directory and execute your program, e.g.
cd poker/poker/v10
pip install -r requirements.txt
python train.py --hands 20000000 --seats 6 --device cuda --out runs/full_4080_v10_rnnfold
```

Tank:

```bash
#!/bin/bash

# Tell the system the resources you need. Adjust the numbers according to your need, e.g.
# -p batch - use partition/queue named batch
# --time=48:00:00 - set a time limit of 48 hours
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL

#If you use Anaconda, initialize it
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base

# cd your your desired directory and execute your program, e.g.
cd tank
bash tank/v8/run.sh --full
```
