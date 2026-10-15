#!/usr/bin/env bash
# Jacky's one command for tank v8.
# CPU, no flags: smoke (2 rounds x 100 ticks).
# CUDA, or --full: up to 1000 rounds x 1200 ticks. Every 10 rounds a held
# league keeps the best checkpoint. Stop after 50 rounds with no better
# mean place. The export loads that checkpoint.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
export PYTHONUNBUFFERED=1
python3 -m pip install -r tank/v8/requirements.txt
exec python3 -m tank.v8.train "$@"
