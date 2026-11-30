#!/bin/bash
# cfr-blueprint-v1. NOT a tip. Does not post and does not edit poker/runscript.js.
#
# Coarse external-sampling Monte Carlo CFR on the local 6-max engine, then a
# distillation into one act(view). No depth-limited search. No Nash claim.
# The sealed train and inner splits are a scorecard after the fit. Holdout
# is not parsed. G1 and G2 are reported and are not the training target.
#
# Site format is locked (Jacky 2026-11-02, gpu2gate1). Do not change the
# partition or the conda lines.
#
# Submit from the poker checkout, not from ~/tank:
#   cd ~/poker && mkdir -p runs/slurm && sbatch poker/cfr_blueprint/train.sbatch
#
# conda base on the 4080 does not ship PyTorch. deps.sh installs numpy and a
# cu124 torch when they are missing or torch is not a CUDA build, then
# re-checks. A failed re-check exits before CFR.
#
# The script asks nvidia-smi for compute apps and exits without killing
# anything if a command contains tank.v10, poker/v10/train, or poker.v10.
# It does not compare hostnames. It caps this process at 0.25 of the one
# GPU whose name contains 4080 (16 GB device). Checkpoints go to
# $HOME/poker-cfr/runs/blueprint-v1, outside this git tree and outside tank.
#
# Queue behind a running tank job by submitting this sbatch while that job
# is still allocated. Do not start a second GPU program by hand. If this
# job starts while tank is still on the card, it exits and leaves tank alone.
#
# Tell the system the resources you need. Time and cpus can change. The
# partition and the conda lines cannot.
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=08:00:00 --mail-type=ALL
#SBATCH --job-name=cfr-blueprint-v1
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

set -euo pipefail

. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base

cd "$HOME/poker"
export PYTHONPATH="$HOME/poker${PYTHONPATH:+:$PYTHONPATH}"

. "$HOME/poker/poker/cfr_blueprint/deps.sh"

RUN="${CFR_RUN:-$HOME/poker-cfr/runs/blueprint-v1}"
mkdir -p "$RUN"
python -m poker.cfr_blueprint train --run-dir "$RUN"
