#!/bin/bash
# poker.train cash-rnn trace fine-tune (rnn-trace-ft): the live v12 weights
# (runs/cashrnn/best.pt, s021 of job 146966) fine-tuned offline on collected
# official MAIN poker-4-cash traces, on one RTX 4080.
# Not a tip, not an official result, and not a claim that the result is a Nash equilibrium.
# Jacky site format (locked 2026-11-02): the resource line is the tank line.
# The node rejected a different CPU or wall-time request. Do not change it.
# (The line is the one commit e298f6f put in train_24h_4080.sbatch.)
#
# Needs runs/cashrnn/best.pt (trace_ft checks its weights sha256 631283ea...)
# and the official corpora under ~/poker-official-traces/<window>/ with their
# replay/ folders (replays are not in git). Only matches whose behavior policy
# is identified (v12, source_hash 4dcd1948...) give trainable own decisions; a
# corpus of v11 matches alone stops with "no usable own decisions".
# Submit from the 4080 checkout, which is ~/poker (the repo root). Slurm opens
# --output in that directory before this script runs, so it must already exist:
#   cd ~/poker && mkdir -p runs/slurm && sbatch poker/train/train_trace_ft_4080.sbatch
#
# Tell the system the resources you need.
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL
#SBATCH --job-name=poker-cash-rnn-trace-ft
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

set -euo pipefail

# If you use Anaconda, initialize it
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base

# 4080 checkout: ~/poker is the repo root.
cd "$HOME/poker"
mkdir -p runs/slurm

echo "======== VERSION poker-train cash-rnn trace-ft v1 ========"
echo "host=$(hostname) date=$(date -Is) cpus=${SLURM_CPUS_PER_TASK:-?} job=${SLURM_JOB_ID:-local}"
nvidia-smi -L || true

# The dataset build re-simulates every hand on the CPUs (one worker per CPU);
# the fine-tune is minutes on the GPU. 48 hours is the Slurm cap, not the
# expected time. Re-submitting reuses runs/trace_ft/data and exits 0 if
# runs/trace_ft/run/final_report.json is there.
export OMP_NUM_THREADS=1
bash poker/train/run_trace_ft_4080.sh "$HOME/poker-official-traces" runs/cashrnn/best.pt runs/trace_ft
