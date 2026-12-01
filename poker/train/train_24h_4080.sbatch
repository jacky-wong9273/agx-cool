#!/bin/bash
# poker.train cash-nn v1: the 24-hour league self-play job on one RTX 4080.
# Not a tip, and not a claim that the result is a Nash equilibrium.
# Jacky site format (locked 2026-11-02): partition batch + conda base.
# Time and cpus are set for this job. The partition and the conda lines are not.
#
# Submit from the 4080 checkout, which is ~/poker (the repo root). Slurm opens
# --output in that directory before this script runs, so the directory must
# already exist:
#   cd ~/poker && mkdir -p runs/slurm && sbatch poker/train/train_24h_4080.sbatch
#
# Tell the system the resources you need.
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=16 --time=26:00:00 --mail-type=ALL
#SBATCH --job-name=poker-cash-nn-24h
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

set -euo pipefail

# If you use Anaconda, initialize it
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base

# 4080 checkout: ~/poker is the repo root.
cd "$HOME/poker"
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
