#!/bin/bash
# tank v8.8 ability-scale trainer. NOT a tip. Does not post and does not edit tank/runscript.js.
#
# Copying the tank/ folder is enough. Submit from this version folder:
#   mkdir -p runs/slurm
#   sbatch train.sbatch
#
# REQUIRED before the first submit:
#   Replace EDIT_PARTITION with the GPU partition. Not a login node.
#
#SBATCH --job-name=tank-v8.8
#SBATCH --partition=EDIT_PARTITION
##SBATCH --account=EDIT_ACCOUNT
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=96:00:00
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

echo "======== VERSION tank-v8.8 ========"
set -euo pipefail
if [[ -n "${SLURM_SUBMIT_DIR:-}" ]]; then
  cd "${SLURM_SUBMIT_DIR}"
fi
if [[ -f run.sh ]]; then
  VER="$(pwd)"
elif [[ -f v8.8/run.sh ]]; then
  VER="$(pwd)/v8.8"
elif [[ -f tank/v8.8/run.sh ]]; then
  VER="$(pwd)/tank/v8.8"
elif [[ -f tank/v8/run.sh ]]; then
  VER="$(pwd)/tank/v8"
else
  echo "Cannot find tank v8.8 run.sh. Submit from the version folder." >&2
  exit 1
fi
exec bash "$VER/run.sh" --full
