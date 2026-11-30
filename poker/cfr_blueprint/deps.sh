#!/bin/bash
# Training dependencies for the active conda env (base).
# Sourced by poker/cfr_blueprint/train.sbatch after conda activate base.
# Installs numpy and a cu124 torch when they are missing or torch is not a
# CUDA build, then re-checks import torch and torch.cuda.is_available().
# BASH_SOURCE, not $0: this file is sourced by train.sbatch, and Slurm's $0
# is the spool copy of the sbatch script rather than this file.
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
export PYTHONPATH="$ROOT${PYTHONPATH:+:$PYTHONPATH}"
python3 -m poker.cfr_blueprint.deps
