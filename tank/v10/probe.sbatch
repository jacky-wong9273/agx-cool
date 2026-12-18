#!/bin/bash
# tank v10 Stage 0 through the Stage 1 learning gate.
# NOT a tip. Does not post. Does not edit tank/runscript.js or poker/runscript.js.
# Does not start Stage 2. Stage 2 is tank/v10/train.sbatch, a separate submit,
# and only after this job's learning gate has passed.
#
# Standing rule: this is a real file in tank/v10.
#
# Partition batch follows the site header (docs/TRAINING_SBATCH.md); Conda
# initialization (CONDA_SH / CONDA_ENV, default base) and REPO_ROOT are parameterized.
#
# Submit from the repository root so Slurm can open the log path before this script cds:
#   mkdir -p runs/slurm && sbatch tank/v10/probe.sbatch
#
# Steps, in order. set -e stops on a failed command. A missed gate exits 1
# after its file has been written:
#   0. deps.sh: numpy, quickjs==1.19.4, a cu124 CUDA torch, and Node 20+ in
#      conda base. Each is installed only when it is missing or wrong, then
#      torch, CUDA, numpy, quickjs and node are re-checked.
#   1. bench to runs/bench.json (about 10 minutes, no training)
#   2. rollout.workers from that bench's best rate, written to a run-local
#      copy of config.probe.json. The shipped config is not edited.
#      A checkpoint already in the probe run keeps the config it started with.
#   3. capacity probe on this host (python3 -m tank.v10.probe)
#   4. preflight of the run-local config with this bench and this probe.json
#   5. Stage 1b train. The config caps it at 5e7 decisions and 6 hours of this
#      train process. seconds in ckpt.pt stay the total trained time.
#   6. learning evaluate. The gate file is written. A miss stops the job.
#
# Tell the system the resources you need. 10 hours covers the 6 hour train
# cap plus bench, the capacity probe, preflight and the learning evaluation.
# This farm accepts --cpus-per-task=4. rollout.workers stays within
# SLURM_CPUS_PER_TASK.
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=10:00:00 --mail-type=ALL
#SBATCH --job-name=tank-v10-probe
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

set -euo pipefail

# Optional Conda initialization (set CONDA_SH=/path/to/conda.sh if conda is not on PATH).
if [[ -n "${CONDA_SH:-}" ]]; then
  # shellcheck disable=SC1090
  . "$CONDA_SH"
elif command -v conda >/dev/null 2>&1; then
  eval "$(conda shell.bash hook)"
fi
if command -v conda >/dev/null 2>&1; then
  conda activate "${CONDA_ENV:-base}"
fi

# Run from the repository root (SLURM_SUBMIT_DIR under sbatch, or script-relative fallback).
REPO_ROOT="${REPO_ROOT:-${SLURM_SUBMIT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)}}"
cd "$REPO_ROOT"
mkdir -p runs/slurm

export PYTHONUNBUFFERED=1

BENCH="${BENCH:-runs/bench.json}"
CAPACITY="${CAPACITY:-runs/capacity}"
PROBE="${PROBE:-runs/probe1}"
CPUS="${SLURM_CPUS_PER_TASK:-4}"

python3 -c 'from tank.v10 import VERSION; print("======== VERSION %s probe ========" % VERSION)'
echo "bench=$BENCH capacity=$CAPACITY probe=$PROBE cpus=$CPUS host=$(hostname) date=$(date -Is) job=${SLURM_JOB_ID:-local}"
nvidia-smi -L || true
# Install into this conda base only what is missing or wrong, then re-check.
. tank/v10/deps.sh

python3 -m tank.v10.bench --out "$BENCH"

if [[ -f "$PROBE/ckpt.pt" && -f "$PROBE/config.json" ]]; then
  echo "checkpoint in $PROBE: keeping its run-local config and workers"
else
  python3 -m tank.v10.job apply-workers --bench "$BENCH" --config tank/v10/config.probe.json --out "$PROBE/config.json" --cpus "$CPUS"
fi
WORKERS="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["rollout"]["workers"])' "$PROBE/config.json")"
echo "rollout.workers=$WORKERS"

python3 -m tank.v10.probe --run "$CAPACITY" --workers "$WORKERS"
python3 -m tank.v10.job require-gate --file "$CAPACITY/probe.json" --name stage1_capacity

python3 -m tank.v10.preflight --config "$PROBE/config.json" --run "$PROBE" \
  --bench "$BENCH" --gate "$CAPACITY/probe.json"

if [[ -f "$PROBE/ckpt.pt" ]]; then
  echo "resuming Stage 1b in $PROBE"
  python3 -m tank.v10.train --config "$PROBE/config.json" --run "$PROBE" --resume
else
  python3 -m tank.v10.train --config "$PROBE/config.json" --run "$PROBE"
fi

python3 -m tank.v10.evaluate \
  --candidate "v10:$PROBE/weights/latest.bin:shield" \
  --reference js:tank/baselines/controller.js \
  --split dev --seeds 200 --pool controller \
  --workers "$WORKERS" --gate stage1_learning --run "$PROBE" \
  --out "$PROBE/gate_learning.json"
python3 -m tank.v10.job require-gate --file "$PROBE/gate_learning.json" --name stage1_learning

echo "stage1_learning passed in $PROBE/gate_learning.json. This job stops here."
