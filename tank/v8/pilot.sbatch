#!/bin/bash
# tank v8.12a pilot: BC (warn) then rounds 1-4000. NOT a tip.
# Jacky site format: partition batch + conda base.
#
# Tell the system the resources you need.
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL
#SBATCH --job-name=tank-v8.12a-pilot
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

set -euo pipefail

# If you use Anaconda, initialize it
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base

# Your tree: ~/tank/tank/v8  (same layout as your tank reference: cd tank && bash tank/v8/run.sh)
cd "$HOME/tank"
mkdir -p tank/v8/runs/slurm

VER="$HOME/tank/tank/v8"
OUT="${OUT:-$VER/runs/v812a-pilot-${SLURM_JOB_ID:-local}}"
WORKERS="${WORKERS:-${SLURM_CPUS_PER_TASK:-4}}"
BC_GATE="${BC_GATE:-warn}"
BC_MATCHES="${BC_MATCHES:-400}"
mkdir -p "$OUT"

echo "======== VERSION tank-v8.12a pilot ========"
echo "out=${OUT} bc_gate=${BC_GATE} host=$(hostname) date=$(date -Is)"
nvidia-smi -L || true

INIT=()
if [[ "${SKIP_BC:-0}" != "1" ]]; then
  set +e
  bash "$VER/run.sh" bc --out "$OUT/bc" --matches "$BC_MATCHES" --workers "$WORKERS"
  bc_rc=$?
  set -e
  if [[ $bc_rc -ne 0 && ! ( $bc_rc -eq 1 && "$BC_GATE" == "warn" ) ]]; then
    echo "BC stopped the pilot (exit $bc_rc). Read $OUT/bc/bc.json." >&2
    exit "$bc_rc"
  fi
  INIT=(--bc-init "$OUT/bc/bc.pt")
fi

bash "$VER/run.sh" --full --rounds 4000 ${INIT[@]+"${INIT[@]}"} --out "$OUT/train"
