#!/bin/bash
# tank v8.12a TK-O2 pilot: the clone, then rounds 1-4000 (the path-warm
# block) of the v8.12a run. Read the v812a-counters lines before --full.
# NOT a tip. Does not post and does not edit tank/runscript.js.
#
#   mkdir -p runs/slurm
#   sbatch pilot.sbatch                 # from the version folder
#
# Expect (INTENT_v8_12 Amendment A): net stars/match above v8.11 warm's
# 0.037, teacher rounds above nets-only rounds by > 2 SE (TK-R2 falsifier),
# no ev < -1 rows, dither_d<=11 counts low. Overrides: OUT, BC_MATCHES
# (400 here), BC_GATE (warn here, so the pilot always reaches RL), SKIP_BC.
#
#SBATCH --job-name=tank-v8.12a-pilot
#SBATCH --partition=EDIT_PARTITION
##SBATCH --account=EDIT_ACCOUNT
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=4
#SBATCH --mem=16G
#SBATCH --time=12:00:00
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

echo "======== VERSION tank-v8.12a pilot ========"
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
OUT="${OUT:-$VER/runs/v812a-pilot-${SLURM_JOB_ID:-local}}"
WORKERS="${WORKERS:-${SLURM_CPUS_PER_TASK:-4}}"
mkdir -p "$OUT"
INIT=()
if [[ "${SKIP_BC:-0}" != "1" ]]; then
  set +e
  bash "$VER/run.sh" bc --out "$OUT/bc" --matches "${BC_MATCHES:-400}" --workers "$WORKERS"
  bc_rc=$?
  set -e
  if [[ $bc_rc -ne 0 && ! ( $bc_rc -eq 1 && "${BC_GATE:-warn}" == "warn" ) ]]; then
    echo "BC stopped the pilot (exit $bc_rc). Read $OUT/bc/bc.json." >&2
    exit "$bc_rc"
  fi
  INIT=(--bc-init "$OUT/bc/bc.pt")
fi
bash "$VER/run.sh" --full --rounds 4000 ${INIT[@]+"${INIT[@]}"} --out "$OUT/train"
