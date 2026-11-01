#!/bin/bash
# poker-v10 league + GAE/PPO trainer. NOT the tip. Does not post and does not touch poker/runscript.js.
#
# Full budget: 20_000_000 table-hands = 10_000_000 seat-hands per learnable bot.
# Override without editing:
#   HANDS=400 OUT=runs/smoke_v10 GREEDY_EVERY=400 sbatch train.sbatch
#
# REQUIRED EDITS before the first submit (a wrong partition is intentionally not filled in):
#   1. Replace EDIT_PARTITION with the GPU partition on the RTX 4080 node.
#      Not a login or desktop partition. Not IT-191. Not Jacky-Desktop.
#   2. Uncomment --account and set it if the site requires an account. Delete the line if it does not.
#   3. Confirm the GPU request. --gres=gpu:1 is typical. Some sites want --gpus=1 or
#      --gres=gpu:rtx4080:1 instead. Keep the form your scheduler accepts.
#   4. Optional: --cpus-per-task, --mem, --time. 96h is a ceiling. If the queue kills the job,
#      resubmit the same OUT with RESUME=1.
#
# Submit from poker/v10 so the log path below lands in poker/v10/runs/slurm/:
#   mkdir -p runs/slurm
#   sbatch train.sbatch
#
#SBATCH --job-name=poker-v10
#SBATCH --partition=EDIT_PARTITION
##SBATCH --account=EDIT_ACCOUNT
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=96:00:00
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

echo "======== VERSION poker-v10 ========"
set -euo pipefail
export HANDS="${HANDS:-20000000}"
export OUT="${OUT:-runs/full_4080_v10_10m}"
export GREEDY_EVERY="${GREEDY_EVERY:-5000}"
export CKPT_EVERY="${CKPT_EVERY:-5000}"
export RESUME="${RESUME:-0}"

if [[ -n "${SLURM_SUBMIT_DIR:-}" ]]; then
  cd "${SLURM_SUBMIT_DIR}"
fi
if [[ -f poker/v10/slurm_train_body.sh ]]; then
  cd poker/v10
fi
# shellcheck source=slurm_train_body.sh
source ./slurm_train_body.sh
