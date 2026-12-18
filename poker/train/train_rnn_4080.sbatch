#!/bin/bash
# poker.train cash-rnn v1: the 24-hour distillation + league self-play job on one RTX 4080.
# Not a tip, and not a claim that the result is a Nash equilibrium.
# Partition batch and the 4-CPU / 48-hour resource line follow the site header
# (the node rejected a different CPU or wall-time request; commit e298f6f), while
# Conda initialization (CONDA_SH / CONDA_ENV, default base) and REPO_ROOT are parameterized.
#
# Needs the full24h teacher at runs/cash24/best.pt (pinned by default to s011 of
# job 146369, weights sha256 729309bd...; set TEACHER_SHA256=<sha256> or
# TEACHER_SHA256=any when distilling from freshly trained Stage 1 weights).
# Submit from the repository
# root. Slurm opens --output in that directory before this script runs, so
# runs/slurm must already exist:
#   mkdir -p runs/slurm && sbatch poker/train/train_rnn_4080.sbatch
#
# Tell the system the resources you need.
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL
#SBATCH --job-name=poker-cash-rnn-24h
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

echo "======== VERSION poker-train cash-rnn v1 ========"
echo "host=$(hostname) date=$(date -Is) cpus=${SLURM_CPUS_PER_TASK:-?} job=${SLURM_JOB_ID:-local}"
nvidia-smi -L || true

# 4 CPUs, as in the tank line: the trainer keeps two for the learner thread and
# the evaluation process, so this job runs 2 actors (as job 146369 did). 48
# hours is the Slurm cap; the trainer stops itself at 24h of its own clock
# (23.5h of training, then the final evaluation). Re-submitting resumes
# runs/cashrnn from latest.pt, and exits 0 if final_report.json is there.
export OMP_NUM_THREADS=1
bash poker/train/run_rnn_4080.sh runs/cashrnn runs/cash24/best.pt
