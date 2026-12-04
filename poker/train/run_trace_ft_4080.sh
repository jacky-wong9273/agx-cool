#!/usr/bin/env bash
# The cash-rnn trace fine-tune. On the 4080 node, submit poker/train/train_trace_ft_4080.sbatch
# instead of running this by hand. This script is what that sbatch calls.
# Usage: bash poker/train/run_trace_ft_4080.sh [traces] [init] [out]
#        (defaults $HOME/poker-official-traces, runs/cashrnn/best.pt, runs/trace_ft)
# [traces] is one or more official corpus folders (manifest.json, jobs/, training/,
# replay/), or a folder holding them; excluded/ subtrees are skipped. Extra
# behavior checkpoints that may have played some of those matches go in
# TRACE_FT_BEHAVIORS (space-separated paths).
# The dataset is built once into <out>/data; the fine-tune writes <out>/run and
# exits 0 if <out>/run/final_report.json is already there.
set -euo pipefail

cd "$(dirname "$0")/../.."
TRACES="${1:-$HOME/poker-official-traces}"
INIT="${2:-runs/cashrnn/best.pt}"
OUT="${3:-runs/trace_ft}"

if [ -f "$OUT/run/final_report.json" ]; then
  echo "$OUT/run already finished; see $OUT/run/final_report.json" >&2
  exit 0
fi
if [ ! -f "$INIT" ]; then
  echo "init checkpoint $INIT not found (runs/cashrnn/best.pt: s021 of job 146966, the live v12 weights)" >&2
  exit 1
fi
if [ ! -e "$TRACES" ]; then
  echo "trace folder $TRACES not found (official corpora with manifest.json, jobs/, training/, replay/)" >&2
  exit 1
fi

python3 - <<'EOF'
import torch
if not torch.cuda.is_available():
    raise SystemExit("CUDA is not available; the rnn-trace-ft run expects the RTX 4080")
props = torch.cuda.get_device_properties(0)
print(f"GPU: {props.name}, {props.total_memory / 2**30:.1f} GiB")
EOF

BEHAVIOR_ARGS=()
for behavior in ${TRACE_FT_BEHAVIORS:-}; do
  BEHAVIOR_ARGS+=(--behavior "$behavior")
done

if [ ! -f "$OUT/data/dataset.json" ]; then
  python3 -m poker.train.trace_ft build --traces "$TRACES" --init "$INIT" --out "$OUT/data" \
    --require-manifest --workers "${SLURM_CPUS_PER_TASK:-4}" ${BEHAVIOR_ARGS[@]+"${BEHAVIOR_ARGS[@]}"}
fi
exec python3 -m poker.train.trace_ft train --data "$OUT/data" --init "$INIT" --out "$OUT/run" --device cuda
