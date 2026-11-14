#!/bin/bash
# Same three steps as train.sbatch, for a shell that is already conda base.
# The GPU-node submit is train.sbatch. This file does not activate an
# environment and it does not post a tip.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
export PYTHONPATH="$ROOT${PYTHONPATH:+:$PYTHONPATH}"

DATA="${CAIDUO_DATA:-$HOME/caiduo-hbc/data}"
RUN="${CAIDUO_RUN:-$HOME/caiduo-hbc/runs/first-fit}"
mkdir -p "$DATA" "$RUN"

python -m poker.caiduo_hbc fetch --data-dir "$DATA"
python -m poker.caiduo_hbc g0 --data-dir "$DATA"
python -m poker.caiduo_hbc fit --data-dir "$DATA" --run-dir "$RUN"
