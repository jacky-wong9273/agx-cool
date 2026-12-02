#!/bin/bash
# poker.train cash-rnn v1: the 24-hour distillation + league self-play job on one RTX 4080.
# Not a tip, and not a claim that the result is a Nash equilibrium.
# Jacky site format (locked 2026-11-02): the resource line is the tank line.
# The node rejected a different CPU or wall-time request. Do not change it.
# (The line is the one commit e298f6f put in train_24h_4080.sbatch.)
#
# Needs the full24h teacher at runs/cash24/best.pt (s011 of job 146369; the
# trainer checks its weights sha256 729309bd...). Submit from the 4080
# checkout, which is ~/poker (the repo root). Slurm opens --output in that
# directory before this script runs, so the directory must already exist:
#   cd ~/poker && mkdir -p runs/slurm && sbatch poker/train/train_rnn_4080.sbatch
#
# Tell the system the resources you need.
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL
#SBATCH --job-name=poker-cash-rnn-24h
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

set -euo pipefail

# If you use Anaconda, initialize it
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base

# 4080 checkout: ~/poker is the repo root.
cd "$HOME/poker"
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
