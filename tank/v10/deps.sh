#!/bin/bash
# Training dependencies for the active conda env (base).
# Sourced by the v10 sbatch jobs from the agx-cool repository root (after optional Conda activation and cd "$REPO_ROOT").
# python3 -m tank.v10.deps runs pip install for numpy, quickjs==1.19.4 and the
# cu124 torch wheel only when the active interpreter is missing them or has the
# wrong build, and installs Node 20.20.2 when node is missing or older than 20.
# It then re-checks torch, CUDA, numpy, quickjs and node. The path file, when
# written, is how that Node install reaches later commands in this shell.
python3 -m tank.v10.deps --path-file runs/deps.path
if [[ -s runs/deps.path ]]; then
  . runs/deps.path
fi
node --version
