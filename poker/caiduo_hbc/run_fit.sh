#!/bin/bash
# Same steps as train.sbatch, for a shell that is already conda base.
# The 54 sealed files are in poker/caiduo_hbc/data. fetch copies the ones
# whose sha256 matches into $DATA. A missing file or a bad hash exits.
# A missing account key is not an error. Do not print agx_cool_api_key.
# This script does not pass fetch --refresh. It sources deps.sh, then
# fetches, runs G0, and fits. The GPU-node submit is train.sbatch. This
# file does not activate an environment and it does not post a tip.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
export PYTHONPATH="$ROOT${PYTHONPATH:+:$PYTHONPATH}"

. "$ROOT/poker/caiduo_hbc/deps.sh"

DATA="${CAIDUO_DATA:-$HOME/caiduo-hbc/data}"
RUN="${CAIDUO_RUN:-$HOME/caiduo-hbc/runs/size-bb-offset-stopgrad}"
mkdir -p "$DATA" "$RUN"

python -m poker.caiduo_hbc fetch --data-dir "$DATA"
python -m poker.caiduo_hbc g0 --data-dir "$DATA"
python -m poker.caiduo_hbc fit --data-dir "$DATA" --run-dir "$RUN"
