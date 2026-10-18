#!/bin/bash
# Shared body for train.sbatch / train_50k.sbatch / train_1m.sbatch.
# Sourced from the sbatch script. Not submitted on its own.
# Continuous-size poker-v8. Not the tip. Stacks reset to 100bb inside the engine.
# Reward is chip delta (delta/1000 in the update, mbb/hand = delta/100*1000 in the log).

echo "======== VERSION poker-v8 ========"
set -euo pipefail

if [[ -n "${SLURM_SUBMIT_DIR:-}" ]]; then
  cd "${SLURM_SUBMIT_DIR}"
fi
if [[ -f poker/v8/train.py ]]; then
  cd poker/v8
fi
if [[ ! -f train.py ]]; then
  echo "Cannot find train.py. Submit from poker/v8 (or the repo root)." >&2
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

HANDS="${HANDS:-50000}"
OUT="${OUT:-runs/full_4080_v8}"
GREEDY_EVERY="${GREEDY_EVERY:-500}"
CKPT_EVERY="${CKPT_EVERY:-5000}"

echo "poker-v8 continuous-v1 host=$(hostname) date=$(date -Is)"
echo "hands=${HANDS} out=${OUT} seats=6 device=cuda greedy_every=${GREEDY_EVERY} ckpt_every=${CKPT_EVERY}"
echo "stack reset=10000 (100bb, engine default) reward=chip delta"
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
python -u train.py \
  --hands "$HANDS" \
  --seats 6 \
  --device cuda \
  --greedy-every "$GREEDY_EVERY" \
  --ckpt-every "$CKPT_EVERY" \
  --out "$OUT"
