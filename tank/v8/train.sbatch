#!/bin/bash
# tank v8.12a clone-then-RL. NOT a tip. Does not post and does not edit tank/runscript.js.
#
# Copying the tank/ folder is enough. Submit from this version folder:
#   mkdir -p runs/slurm
#   sbatch train.sbatch
#
# Standing rule (Jacky 2026-10-21): ship this file with tank/v8 on train
# branches. It is a real file in this folder, not a symlink.
#
# REQUIRED before the first submit:
#   Replace EDIT_PARTITION with the GPU partition. Not a login node.
#
# Steps, all through run.sh:
#   1. TK-R1  run.sh bc     -> $OUT/bc/bc.pt, bc.json. Stops the job when a
#             BC gate fails (parity >= 95%, >= 3 stars/match vs v7/v5/v6),
#             unless BC_GATE=warn (Jacky's call; the plan's gate is strict).
#   2. RL     run.sh --full --bc-init $OUT/bc/bc.pt -> $OUT/train (40000
#             rounds, v8.12a sheet, KL to the clone annealed to 0 by 8000).
#   3. TK-M6  run.sh gate on the checkpoints/tip.json weights ->
#             $OUT/gate_tip.json. A failed gate does not fail the job; it
#             blocks a TEST tip.
# Overrides: OUT, BC_MATCHES (1000), BC_GATE (strict|warn), SKIP_BC=1
# (plain v8.12a RL, no clone), WORKERS (cpus-per-task).
#
#SBATCH --job-name=tank-v8.12a
#SBATCH --partition=EDIT_PARTITION
##SBATCH --account=EDIT_ACCOUNT
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=24G
#SBATCH --time=96:00:00
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

echo "======== VERSION tank-v8.12a ========"
set -euo pipefail
if [[ -n "${SLURM_SUBMIT_DIR:-}" ]]; then
  cd "${SLURM_SUBMIT_DIR}"
fi
if [[ -f run.sh ]]; then
  VER="$(pwd)"
elif [[ -f v8/run.sh ]]; then
  VER="$(pwd)/v8"
elif [[ -f tank/v8/run.sh ]]; then
  VER="$(pwd)/tank/v8"
else
  echo "Cannot find tank/v8/run.sh. Submit from the version folder." >&2
  exit 1
fi
OUT="${OUT:-$VER/runs/v812a-${SLURM_JOB_ID:-local}}"
WORKERS="${WORKERS:-${SLURM_CPUS_PER_TASK:-4}}"
mkdir -p "$OUT"
echo "out=$OUT workers=$WORKERS bc_matches=${BC_MATCHES:-1000} bc_gate=${BC_GATE:-strict} skip_bc=${SKIP_BC:-0}"

INIT=()
if [[ "${SKIP_BC:-0}" != "1" ]]; then
  set +e
  bash "$VER/run.sh" bc --out "$OUT/bc" --matches "${BC_MATCHES:-1000}" --workers "$WORKERS"
  bc_rc=$?
  set -e
  if [[ $bc_rc -ne 0 ]]; then
    if [[ $bc_rc -eq 1 && "${BC_GATE:-strict}" == "warn" ]]; then
      echo "BC gate failed (see $OUT/bc/bc.json); BC_GATE=warn, RL starts from the clone anyway"
    else
      echo "BC stopped the job (exit $bc_rc). Read $OUT/bc/bc.json. BC_GATE=warn or SKIP_BC=1 to go on." >&2
      exit "$bc_rc"
    fi
  fi
  INIT=(--bc-init "$OUT/bc/bc.pt")
fi

bash "$VER/run.sh" --full ${INIT[@]+"${INIT[@]}"} --out "$OUT/train"

TIP="$OUT/train/checkpoints/tip.json"
if [[ -f "$TIP" ]]; then
  WEIGHTS="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["weights"])' "$TIP")"
  bash "$VER/run.sh" gate --cand "$OUT/train/checkpoints/$WEIGHTS" --workers "$WORKERS" --out "$OUT/gate_tip.json" \
    || echo "TK-M6 gate did not pass on $WEIGHTS: no TEST tip from this run (see $OUT/gate_tip.json)"
else
  echo "no tip.json: no held reading in the late block, nothing to gate"
fi
