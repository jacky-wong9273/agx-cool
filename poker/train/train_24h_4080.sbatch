#!/bin/bash
# poker.train cash-nn v1: the 24-hour league self-play job on one RTX 4080.
# Not a tip, and not a claim that the result is a Nash equilibrium.
# Partition batch and the 4-CPU / 48-hour resource line follow the GPU-farm site header
# (docs/TRAINING_SBATCH.md; the farm rejected non-4-CPU / non-48h requests, commit e298f6f),
# while Conda initialization (CONDA_SH / CONDA_ENV, default base) and REPO_ROOT are parameterized.
#
# Submit from the repository root. Slurm opens --output in that directory
# before this script runs, so runs/slurm must already exist:
#   mkdir -p runs/slurm && sbatch poker/train/train_24h_4080.sbatch
#
# Tell the system the resources you need.
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL
#SBATCH --job-name=poker-cash-nn-24h
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

set -euo pipefail

# Optional Conda initialization (set CONDA_SH=/path/to/conda.sh if conda is not on PATH).
if [[ -n "${CONDA_SH:-}" ]]; then
  # shellcheck disable=SC1090
  . "$CONDA_SH"
elif command -v conda >/dev/null 2>&1; then
  eval "$(conda shell.bash hook)"
fi
if command -v conda >/dev/null 2>&1; then
  conda activate "${CONDA_ENV:-base}"
fi

# Run from the repository root (SLURM_SUBMIT_DIR under sbatch, or script-relative fallback).
REPO_ROOT="${REPO_ROOT:-${SLURM_SUBMIT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)}}"
cd "$REPO_ROOT"
mkdir -p runs/slurm

echo "======== VERSION poker-train cash-nn v1 ========"
echo "host=$(hostname) date=$(date -Is) cpus=${SLURM_CPUS_PER_TASK:-?} job=${SLURM_JOB_ID:-local}"
nvidia-smi -L || true

# 4 CPUs and 48 hours match the farm batch line that Stage 1 job 146369 and
# train_rnn_4080.sbatch actually ran: two CPUs stay with the learner thread and
# the evaluation process, leaving 2 self-play actors. The trainer reads
# SLURM_CPUS_PER_TASK, so passing sbatch --cpus-per-task=16 on a cluster that
# allows larger allocations scales automatically to 14 actors. 48 hours is the
# Slurm wall cap; the trainer stops itself at 24h of its own clock (23.5h of
# training, then the final evaluation, bounded at 60 minutes). Re-submitting
# this script resumes runs/cash24 from latest.pt, and exits 0 if
# final_report.json is already there.
export OMP_NUM_THREADS=1
bash poker/train/run_24h_4080.sh runs/cash24
