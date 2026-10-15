#!/usr/bin/env bash
# Jacky's one command for tank v8. The full run is:
#   bash tank/v8/run.sh --full
# --full trains exactly 1000 rounds x 1200 ticks at hidden 256, on CUDA when
# present and on CPU otherwise. There is no early stop. Without --full a
# CPU-only torch runs the 2-round x 100-tick smoke.
# Every 5 rounds a held league (3 greedy partitions + 3 scripted v5/v6
# tables) runs; checkpoints/best is saved when its tie-shared mean place
# improves and checkpoints/last is refreshed. The export loads
# checkpoints/best and must pass the JS parity gate.
# Reward: dense + taken-out + tie-shared place, plus -0.5 per idle 50-tick
# window and -0.25 per star a rival picks up (--reward locked is PR #39).
# Weights start Gaussian: He-normal trunk, N(0, 0.01^2) policy and value heads,
# zero biases.
# Adam peaks at 3e-4 (5-round warmup), cosines to 3e-5 on round 1000.
# Entropy 0.01 -> 0.001. Critic targets are return/50, 2 PPO minibatches,
# KL stop 0.02. Every 20 rounds a sample goes to exports/samples/. The
# console is appended to exports/logs/train_YYYYMMDD_HHMMSSZ.txt (UTC).
# See docs/tank/v8/TRAINING.md.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
export PYTHONUNBUFFERED=1
python3 -m pip install -r tank/v8/requirements.txt
exec python3 -m tank.v8.train "$@"
