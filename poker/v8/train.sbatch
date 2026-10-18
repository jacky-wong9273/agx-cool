#!/bin/bash
# poker-v8 continuous-size trainer. NOT the tip. Does not post and does not touch poker/runscript.js.
#
# Generic job. Defaults to 50_000 hands. Override without editing:
#   HANDS=1000000 OUT=runs/full_4080_1m GREEDY_EVERY=5000 sbatch train.sbatch
# sbatch exports the submit environment by default, and this script keeps those values.
#
# REQUIRED EDITS before the first submit (a wrong partition is intentionally not filled in):
#   1. Replace EDIT_PARTITION with the GPU partition on the RTX 4080 node.
#      Not a login or desktop partition. Not IT-191. Not Jacky-Desktop.
#   2. Uncomment --account and set it if the site requires an account. Delete the line if it does not.
#   3. Confirm the GPU request. --gres=gpu:1 is typical. Some sites want --gpus=1 or
#      --gres=gpu:rtx4080:1 instead. Keep the form your scheduler accepts.
#   4. Optional: --cpus-per-task, --mem, --time.
#
# Submit from poker/v8 so the log path below lands in poker/v8/runs/slurm/:
#   mkdir -p runs/slurm
#   sbatch train.sbatch
#
#SBATCH --job-name=poker-v8-cont
#SBATCH --partition=EDIT_PARTITION
##SBATCH --account=EDIT_ACCOUNT
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=08:00:00
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

echo "======== VERSION poker-v8 ========"
set -euo pipefail
export HANDS="${HANDS:-50000}"
export OUT="${OUT:-runs/full_4080_v8}"
export GREEDY_EVERY="${GREEDY_EVERY:-500}"
export CKPT_EVERY="${CKPT_EVERY:-5000}"

if [[ -n "${SLURM_SUBMIT_DIR:-}" ]]; then
  cd "${SLURM_SUBMIT_DIR}"
fi
if [[ -f poker/v8/slurm_train_body.sh ]]; then
  cd poker/v8
fi
# shellcheck source=slurm_train_body.sh
source ./slurm_train_body.sh
