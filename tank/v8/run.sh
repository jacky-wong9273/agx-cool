#!/usr/bin/env bash
# Jacky's one command for tank v8.
# CPU, no flags: smoke (2 rounds x 100 ticks).
# CUDA, or --full: up to 1000 rounds x 1200 ticks, hidden 256.
# Every 5 rounds a held league (3 greedy partitions + 3 scripted v5/v6
# tables) keeps the best checkpoint. Adam peaks at 3e-4 (5-round linear
# warmup when the cap is longer), then cosines to 3e-5. Entropy anneals
# from 0.01 to 0.001. Every 20 rounds, write a readable sample under
# exports/samples/. The console is also appended to
# exports/logs/train_YYYYMMDD_HHMMSSZ.txt (UTC). Stop after 50 rounds
# with no better mean place, never before round 200 (--min-rounds).
# Critic targets are return/50, 2 PPO minibatches, KL stop 0.02.
# The export loads that checkpoint.
# Full run: bash tank/v8/run.sh --full   (see docs/tank/v8/REVIEW_OPUS.md)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
export PYTHONUNBUFFERED=1
python3 -m pip install -r tank/v8/requirements.txt
exec python3 -m tank.v8.train "$@"
