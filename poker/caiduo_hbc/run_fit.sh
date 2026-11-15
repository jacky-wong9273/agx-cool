#!/bin/bash
# Same steps as train.sbatch, for a shell that is already conda base.
# It checks the account key, sources deps.sh, then fetches, runs G0, and fits.
# The GPU-node submit is train.sbatch. This file does not activate an
# environment and it does not post a tip.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
export PYTHONPATH="$ROOT${PYTHONPATH:+:$PYTHONPATH}"

if [[ -z "${agx_cool_api_key:-}" ]]; then
  echo "agx_cool_api_key is not set in the job environment" >&2
  exit 1
fi

. "$ROOT/poker/caiduo_hbc/deps.sh"

DATA="${CAIDUO_DATA:-$HOME/caiduo-hbc/data}"
RUN="${CAIDUO_RUN:-$HOME/caiduo-hbc/runs/first-fit}"
mkdir -p "$DATA" "$RUN"

python -m poker.caiduo_hbc fetch --data-dir "$DATA"
python -m poker.caiduo_hbc g0 --data-dir "$DATA"
python -m poker.caiduo_hbc fit --data-dir "$DATA" --run-dir "$RUN"
