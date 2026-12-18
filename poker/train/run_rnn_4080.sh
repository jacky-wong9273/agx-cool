#!/usr/bin/env bash
# The 24-hour cash-rnn job. On the 4080 node, submit poker/train/train_rnn_4080.sbatch
# instead of running this by hand. This script is what that sbatch calls.
# Usage: bash poker/train/run_rnn_4080.sh [run-dir] [teacher] [extra train.py args...]
#        (defaults runs/cashrnn and runs/cash24/best.pt)
# By default PRESETS["rnn-distill"] enforces the original Stage 1 teacher weights
# sha256 pin (729309bd..., job 146369). For from-scratch reproduction with newly
# trained Stage 1 weights, set TEACHER_SHA256=<new_weights_sha256> or
# TEACHER_SHA256=any (or TEACHER_SHA256=""), which forwards --teacher-sha256.
# Re-running after an interruption resumes from <run-dir>/latest.pt.
# Actor count follows SLURM_CPUS_PER_TASK when Slurm set it.
set -euo pipefail

cd "$(dirname "$0")/../.."
RUN_DIR="${1:-runs/cashrnn}"
TEACHER="${2:-runs/cash24/best.pt}"

if [ -f "$RUN_DIR/final_report.json" ]; then
  echo "$RUN_DIR already finished; see $RUN_DIR/final_report.json" >&2
  exit 0
fi

python3 - <<'EOF'
import torch
if not torch.cuda.is_available():
    raise SystemExit("CUDA is not available; the rnn-distill preset expects the RTX 4080")
props = torch.cuda.get_device_properties(0)
print(f"GPU: {props.name}, {props.total_memory / 2**30:.1f} GiB")
EOF

if [ -f "$RUN_DIR/latest.pt" ]; then
  exec python3 -m poker.train.train --run-dir "$RUN_DIR" --resume --device cuda
fi
if [ ! -f "$TEACHER" ]; then
  echo "teacher checkpoint $TEACHER not found (the full24h best.pt, s011 of job 146369)" >&2
  exit 1
fi
EXTRA_ARGS=()
if [[ -n "${TEACHER_SHA256+x}" ]]; then
  if [[ "$TEACHER_SHA256" == "any" ]]; then
    EXTRA_ARGS+=(--teacher-sha256 "")
  else
    EXTRA_ARGS+=(--teacher-sha256 "$TEACHER_SHA256")
  fi
fi
if (( $# > 2 )); then
  EXTRA_ARGS+=("${@:3}")
fi

exec python3 -m poker.train.train --preset rnn-distill --device cuda --seats 6 --teacher "$TEACHER" --run-dir "$RUN_DIR" ${EXTRA_ARGS[@]+"${EXTRA_ARGS[@]}"}
