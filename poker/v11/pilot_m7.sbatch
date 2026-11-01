#!/bin/bash
# poker-v11 V11-M7 PPO batch pilot. NOT the tip. Does not post and does not touch poker/runscript.js.
#
# Three approved arms, 2,000,000 table-hands each, same --seed / --panel-seed / --confirm-seed,
# each with its own full anneal and the v11 selection + pool:
#   A0 (index 0)  v10 batch: --tables 8 --accum 4, per-update advantage standardisation   (~18 decisions/net/update)
#   A1 (index 1)  A0 + --adv-norm running (per-net EMA, beta 0.99)                         (~18)
#   A2 (index 2)  --tables 128 --accum 16, per-update standardisation                       (~1,165)
# Optional, not part of the approved three (V11-O1 falsifier), submit separately if wanted:
#   A3 (index 3)  A0 + --init-from v10mix
#
# Submit from poker/v11 (after the same EDIT_PARTITION edits as train.sbatch):
#   mkdir -p runs/slurm
#   sbatch pilot_m7.sbatch                  # A0, A1, A2
#   sbatch --array=3 pilot_m7.sbatch        # optional O1 arm
# One GPU only: add a throttle, e.g. sbatch --array=0-2%1 pilot_m7.sbatch
#
# Read the result (CPU only, any box with this folder and the run dirs):
#   python3 pilot_compare.py runs/pilot_m7_A0 runs/pilot_m7_A1 runs/pilot_m7_A2 \
#       --fresh --workers 8 --out runs/pilot_m7_compare.json
#
#SBATCH --job-name=poker-v11-pilot
#SBATCH --partition=EDIT_PARTITION
##SBATCH --account=EDIT_ACCOUNT
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=16G
#SBATCH --time=24:00:00
#SBATCH --array=0-2
#SBATCH --output=runs/slurm/%x-%A_%a.out
#SBATCH --error=runs/slurm/%x-%A_%a.err

echo "======== VERSION poker-v11 ========"
set -euo pipefail
ARM="${SLURM_ARRAY_TASK_ID:-${ARM:-0}}"
case "$ARM" in
  0) ARM_ARGS="--tables 8 --accum 4 --adv-norm batch" ;;
  1) ARM_ARGS="--tables 8 --accum 4 --adv-norm running --adv-beta 0.99" ;;
  2) ARM_ARGS="--tables 128 --accum 16 --adv-norm batch" ;;
  3) ARM_ARGS="--tables 8 --accum 4 --adv-norm batch --init-from v10mix" ;;
  *) echo "unknown pilot arm $ARM (0-3)" >&2; exit 2 ;;
esac
export ARM_ARGS="$ARM_ARGS --seed 20261018 --panel-seed 91110001 --confirm-seed 91119001"
export HANDS="${HANDS:-2000000}"
export OUT="${OUT:-runs/pilot_m7_A${ARM}}"
export PANEL_EVERY="${PANEL_EVERY:-250000}"
export CKPT_EVERY="${CKPT_EVERY:-5000}"
export RESUME="${RESUME:-0}"
echo "pilot arm A${ARM}: ${ARM_ARGS}"

if [[ -n "${SLURM_SUBMIT_DIR:-}" ]]; then
  cd "${SLURM_SUBMIT_DIR}"
fi
if [[ -f poker/v11/slurm_train_body.sh ]]; then
  cd poker/v11
fi
# shellcheck source=slurm_train_body.sh
source ./slurm_train_body.sh
