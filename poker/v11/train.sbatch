#!/bin/bash
# poker-v11 full budget. NOT the tip. Does not post and does not touch poker/runscript.js.
#
# HOLD: do not submit until pilot_m7.sbatch has been read with pilot_compare.py
# and Jacky has said go. The arm the pilot adopts goes in ARM_ARGS.
#
# Site format is locked (Jacky 2026-11-02, gpu2gate1). Do not change the
# partition or the conda lines. docs/TRAINING_SBATCH.md.
#
# Slurm opens #SBATCH --output in the submit directory, before this script's cd.
# Submit from the tree:
#   cd ~/poker/poker/v11 && mkdir -p runs/slurm && sbatch train.sbatch
#   ARM_ARGS="--tables 128 --accum 16" sbatch train.sbatch
#   HANDS=400 OUT=runs/smoke_v11 PANEL_EVERY=200 sbatch train.sbatch
# If the queue kills the job, resubmit the same OUT and the same HANDS with RESUME=1.
# Do not RESUME=1 a pilot 2M latest.pt into HANDS=20000000 (Amendment B7).
# train.py refuses a checkpoint whose saved --hands differs. A 20M run is a fresh OUT.
#
# Tell the system the resources you need.
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL
#SBATCH --job-name=poker-v11
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

set -euo pipefail

# If you use Anaconda, initialize it
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base

# Your tree: ~/poker/poker/v11
cd "$HOME/poker/poker/v11"
mkdir -p runs/slurm
pip install -r requirements.txt

export HANDS="${HANDS:-20000000}"
export OUT="${OUT:-runs/full_4080_v11}"
export PANEL_EVERY="${PANEL_EVERY:-250000}"
export CKPT_EVERY="${CKPT_EVERY:-5000}"
export RESUME="${RESUME:-0}"
export ARM_ARGS="${ARM_ARGS:-}"

# shellcheck source=slurm_train_body.sh
source ./slurm_train_body.sh
