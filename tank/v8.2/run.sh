#!/usr/bin/env bash
# Jacky's one command for tank v8.2. The full run is:
#   bash tank/v8/run.sh --full
# --full plays 50 star-curriculum rounds, then exactly 10000 rounds x 1200
# ticks at hidden 256, on CUDA when present and on CPU otherwise. There is
# no early stop. Without --full a CPU-only torch runs the 2-round x 100-tick
# smoke and skips the curriculum.
# The curriculum spawns all 5 star sites and pays +8 per star so the nets
# can learn the star signal the PR #40 farmers were vacuuming. Farmers are
# not benched. Warm rounds put edge, hunter, v5, and v6 on one table and
# the eight nets on the other two, and those nets cannot place a bomb.
# Full rounds shuffle all 12 seats so the teachers sit with the nets.
# It also pays +0.5 per Manhattan cell closed toward (10, 10). That is the
# v8.1 lesson: a corner 5x5 view does not show the center, so the star term
# never fires until the walk inward is paid. The term is signed (a trip back
# cancels it) and it is off for the 10000. Then the mixed league, bombs, and
# the +2 star term return.
# Every 20 full rounds a held league runs. Each net keeps its own best 3
# files at checkpoints/net_XX/top{1,2,3}.pt (that net only, not a shared pack).
# best.js loads the single top1 named by checkpoints/tip.json.
# Score: mean_place - 0.05*mean_score - 0.15*mean_kills.
# Reward after the curriculum: dense + taken-out + tie-shared place, plus
# -0.5 per idle window and -0.25 per star a rival picks up.
# Weights start Gaussian: He-normal trunk, N(0, 0.01^2) heads, zero biases.
# Adam peaks at 1e-3 (the 50 curriculum rounds are the warmup) and cosines
# to 1e-4 across the 10000. Entropy stays 0.01 through the curriculum, then
# 0.01 -> 0.001 across the 10000. See docs/tank/v8/TRAINING.md.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
export PYTHONUNBUFFERED=1
python3 -m pip install -r tank/v8/requirements.txt
exec python3 -m tank.v8.train "$@"
