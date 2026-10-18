#!/bin/bash
# poker-v8 continuous-size, 50_000 hands, one GPU. NOT the tip.
#
# REQUIRED EDITS (do not leave the placeholder):
#   --partition=EDIT_PARTITION  -> GPU partition on the RTX 4080 node
#                                  (not IT-191, not Jacky-Desktop, not a login partition)
#   --account=EDIT_ACCOUNT      -> uncomment and set only if the site requires it
#   --gres=gpu:1                -> change if the site wants --gpus=1 or gpu:rtx4080:1
#   --cpus-per-task / --mem / --time are safe defaults; edit if the queue asks.
#
# From poker/v8:
#   mkdir -p runs/slurm
#   sbatch train_50k.sbatch
#   squeue -u "$USER"
#   tail -f runs/slurm/poker-v8-50k-<jobid>.out
#
#SBATCH --job-name=poker-v8-50k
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
export HANDS=50000
export OUT=runs/full_4080_50k
export GREEDY_EVERY=500
export CKPT_EVERY=5000

if [[ -n "${SLURM_SUBMIT_DIR:-}" ]]; then
  cd "${SLURM_SUBMIT_DIR}"
fi
if [[ -f poker/v8/slurm_train_body.sh ]]; then
  cd poker/v8
fi
# shellcheck source=slurm_train_body.sh
source ./slurm_train_body.sh
