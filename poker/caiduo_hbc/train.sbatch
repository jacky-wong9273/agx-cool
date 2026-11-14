#!/bin/bash
# Hierarchical BC fit for 財多身子弱. NOT a tip. Does not post and does not
# touch poker/runscript.js. Does not checkout train/tank-v10.
#
# The gradient ceiling inside the trainer is 30 minutes. Two hours covers the
# replay download plus that ceiling. This file does not set exclusive mode.
#
# REQUIRED EDITS before the first submit (a wrong partition is intentionally not filled in):
#   1. Replace EDIT_PARTITION with the GPU partition on the RTX 4080 node.
#      Not a login or desktop partition. Not IT-191. Not Jacky-Desktop.
#   2. Uncomment --account and set it if the site requires an account. Delete the line if it does not.
#   3. Confirm the GPU request. --gres=gpu:1 is typical. Some sites want --gpus=1 or
#      --gres=gpu:rtx4080:1 instead. Keep the form your scheduler accepts.
#
# Submit from the repository root, after the venv exists and the three
# variables below are exported (sbatch --export=ALL forwards them):
#   export VENV="$HOME/venv/caiduo-hbc"
#   export CAIDUO_DATA="$HOME/caiduo-hbc/data"
#   export CAIDUO_RUN="$HOME/caiduo-hbc/runs/first-fit"
#   mkdir -p poker/caiduo_hbc/slurm
#   sbatch --export=ALL poker/caiduo_hbc/train.sbatch
#
#SBATCH --job-name=caiduo-hbc
#SBATCH --partition=EDIT_PARTITION
##SBATCH --account=EDIT_ACCOUNT
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=02:00:00
#SBATCH --output=poker/caiduo_hbc/slurm/%x-%j.out
#SBATCH --error=poker/caiduo_hbc/slurm/%x-%j.err

echo "======== caiduo-hbc ========"
set -euo pipefail
if [[ -n "${SLURM_SUBMIT_DIR:-}" ]]; then
  cd "${SLURM_SUBMIT_DIR}"
fi
bash poker/caiduo_hbc/run_fit.sh
