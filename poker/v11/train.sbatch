#!/bin/bash
# poker-v11 league + GAE/PPO trainer, full budget. NOT the tip. Does not post and does not touch poker/runscript.js.
#
# HOLD: do not submit the full run until the V11-M7 pilot (pilot_m7.sbatch) has been
# read with pilot_compare.py and Jacky has said go. The arm the pilot adopts goes in ARM_ARGS.
#
# Full budget: 20_000_000 table-hands = 10_000_000 seat-hands per learnable bot.
# Override without editing:
#   HANDS=400 OUT=runs/smoke_v11 PANEL_EVERY=200 sbatch train.sbatch
#   ARM_ARGS="--tables 128 --accum 16" sbatch train.sbatch        # if the pilot adopts A2
#
# REQUIRED EDITS before the first submit (a wrong partition is intentionally not filled in):
#   1. Replace EDIT_PARTITION with the GPU partition on the RTX 4080 node.
#      Not a login or desktop partition. Not IT-191. Not Jacky-Desktop.
#   2. Uncomment --account and set it if the site requires an account. Delete the line if it does not.
#   3. Confirm the GPU request. --gres=gpu:1 is typical. Some sites want --gpus=1 or
#      --gres=gpu:rtx4080:1 instead. Keep the form your scheduler accepts.
#   4. Optional: --cpus-per-task (panel workers = cpus - 1), --mem, --time. 96h is a ceiling.
#      If the queue kills the job, resubmit the same OUT with RESUME=1.
#
# Submit from poker/v11 so the log path below lands in poker/v11/runs/slurm/:
#   mkdir -p runs/slurm
#   sbatch train.sbatch
#
#SBATCH --job-name=poker-v11
#SBATCH --partition=EDIT_PARTITION
##SBATCH --account=EDIT_ACCOUNT
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=16G
#SBATCH --time=96:00:00
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

echo "======== VERSION poker-v11 ========"
set -euo pipefail
export HANDS="${HANDS:-20000000}"
export OUT="${OUT:-runs/full_4080_v11}"
export PANEL_EVERY="${PANEL_EVERY:-250000}"
export CKPT_EVERY="${CKPT_EVERY:-5000}"
export RESUME="${RESUME:-0}"
export ARM_ARGS="${ARM_ARGS:-}"

if [[ -n "${SLURM_SUBMIT_DIR:-}" ]]; then
  cd "${SLURM_SUBMIT_DIR}"
fi
if [[ -f poker/v11/slurm_train_body.sh ]]; then
  cd poker/v11
fi
# shellcheck source=slurm_train_body.sh
source ./slurm_train_body.sh
