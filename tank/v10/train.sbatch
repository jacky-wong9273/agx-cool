#!/bin/bash
# tank v10 Stage 2 main run.
# NOT a tip. Does not post. Does not edit tank/runscript.js or poker/runscript.js.
#
# Standing rule: this is a real file in tank/v10.
#
# Site format is locked (Jacky 2026-11-02, gpu2gate1). Do not change the
# partition or the conda lines. docs/TRAINING_SBATCH.md.
#
# Submit after probe.sbatch has written a passing learning gate:
#   cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/train.sbatch
#
# The first commands read that gate. A missing file or a failed gate exits
# before preflight and before train. This script does not run the bench or
# the capacity probe; those are the probe job, on this host.
#
# Once both gates are present and passed, tank/v10/deps.sh installs numpy,
# quickjs==1.19.4, a cu124 CUDA torch and Node 20+ into conda base when they
# are missing or wrong, then re-checks them.
#
# Then:
#   1. rollout.workers from runs/bench.json into a run-local copy of config.json.
#      A checkpoint already in the main run keeps the config it started with.
#   2. preflight with the capacity gate and the learning gate
#   3. train. The config caps it at 2e9 decisions and 48 hours of this train
#      process. --resume when a checkpoint is already there. seconds in
#      ckpt.pt stay the total trained time. Submitting this file again
#      continues it.
#   4. validation evaluate and export when EVAL=1 (the default). EVAL=0 skips
#      both. The export path is under the run directory.
#
# Tell the system the resources you need. This farm accepts --cpus-per-task=4.
# rollout.workers stays within SLURM_CPUS_PER_TASK.
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL
#SBATCH --job-name=tank-v10-main
#SBATCH --output=runs/slurm/%x-%j.out
#SBATCH --error=runs/slurm/%x-%j.err

set -euo pipefail

# If you use Anaconda, initialize it
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base

# ~/tank is the repo root.
cd "$HOME/tank"
mkdir -p runs/slurm

export PYTHONUNBUFFERED=1

BENCH="${BENCH:-runs/bench.json}"
CAPACITY="${CAPACITY:-runs/capacity}"
PROBE="${PROBE:-runs/probe1}"
MAIN="${MAIN:-runs/main1}"
CPUS="${SLURM_CPUS_PER_TASK}"
EVAL="${EVAL:-1}"

python3 -c 'from tank.v10 import VERSION; print("======== VERSION %s main ========" % VERSION)'
echo "bench=$BENCH capacity=$CAPACITY probe=$PROBE main=$MAIN eval=$EVAL cpus=$CPUS host=$(hostname) date=$(date -Is) job=${SLURM_JOB_ID:-local}"

# Before any GPU work, preflight, or training.
python3 -m tank.v10.job require-gate --file "$PROBE/gate_learning.json" --name stage1_learning
python3 -m tank.v10.job require-gate --file "$CAPACITY/probe.json" --name stage1_capacity
if [[ ! -f "$BENCH" ]]; then
  echo "no $BENCH. The probe job writes it." >&2
  exit 1
fi

nvidia-smi -L || true
# Install into this conda base only what is missing or wrong, then re-check.
. tank/v10/deps.sh

if [[ -f "$MAIN/ckpt.pt" && -f "$MAIN/config.json" ]]; then
  echo "checkpoint in $MAIN: keeping its run-local config and workers"
else
  python3 -m tank.v10.job apply-workers --bench "$BENCH" --config tank/v10/config.json --out "$MAIN/config.json" --cpus "$CPUS"
fi
WORKERS="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["rollout"]["workers"])' "$MAIN/config.json")"
echo "rollout.workers=$WORKERS"

python3 -m tank.v10.preflight --config "$MAIN/config.json" --run "$MAIN" \
  --bench "$BENCH" --gate "$CAPACITY/probe.json" --gate "$PROBE/gate_learning.json"

if [[ -f "$MAIN/ckpt.pt" ]]; then
  echo "resuming Stage 2 in $MAIN"
  python3 -m tank.v10.train --config "$MAIN/config.json" --run "$MAIN" --resume
else
  python3 -m tank.v10.train --config "$MAIN/config.json" --run "$MAIN"
fi

if [[ "$EVAL" == "1" ]]; then
  python3 -m tank.v10.evaluate \
    --candidate "v10:$MAIN/weights/latest.bin:boost:argmax" \
    --reference js:tank/scripted/candidates/sc45.js \
    --split validation --allow-validation --seeds 1200 \
    --pool calibration --workers "$WORKERS" \
    --out "$MAIN/val_boost.json"
  python3 -m tank.v10.export --weights "$MAIN/weights/latest.bin" --run "$MAIN" \
    --loadout boost --out "$MAIN/tank_v10_export.js"
else
  echo "EVAL=0: validation evaluate and export are skipped"
fi
