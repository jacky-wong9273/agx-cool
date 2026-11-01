#!/bin/bash
# tank v8.12a TK-M6 paired gate vs MAIN v7, or the TK-M5 fidelity check. CPU only.
# NOT a tip. Does not post and does not edit tank/runscript.js.
#
#   CAND=runs/v812a-123/train/checkpoints/net_00/top1.pt sbatch gate.sbatch
#   CAND=v7 SEEDS=20 sbatch gate.sbatch          # calibration (a): delta is 0
#   CAND=exports/best.js sbatch gate.sbatch      # calibration (b): must fail
#   FIDELITY=200 sbatch gate.sbatch              # TK-M5 sim fidelity
#
#SBATCH --job-name=tank-v8.12a-gate
#SBATCH --partition=EDIT_PARTITION
##SBATCH --account=EDIT_ACCOUNT
#SBATCH --cpus-per-task=8
#SBATCH --mem=8G
#SBATCH --time=04:00:00
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

echo "======== VERSION tank-v8.12a gate ========"
set -euo pipefail
if [[ -n "${SLURM_SUBMIT_DIR:-}" ]]; then
  cd "${SLURM_SUBMIT_DIR}"
fi
if [[ -f run.sh ]]; then
  VER="$(pwd)"
elif [[ -f tank/v8/run.sh ]]; then
  VER="$(pwd)/tank/v8"
else
  echo "Cannot find tank/v8/run.sh. Submit from the version folder." >&2
  exit 1
fi
WORKERS="${WORKERS:-${SLURM_CPUS_PER_TASK:-8}}"
OUT="${OUT:-$VER/runs/gate-${SLURM_JOB_ID:-local}.json}"
if [[ -n "${FIDELITY:-}" ]]; then
  exec bash "$VER/run.sh" gate --fidelity "$FIDELITY" --workers "$WORKERS" --out "$OUT"
fi
: "${CAND:?set CAND to a .pt, a .js, or v7}"
exec bash "$VER/run.sh" gate --cand "$CAND" --seeds "${SEEDS:-200}" --min-seeds "${MIN_SEEDS:-200}" \
  --workers "$WORKERS" --out "$OUT"
