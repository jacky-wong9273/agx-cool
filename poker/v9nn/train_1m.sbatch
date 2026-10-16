#!/bin/bash
# poker-v9nn continuous-size, 1_000_000 hands, one GPU. NOT the tip.
#
# REQUIRED EDITS (do not leave the placeholder):
#   --partition=EDIT_PARTITION  -> GPU partition on the RTX 4080 node
#                                  (not IT-191, not Jacky-Desktop, not a login partition)
#   --account=EDIT_ACCOUNT      -> uncomment and set only if the site requires it
#   --gres=gpu:1                -> change if the site wants --gpus=1 or gpu:rtx4080:1
#   --time=48:00:00             -> ceiling, not a prediction. Shorten if the queue caps it.
#
# Annealing is over --hands, so this run is not "the 50k schedule, then more hands".
# Greedy eval is every 5_000 hands (200 fixed deals) so the 1M job is not dominated by eval.
#
# From poker/v9nn:
#   mkdir -p runs/slurm
#   sbatch train_1m.sbatch
#
#SBATCH --job-name=poker-v9nn-1m
#SBATCH --partition=EDIT_PARTITION
##SBATCH --account=EDIT_ACCOUNT
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=48:00:00
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

set -euo pipefail
export HANDS=1000000
export OUT=runs/full_4080_1m
export GREEDY_EVERY=5000
export CKPT_EVERY=5000

if [[ -n "${SLURM_SUBMIT_DIR:-}" ]]; then
  cd "${SLURM_SUBMIT_DIR}"
fi
if [[ -f poker/v9nn/slurm_train_body.sh ]]; then
  cd poker/v9nn
fi
# shellcheck source=slurm_train_body.sh
source ./slurm_train_body.sh
