#!/bin/bash
# Shared body for train.sbatch and pilot_m7.sbatch. Sourced, not submitted on its own.
# poker-v11. Not the tip. Stacks reset to 100bb inside the engine.
# --hands is table-hands. 20000000 table-hands = 10000000 seat-hands per learnable bot.

echo "======== VERSION poker-v11 ========"
set -euo pipefail

if [[ -n "${SLURM_SUBMIT_DIR:-}" ]]; then
  cd "${SLURM_SUBMIT_DIR}"
fi
if [[ -f train.py ]]; then
  :
elif [[ -f v11/train.py ]]; then
  cd v11
elif [[ -f poker/v11/train.py ]]; then
  cd poker/v11
fi
if [[ ! -f train.py ]]; then
  echo "Cannot find train.py. Submit from poker/v11 (or the repo root)." >&2
  exit 1
fi
if [[ ! -f frozen/v10_live_net3_h505000.pt ]]; then
  echo "frozen/v10_live_net3_h505000.pt (MAIN v10) is missing; v11 pins it and scores every panel against it." >&2
  exit 1
fi

# Site modules: uncomment and edit on the 4080 box. Do not point these at a desktop login node.
# module purge
# module load cuda/12.4
# module load python/3.11

if [[ -n "${VENV:-}" ]]; then
  # shellcheck disable=SC1090
  source "${VENV}/bin/activate"
elif [[ -f .venv/bin/activate ]]; then
  # shellcheck disable=SC1091
  source .venv/bin/activate
elif [[ -f venv/bin/activate ]]; then
  # shellcheck disable=SC1091
  source venv/bin/activate
else
  echo "No VENV, .venv, or venv. Using python on PATH. Set VENV=... before sbatch if needed." >&2
fi

export OMP_NUM_THREADS="${OMP_NUM_THREADS:-1}"
export MKL_NUM_THREADS="${MKL_NUM_THREADS:-1}"
export PYTHONUNBUFFERED=1

HANDS="${HANDS:-20000000}"
OUT="${OUT:-runs/full_4080_v11}"
PANEL_EVERY="${PANEL_EVERY:-250000}"
CKPT_EVERY="${CKPT_EVERY:-5000}"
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
    sys.exit("CUDA is not available. Submit this on the RTX 4080 node after editing --partition.")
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
