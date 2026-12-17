#!/bin/bash
# poker.train cash-nn v1: the 24-hour league self-play job on one RTX 4080.
# Not a tip, and not a claim that the result is a Nash equilibrium.
# Partition batch follows the site header; time (26h) and cpus (16) are set for
# this job, while Conda initialization (CONDA_SH / CONDA_ENV, default base) and REPO_ROOT are parameterized.
#
# Submit from the repository root. Slurm opens --output in that directory
# before this script runs, so runs/slurm must already exist:
#   mkdir -p runs/slurm && sbatch poker/train/train_24h_4080.sbatch
#
# Tell the system the resources you need.
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=16 --time=26:00:00 --mail-type=ALL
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

# Why 16 CPUs, not the tank pilot's 4: self-play is the bottleneck, one actor
# process per core. Two of the 16 stay with the learner thread and the
# evaluation process, leaving 14 actors (the 16-thread row in
# docs/poker/DESIGN_cash_nn_trainer.md, about 500M hands in 23.5h). The trainer
# reads SLURM_CPUS_PER_TASK, so lowering this one number resizes the run; it
# does not grab every core on the machine. Four CPUs would leave 2 actors.
# Why 26 hours, not 48: the trainer stops itself at 24h of its own clock
# (23.5h of training, then the final evaluation, which it will not wait on
# past 60 minutes). Two extra hours cover startup so Slurm does not kill the
# job first. Re-submitting this script resumes runs/cash24 from latest.pt, and
# exits 0 if final_report.json is already there.
export OMP_NUM_THREADS=1
bash poker/train/run_24h_4080.sh runs/cash24
