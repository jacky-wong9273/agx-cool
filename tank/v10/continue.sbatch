#!/bin/bash
# tank v10 continuation of the league: three learner seats, one frozen copy of the start.
# NOT a tip. Does not post. Does not edit tank/runscript.js or poker/runscript.js.
#
# Standing rule: this is a real file in tank/v10.
#
# Site format is locked (Jacky 2026-11-02, gpu2gate1). Do not change the
# partition or the conda lines. docs/TRAINING_SBATCH.md.
#
# Job 1 names the config and a new run directory; every later job names only the directory:
#   cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.continue_funded.json CONT=runs/continue_funded1 sbatch tank/v10/continue.sbatch
#   cd ~/tank && mkdir -p runs/slurm && CONT=runs/continue_funded1 sbatch tank/v10/continue.sbatch
# Boost-aligned curriculum continuation (actor LR warmup, post-step KL rollback, boost learner seats, strong_anchors guard):
#   cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.continue_boost.json CONT=runs/continue_boost1 sbatch tank/v10/continue.sbatch
#   cd ~/tank && mkdir -p runs/slurm && CONT=runs/continue_boost1 sbatch tank/v10/continue.sbatch
#
# docs/tank/V10_CONTINUATION_RESUME.md (the funded run, its jobs and what each job reads),
# docs/tank/V10_CONTINUATION_CHECK.md (the play check), docs/tank/FLY_v10_official_finetune.md.
# With its defaults (CONT runs/continue_2026-12-03, whose check failed) it exits 0 at once.
#
# Before deps.sh, it exits on missing Stage 1 gates or bench, on a CONT whose run.json says
# check_failed (exit 0), on a new CONT without CONFIG, on start weights or a league reference
# whose sha256 is not the expected one, on a run directory that is the source run, and on a
# CONT another job holds (flock CONT/job.lock). The start weights and the critic checkpoint are
# read, never written; the trainer copies the frozen weights into the run directory.
#
# Then:
#   1. python3 -m tank.v10.status reads CONT (and CONFIG, if given) and writes CONT/status.json:
#      new, train, evaluate, done, failed (exit 0) or refused (exit 1). tank/v10/status.py.
#   2. new: rollout.workers from runs/bench.json into the run-local CONT/config.json. A run with
#      a checkpoint keeps the config it started with; CONFIG must then match it or be left unset.
#   3. new or train: preflight with the capacity gate and the learning gate, then train,
#      --resume when a checkpoint is there. Each train process stops itself after 36 hours
#      (run.max_hours, this process only), which leaves the rest of the 48 hours for a look in
#      flight, the final look and step 5. The run reads itself with its play_check
#      (tank/v10/playcheck.py) at each look and at its end; a look that stops it or a final look
#      that fails writes check_failed to run.json, and the job exits 0 with nothing evaluated or
#      exported. A failed run is never resumed. A run the train step did not finish (status
#      train after it) exits 0: submit the job-2 line again. Evaluate and done skip this step.
#   4. status again, into CONT/status.json.
#   5. when EVAL=1 (the default) and the check passed: the tip bar, unchanged (1200 validation
#      seeds against the league weights, calibration pool), and the same seeds with every
#      opponent the league actor (--field). Each is six resumable 200-seed chunks and a merge,
#      so submitting this file again continues them. The export is written only when the bar
#      passes (ub < 0 and no errors, faults or forfeits). Nothing is tipped. A run whose bar
#      and field reading are already merged (phase done) prints them and exits 0.
#
# Tell the system the resources you need. This farm accepts --cpus-per-task=4.
# rollout.workers stays within SLURM_CPUS_PER_TASK.
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL
#SBATCH --job-name=tank-v10-continue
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
CONFIG="${CONFIG:-}"
CONT="${CONT:-runs/continue_2026-12-03}"
REF="${REF:-runs/main1/weights/latest.bin}"
LEAGUE_SHA=a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4
CPUS="${SLURM_CPUS_PER_TASK}"
EVAL="${EVAL:-1}"
STRONG="${STRONG:-1}"

python3 -c 'from tank.v10 import VERSION; print("======== VERSION %s continuation ========" % VERSION)'
echo "config=${CONFIG:-(the run's own)} cont=$CONT ref=$REF eval=$EVAL strong=$STRONG cpus=$CPUS host=$(hostname) date=$(date -Is) job=${SLURM_JOB_ID:-local}"

python3 -m tank.v10.job require-gate --file "$PROBE/gate_learning.json" --name stage1_learning
python3 -m tank.v10.job require-gate --file "$CAPACITY/probe.json" --name stage1_capacity
if [[ ! -f "$BENCH" ]]; then
  echo "no $BENCH. The probe job writes it." >&2
  exit 1
fi

if [[ -f "$CONT/run.json" && "$(python3 -c 'import json,sys; print(bool(json.load(open(sys.argv[1])).get("check_failed")))' "$CONT/run.json")" == "True" ]]; then
  echo "$CONT: the in-run check failed (run.json check_failed). Not resumed, not evaluated, not exported."
  exit 0
fi

sha() { python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$1"; }
field() { python3 -c 'import json,sys; d=json.load(open(sys.argv[1]))
for k in sys.argv[2].split("."): d=d[k]
print(d)' "$1" "$2"; }

if [[ -f "$CONT/ckpt.pt" ]]; then
  RUNCFG="$CONT/config.json"
  if [[ ! -f "$RUNCFG" ]]; then
    echo "$CONT has a checkpoint but no config.json: a run resumes with the config it started with" >&2
    exit 1
  fi
  echo "checkpoint in $CONT: job 2 or later, with its run-local config"
elif [[ -n "$CONFIG" ]]; then
  RUNCFG="$CONFIG"
else
  echo "$CONT has no checkpoint: job 1 names CONFIG (docs/tank/V10_CONTINUATION_RESUME.md section 7)" >&2
  exit 1
fi
START="$(field "$RUNCFG" init_from.weights)"
EXPECT="$(field "$RUNCFG" init_from.weights_sha256)"
for f in "$START" "$REF"; do
  if [[ ! -f "$f" || -L "$f" ]]; then
    echo "missing, or a symlink: $f" >&2
    exit 1
  fi
done
if [[ "$(sha "$START")" != "$EXPECT" ]]; then
  echo "$START is not $EXPECT ($RUNCFG init_from.weights_sha256)" >&2
  exit 1
fi
if [[ "$(sha "$REF")" != "$LEAGUE_SHA" ]]; then
  echo "$REF is not the league weights $LEAGUE_SHA: the bar's reference does not move" >&2
  exit 1
fi
SRC="$(dirname "$(dirname "$(realpath "$START")")")"
mkdir -p "$CONT"
if [[ "$(realpath "$CONT")" == "$SRC" || "$(realpath "$CONT")" == "$SRC"/* ]]; then
  echo "$CONT is inside the source run $SRC: a continuation writes a new directory" >&2
  exit 1
fi

# one job at a time on a run directory; the lock goes with this job's processes
if command -v flock >/dev/null 2>&1; then
  exec 9>>"$CONT/job.lock"
  if ! flock -n 9; then
    echo "$CONT is held by another job (flock $CONT/job.lock). Submit the next job after that one ends" >&2
    exit 1
  fi
else
  echo "flock not found: make sure no other job uses $CONT"
fi

nvidia-smi -L || true
# Install into this conda base only what is missing or wrong, then re-check.
. tank/v10/deps.sh

python3 -m tank.v10.status --run "$CONT" ${CONFIG:+--config "$CONFIG"} --out "$CONT/status.json"
PHASE="$(field "$CONT/status.json" phase)"
if [[ "$PHASE" == "failed" ]]; then
  echo "$CONT: the play check ended the run. Not resumed, not evaluated, not exported."
  exit 0
fi

if [[ "$PHASE" == "new" ]]; then
  python3 -m tank.v10.job apply-workers --bench "$BENCH" --config "$CONFIG" --out "$CONT/config.json" --cpus "$CPUS"
fi
WORKERS="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["rollout"]["workers"])' "$CONT/config.json")"
echo "rollout.workers=$WORKERS"

if [[ "$PHASE" == "new" || "$PHASE" == "train" ]]; then
  python3 -m tank.v10.preflight --config "$CONT/config.json" --run "$CONT" \
    --bench "$BENCH" --gate "$CAPACITY/probe.json" --gate "$PROBE/gate_learning.json"
  if [[ -f "$CONT/ckpt.pt" ]]; then
    echo "resuming the continuation in $CONT"
    python3 -m tank.v10.train --config "$CONT/config.json" --run "$CONT" --resume
  else
    python3 -m tank.v10.train --config "$CONT/config.json" --run "$CONT"
  fi
  python3 -m tank.v10.status --run "$CONT" --out "$CONT/status.json"
  PHASE="$(field "$CONT/status.json" phase)"
else
  echo "phase $PHASE: training is done, the final look passed"
fi

CHECK="$(python3 -c 'import hashlib,json,os,sys
d = json.load(open(sys.argv[1]))
c = d.get("play_check")
if c is None or c["status"] != "passed":
    print("none" if c is None else c["status"])
    raise SystemExit
final = c["looks"][-1]
latest = os.path.join(os.path.dirname(sys.argv[1]), "weights", "latest.bin")
same = final["final"] and hashlib.sha256(open(latest, "rb").read()).hexdigest() == final["weights_sha256"]
print("passed" if same else "latest.bin is not the weights of the final look")' "$CONT/run.json")"
echo "in-run check: $CHECK"
if [[ "$CHECK" == "running" || "$PHASE" == "train" ]]; then
  echo "the run has not reached its end (max_hours): submit again to resume it and its looks:"
  echo "  cd ~/tank && mkdir -p runs/slurm && CONT=$CONT sbatch tank/v10/continue.sbatch"
  exit 0
fi
if [[ "$CHECK" != "passed" ]]; then
  echo "the play check did not pass: nothing is evaluated or exported. run.json play_check and $CONT/check hold the looks."
  exit 0
fi
if [[ "$PHASE" == "done" ]]; then
  echo "phase done: the bar and the field reading are merged, nothing is played again:"
  python3 -c 'import json,sys; print(json.dumps(json.load(open(sys.argv[1]))["bar"]))' "$CONT/status.json"
  exit 0
fi

if [[ "$EVAL" != "1" ]]; then
  echo "EVAL=0: the bar, the field reading and the export are skipped"
  exit 0
fi
for first in 0 200 400 600 800 1000; do
  python3 -m tank.v10.evaluate \
    --candidate "v10:$CONT/weights/latest.bin:boost:argmax" --reference "v10:$REF:boost:argmax" \
    --split validation --allow-validation --first $first --seeds 200 \
    --pool calibration --workers "$WORKERS" --out "$CONT/val_vs_league_$first.json"
done
python3 -m tank.v10.evaluate --merge "$CONT"/val_vs_league_{0,200,400,600,800,1000}.json --out "$CONT/val_vs_league.json"
for first in 0 200 400 600 800 1000; do
  python3 -m tank.v10.evaluate \
    --candidate "v10:$CONT/weights/latest.bin:boost:argmax" --reference "v10:$REF:boost:argmax" \
    --split validation --allow-validation --first $first --seeds 200 \
    --field "v10:$REF:boost:argmax" --workers "$WORKERS" --out "$CONT/field_vs_league_$first.json"
done
python3 -m tank.v10.evaluate --merge "$CONT"/field_vs_league_{0,200,400,600,800,1000}.json --out "$CONT/field_vs_league.json"
if [[ "$STRONG" == "1" ]]; then
  for first in 0 200 400 600 800 1000; do
    python3 -m tank.v10.evaluate \
      --candidate "v10:$CONT/weights/latest.bin:boost:argmax" --reference "v10:$REF:boost:argmax" \
      --split validation --allow-validation --first $first --seeds 200 \
      --pool strong_anchors --workers "$WORKERS" --out "$CONT/strong_vs_league_$first.json"
  done
  python3 -m tank.v10.evaluate --merge "$CONT"/strong_vs_league_{0,200,400,600,800,1000}.json --out "$CONT/strong_vs_league.json"
fi

BAR="$(python3 -c 'import json,sys; r=json.load(open(sys.argv[1]))
clean = all(v == 0 for k in ("errors", "faults", "forfeits") for v in r[k].values())
print("passed" if r["ub"] < 0 and clean else "not passed")' "$CONT/val_vs_league.json")"
echo "bar against $LEAGUE_SHA: $BAR"
if [[ -f "$CONT/strong_vs_league.json" ]]; then
  python3 -c 'import json,sys; r=json.load(open(sys.argv[1])); print("strong_anchors (diagnostic): delta=%.4f se=%.4f ub=%.4f lb=%.4f" % (r["delta"], r["se"], r["ub"], r["lb"]))' "$CONT/strong_vs_league.json"
fi
if [[ "$BAR" == "passed" ]]; then
  python3 -m tank.v10.export --weights "$CONT/weights/latest.bin" --run "$CONT" \
    --loadout boost --out "$CONT/tank_v10_export.js"
else
  echo "no export: the candidate is not shown better than the league weights"
fi
python3 -m tank.v10.status --run "$CONT" --out "$CONT/status.json"
