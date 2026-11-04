#!/bin/bash
# Shared body for train.sbatch. Sourced, not submitted on its own.
# poker-v11. Not the tip. Stacks reset to 100bb inside the engine.
# --hands is table-hands. 20000000 table-hands = 10000000 seat-hands per learnable bot.
#
# Sourced by train.sbatch. No partition line here. Always anaconda3 + conda
# base, then the GPU-node tree ~/poker/poker/v11. No module, no venv.
# Slurm opens the caller's #SBATCH --output before this file runs. Submit from
# the tree: cd ~/poker/poker/v11 && mkdir -p runs/slurm && sbatch train.sbatch
# Site format: docs/TRAINING_SBATCH.md.

echo "======== VERSION poker-v11 ========"
set -euo pipefail

. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base
cd "$HOME/poker/poker/v11"
if [[ ! -f train.py ]]; then
  echo "Cannot find train.py under ~/poker/poker/v11." >&2
  exit 1
fi
if [[ ! -f frozen/v10_live_net3_h505000.pt ]]; then
  echo "frozen/v10_live_net3_h505000.pt (MAIN v10) is missing; v11 pins it and scores every panel against it." >&2
  exit 1
fi

export OMP_NUM_THREADS="${OMP_NUM_THREADS:-1}"
export MKL_NUM_THREADS="${MKL_NUM_THREADS:-1}"
export PYTHONUNBUFFERED=1

HANDS="${HANDS:-20000000}"
OUT="${OUT:-runs/full_4080_v11}"
PANEL_EVERY="${PANEL_EVERY:-250000}"
CKPT_EVERY="${CKPT_EVERY:-5000}"
# Same OUT and same HANDS only. train.py refuses a pilot 2M checkpoint into 20M.
RESUME="${RESUME:-0}"
ARM_ARGS="${ARM_ARGS:-}"
CPUS="${SLURM_CPUS_PER_TASK:-1}"
PANEL_WORKERS="${PANEL_WORKERS:-$(( CPUS > 1 ? CPUS - 1 : 1 ))}"

echo "poker-v11 host=$(hostname) date=$(date -Is)"
echo "hands=${HANDS} (table-hands; seat-hands/bot=hands/2) out=${OUT} seats=6 device=cuda"
echo "panel_every=${PANEL_EVERY} panel_workers=${PANEL_WORKERS} ckpt_every=${CKPT_EVERY} resume=${RESUME} arm_args=[${ARM_ARGS}]"
echo "stack reset=10000 (100bb) reward=chip delta arch=poker-v11"
git rev-parse --short HEAD 2>/dev/null || true
nvidia-smi -L || true

python - <<'PY'
import sys, torch
print("python", sys.version.split()[0])
print("torch", torch.__version__, "cuda", torch.cuda.is_available())
if not torch.cuda.is_available():
    sys.exit("CUDA is not available. Submit on the GPU node, partition batch.")
print("gpu", torch.cuda.get_device_name(0))
PY

mkdir -p runs/slurm "$(dirname "$OUT")"
args=(
  --hands "$HANDS"
  --seats 6
  --device cuda
  --panel-every "$PANEL_EVERY"
  --panel-workers "$PANEL_WORKERS"
  --ckpt-every "$CKPT_EVERY"
  --out "$OUT"
)
if [[ -n "$ARM_ARGS" ]]; then
  # shellcheck disable=SC2206
  args+=($ARM_ARGS)
fi
if [[ "$RESUME" == "1" ]]; then
  args+=(--resume)
fi
python -u train.py "${args[@]}"
