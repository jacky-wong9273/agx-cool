#!/bin/bash
# 財多身子弱 hierarchical BC. NOT a tip. Does not post and does not edit poker/runscript.js.
#
# This file is a real script in this folder, not a symlink.
# Site format is locked (Jacky 2026-11-02, gpu2gate1). Do not change the
# partition or the conda lines. Copied from docs/TRAINING_SBATCH.md and
# tank/v8/train.sbatch on train/tank-v8.12 at 561ba1df2f5361c3a72d31e7d39b1da27ef4a3e5.
#
# Submit from the poker tree so Slurm can open the log path:
#   cd ~/poker && mkdir -p runs/slurm && sbatch poker/caiduo_hbc/train.sbatch
#
# After conda base, deps.sh installs numpy and a cu124 torch when they are
# missing or torch is not a CUDA build, then re-checks. A failed re-check
# exits before fetch. This follows tank/v10/deps.py on PR #218
# (486e22fa6ca09f76c5bf4f24d4073483a1eea04e) after conda base had no torch.
# Node and quickjs are not installed.
#
# The 54 sealed training projections are in this tree at
# poker/caiduo_hbc/data, named {job_id}_seat{seat}.jsonl. fetch copies the
# files whose sha256 matches the sealed manifest into $DATA. The job writes
# fetch_log.json and replays/ under $DATA, so the default data directory
# stays $HOME/caiduo-hbc/data, outside the checkout. A missing file or a
# hash mismatch exits with that fact. A missing account key is not an error.
# Do not print agx_cool_api_key. This script does not pass fetch --refresh,
# so it does not contact the API.
#
# The job then runs G0 and fits. The fit reads nvidia-smi and exits if a
# process command contains tank.v10, poker/v10/train, or poker.v10. It does
# not kill that process. It caps this process at 0.25 of the card, trains,
# scores G1 and G2, and scores G3 once only after G2 passes. The gradient
# ceiling is 30 minutes. The cu124 install stays inside the two-hour job.
# Checkpoints go to $HOME/caiduo-hbc/runs/size-bb-offset-stopgrad, outside
# this git tree. The fit refuses runs/first-fit and runs/size-bb-v2: both
# already started a gradient. This measurement does not claim those bars
# pass. Queue the job on the batch partition. Do not assume the 4080 is
# free. When the allocation starts, the fit still exits without killing
# anything if nvidia-smi shows tank.v10, poker/v10/train, or poker.v10.
#
# Tell the system the resources you need. Time and cpus can change. The
# partition and the conda lines cannot.
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=02:00:00 --mail-type=ALL
#SBATCH --job-name=caiduo-hbc-bb-offset
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

set -euo pipefail

# If you use Anaconda, initialize it
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base

# His v10 reference was: cd poker/poker/v10
# This trainer is ~/poker/poker/caiduo_hbc. Submit cwd is ~/poker.
cd "$HOME/poker"
cd poker/caiduo_hbc
export PYTHONPATH="$HOME/poker${PYTHONPATH:+:$PYTHONPATH}"

# Install into this conda base only what is missing or the wrong build, then re-check.
. "$HOME/poker/poker/caiduo_hbc/deps.sh"

DATA="${CAIDUO_DATA:-$HOME/caiduo-hbc/data}"
RUN="${CAIDUO_RUN:-$HOME/caiduo-hbc/runs/size-bb-offset-stopgrad}"
mkdir -p "$DATA" "$RUN"

python -m poker.caiduo_hbc fetch --data-dir "$DATA"
python -m poker.caiduo_hbc g0 --data-dir "$DATA"
python -m poker.caiduo_hbc fit --data-dir "$DATA" --run-dir "$RUN"
