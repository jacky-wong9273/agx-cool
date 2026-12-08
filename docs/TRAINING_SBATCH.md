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

## Tank v10

Same locked rules as above. Partition stays `batch`. The two conda lines stay `. $HOME/anaconda3/etc/profile.d/conda.sh` and `conda activate base`. Time and `--cpus-per-task` are the numbers for these jobs: 4 CPUs (what this farm accepts), 10 hours for the learning probe, 48 hours for the main run.

`~/tank` is the repo root. Each script `cd`s to `$HOME/tank`. Submit from that directory so Slurm can open the log files:

```bash
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/probe.sbatch
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/train.sbatch
```

`tank/v10/probe.sbatch` runs Stage 0 through the Stage 1 learning gate inside the job. `tank/v10/train.sbatch` runs Stage 2 and returns before training when the learning gate is missing or failed. Both are real files under `tank/v10/`.

`tank/v10/finetune.sbatch` is the official-MAIN fine-tune. Same partition, same conda lines, 4 CPUs, one GPU, 4-hour wall. The default data is `docs/tank/traces/2026-12-01_08hkt`. The default output is the third fly, `runs/finetune_official_2026-12-01_adv`; the first and warm flies in `runs/finetune_official_2026-12-01` and `runs/finetune_official_2026-12-01_warm` are left in place. The job ends with a dev screen against the league weights and exports only on verdict `candidate`. `CONFIG` picks the schedule file. It exits if that manifest says the fetch is blocked, or if the output directory already holds a fine-tune. It does not run the probe gates and it does not overwrite `runs/main1`. The fly commands are in `docs/tank/FLY_v10_official_finetune.md`.

```bash
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/finetune.sbatch
cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.finetune_v13_all.json sbatch tank/v10/finetune.sbatch
cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.finetune_v12_all.json sbatch tank/v10/finetune.sbatch
```

`tank/v10/continue.sbatch` is the continuation from the league weights `a9759ab1…`. It uses the same partition, the same conda lines, 4 CPUs, one GPU and a 48-hour wall. One run spans several jobs in one directory. Each job's train process stops itself at `run.max_hours`, 36 for `config.continue_funded.json` and `config.continue_boost.json`. The other 12 hours hold a look in flight, the final look and the bar.

Every job runs `python3 -m tank.v10.status` before preflight, then does only what the run has left. Job 1 names the config; every later job is the same line without it. `CONT` must be a real directory, not a symlink. With no variables set, the job reads the failed `runs/continue_2026-12-03` and exits 0.

The budget, the jobs and the data behind them are in `docs/tank/V10_CONTINUATION_RESUME.md`. The fly page is `docs/tank/FLY_v10_official_finetune.md`.

```bash
cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.continue_funded.json CONT=runs/continue_funded1 sbatch tank/v10/continue.sbatch
cd ~/tank && mkdir -p runs/slurm && CONT=runs/continue_funded1 sbatch tank/v10/continue.sbatch

# Boost-aligned curriculum continuation (actor LR warmup, post-step KL rollback, boost learner seats, strong_anchors guard):
cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.continue_boost.json CONT=runs/continue_boost1 sbatch tank/v10/continue.sbatch
cd ~/tank && mkdir -p runs/slurm && CONT=runs/continue_boost1 sbatch tank/v10/continue.sbatch
```

The first line of each pair is job 1. The second is job 2 and every job after it, submitted once the previous job has ended.

After `conda activate base` and `cd "$HOME/tank"`, every v10 script sources `tank/v10/deps.sh`. That installs numpy, quickjs==1.19.4, the cu124 torch wheel and Node 20 or newer into base when they are missing or wrong, then re-checks them. The host submit line stays the two commands above. The main job reads the learning gate before the install.
