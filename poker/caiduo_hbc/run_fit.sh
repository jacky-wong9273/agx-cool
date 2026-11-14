#!/bin/bash
# Fetch the sealed 54 files, hash them, then run one hierarchical BC fit.
# Does not post a tip, does not edit poker/runscript.js, and does not
# checkout train/tank-v10.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

VENV="${VENV:-$HOME/venv/caiduo-hbc}"
# shellcheck disable=SC1091
source "$VENV/bin/activate"

export CAIDUO_DATA="${CAIDUO_DATA:-$HOME/caiduo-hbc/data}"
export CAIDUO_RUN="${CAIDUO_RUN:-$HOME/caiduo-hbc/runs/first-fit}"

python -m poker.caiduo_hbc fetch --data-dir "$CAIDUO_DATA"
python -m poker.caiduo_hbc g0 --data-dir "$CAIDUO_DATA"
python -m poker.caiduo_hbc fit --data-dir "$CAIDUO_DATA" --run-dir "$CAIDUO_RUN"
