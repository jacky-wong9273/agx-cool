#!/bin/bash
# Training dependencies for the active conda env (base).
# Sourced by poker/caiduo_hbc/train.sbatch after conda activate base.
# python3 -m poker.caiduo_hbc.deps installs numpy and the cu124 torch wheel
# only when the active interpreter is missing them or has a non-CUDA / too-old
# torch, then re-checks import torch and torch.cuda.is_available().
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
export PYTHONPATH="$ROOT${PYTHONPATH:+:$PYTHONPATH}"
python3 -m poker.caiduo_hbc.deps
