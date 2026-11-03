#!/bin/bash
# tank v8.12a TK-M6 paired gate vs MAIN v7, or the TK-M5 fidelity check.
# The gate is CPU work. It still uses the locked site line so the batch
# partition accepts it. NOT a tip. Does not post and does not edit tank/runscript.js.
#
# Site format is locked (Jacky 2026-11-02). docs/TRAINING_SBATCH.md.
#
#   cd ~/tank && mkdir -p runs/slurm
#   CAND=tank/v8/runs/v812a-<job>/train/checkpoints/net_00/top1.pt sbatch tank/v8/gate.sbatch
#   CAND=v7 SEEDS=20 sbatch tank/v8/gate.sbatch          # calibration (a): delta is 0
#   CAND=tank/v8/exports/best.js sbatch tank/v8/gate.sbatch
#   FIDELITY=200 sbatch tank/v8/gate.sbatch              # TK-M5 sim fidelity
#
# Tell the system the resources you need.
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL
#SBATCH --job-name=tank-v8.12a-gate
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

set -euo pipefail

# If you use Anaconda, initialize it
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base

cd "$HOME/tank"
mkdir -p runs/slurm

VER="$HOME/tank/tank/v8"
WORKERS="${WORKERS:-${SLURM_CPUS_PER_TASK:-4}}"
OUT="${OUT:-$VER/runs/gate-${SLURM_JOB_ID:-local}.json}"
echo "======== VERSION tank-v8.12a gate ========"
echo "out=$OUT host=$(hostname) date=$(date -Is)"

if [[ -n "${FIDELITY:-}" ]]; then
  exec bash "$VER/run.sh" gate --fidelity "$FIDELITY" --workers "$WORKERS" --out "$OUT"
fi
: "${CAND:?set CAND to a .pt, a .js, or v7}"
exec bash "$VER/run.sh" gate --cand "$CAND" --seeds "${SEEDS:-200}" --min-seeds "${MIN_SEEDS:-200}" \
  --workers "$WORKERS" --out "$OUT"
