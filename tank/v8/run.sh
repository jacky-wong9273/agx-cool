#!/usr/bin/env bash
# Jacky's one command for tank v8.
# CPU, no flags: smoke (2 rounds x 100 ticks).
# CUDA, or --full: 8 rounds x 1200 ticks, league eval, v5/v6 tables, JS export.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
export PYTHONUNBUFFERED=1
python3 -m pip install -r tank/v8/requirements.txt
exec python3 -m tank.v8.train "$@"
