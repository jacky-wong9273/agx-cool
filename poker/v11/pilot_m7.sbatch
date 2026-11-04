#!/bin/bash
# poker-v11 M7 PPO batch pilot (A0/A1/A2). NOT a tip.
# Jacky site format: partition batch + conda base.
# Slurm opens #SBATCH --output in the submit directory, before this script's cd.
# Submit from the tree:
#   cd ~/poker/poker/v11 && mkdir -p runs/slurm && sbatch pilot_m7.sbatch
#
# Tell the system the resources you need.
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL
#SBATCH --job-name=poker-v11-pilot
#SBATCH --array=0-2
#SBATCH --output=runs/slurm/%x-%A_%a.out
#SBATCH --error=runs/slurm/%x-%A_%a.err

set -euo pipefail

# If you use Anaconda, initialize it
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base

# Your tree: ~/poker/poker/v11
cd "$HOME/poker/poker/v11"
mkdir -p runs/slurm
pip install -r requirements.txt

ARM="${SLURM_ARRAY_TASK_ID:-0}"
case "$ARM" in
  0) ARM_ARGS="--tables 8 --accum 4 --adv-norm batch" ;;
  1) ARM_ARGS="--tables 8 --accum 4 --adv-norm running --adv-beta 0.99" ;;
  2) ARM_ARGS="--tables 128 --accum 16 --adv-norm batch" ;;
  3) ARM_ARGS="--tables 8 --accum 4 --adv-norm batch --init-from v10mix" ;;
  *) echo "unknown pilot arm $ARM (0-3)" >&2; exit 2 ;;
esac

HANDS="${HANDS:-2000000}"
OUT="${OUT:-runs/pilot_m7_A${ARM}}"
PANEL_EVERY="${PANEL_EVERY:-250000}"
CKPT_EVERY="${CKPT_EVERY:-5000}"
# RESUME=1 continues this pilot OUT at the same HANDS only.
# Do not point a 20M train at this OUT (Amendment B7).
RESUME="${RESUME:-0}"
CPUS="${SLURM_CPUS_PER_TASK:-4}"
PANEL_WORKERS="${PANEL_WORKERS:-$(( CPUS > 1 ? CPUS - 1 : 1 ))}"

export OMP_NUM_THREADS="${OMP_NUM_THREADS:-1}"
export MKL_NUM_THREADS="${MKL_NUM_THREADS:-1}"
export PYTHONUNBUFFERED=1

echo "======== VERSION poker-v11 ========"
echo "pilot arm A${ARM}: ${ARM_ARGS}"
echo "hands=${HANDS} out=${OUT} host=$(hostname) date=$(date -Is)"
nvidia-smi -L || true

python - <<'PY'
import sys, torch
print("python", sys.version.split()[0])
print("torch", torch.__version__, "cuda", torch.cuda.is_available())
if not torch.cuda.is_available():
    raise SystemExit("CUDA is not available on this node")
print("gpu", torch.cuda.get_device_name(0))
PY

if [[ ! -f frozen/v10_live_net3_h505000.pt ]]; then
  echo "frozen/v10_live_net3_h505000.pt (MAIN v10) is missing" >&2
  exit 1
fi

mkdir -p "$(dirname "$OUT")"
args=(
  --hands "$HANDS"
  --seats 6
  --device cuda
  --panel-every "$PANEL_EVERY"
  --panel-workers "$PANEL_WORKERS"
  --ckpt-every "$CKPT_EVERY"
  --out "$OUT"
  --seed 20261018
  --panel-seed 91110001
  --confirm-seed 91119001
  $ARM_ARGS
)
if [[ "$RESUME" == "1" ]]; then
  args+=(--resume)
fi
python -u train.py "${args[@]}"
