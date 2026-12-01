#!/usr/bin/env bash
# The 24-hour job. On the 4080 node, submit poker/train/train_24h_4080.sbatch
# instead of running this by hand. This script is what that sbatch calls.
# Usage: bash poker/train/run_24h_4080.sh [run-dir]   (default runs/cash24)
# Re-running after an interruption resumes from <run-dir>/latest.pt.
# Actor count follows SLURM_CPUS_PER_TASK when Slurm set it.
set -euo pipefail

cd "$(dirname "$0")/../.."
RUN_DIR="${1:-runs/cash24}"

if [ -f "$RUN_DIR/final_report.json" ]; then
  echo "$RUN_DIR already finished; see $RUN_DIR/final_report.json" >&2
  exit 0
fi

python3 - <<'EOF'
import torch
if not torch.cuda.is_available():
    raise SystemExit("CUDA is not available; the full24h preset expects the RTX 4080")
props = torch.cuda.get_device_properties(0)
print(f"GPU: {props.name}, {props.total_memory / 2**30:.1f} GiB")
EOF

if [ -f "$RUN_DIR/latest.pt" ]; then
  exec python3 -m poker.train.train --run-dir "$RUN_DIR" --resume --device cuda
fi
exec python3 -m poker.train.train --preset full24h --run-dir "$RUN_DIR" --device cuda
