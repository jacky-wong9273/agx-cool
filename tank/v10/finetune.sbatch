#!/bin/bash
# tank v10 official-MAIN fine-tune.
# NOT a tip. Does not post. Does not edit tank/runscript.js or poker/runscript.js.
# Does not start the league and does not overwrite runs/main1.
#
# Standing rule: this is a real file in tank/v10.
#
# Partition batch follows the site header (docs/TRAINING_SBATCH.md); Conda
# initialization (CONDA_SH / CONDA_ENV, default base) and REPO_ROOT are parameterized.
#
# Submit from the repository root:
#   mkdir -p runs/slurm && sbatch tank/v10/finetune.sbatch
#
# The weights check runs before deps.sh, so a missing or wrong checkpoint
# exits before any install. By default EXPECT pins the finished Stage 2
# latest.bin (a9759ab1..., job 144362); for from-scratch reproduction with
# newly trained Stage 2 weights, pass EXPECT=<new_sha256> or EXPECT=any
# (or WEIGHTS_SHA256=...).
# The default OUT is the third (advantage) fly. An OUT that already holds a
# fine-tune is refused, so the first and warm flies in
# runs/finetune_official_2026-12-01 and runs/finetune_official_2026-12-01_warm
# are never overwritten. CONFIG picks the schedule file.
# The trainer ends with a 200-seed dev screen of its candidates against the
# league weights. Only verdict "candidate" writes weights/latest.bin; with
# verdict "keep_league" nothing is exported and MAIN version 12 stays.
# A screen that died leaves verdict "screen_pending"; run
#   python3 -m tank.v10.finetune --screen-only --out "$OUT"
# to resume it from $OUT/screen_rows.jsonl, then export by hand.
# EVAL=1 (the default) exports a candidate into the fine-tune run directory
# with loadout boost and mode argmax. EVAL=0 skips that export. The 1200-seed
# validation evaluate is not part of this job; finetune.json "confirm" holds
# the command. docs/tank/FLY_v10_official_finetune.md.
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=04:00:00 --mail-type=ALL
#SBATCH --job-name=tank-v10-finetune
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

WEIGHTS="${WEIGHTS:-runs/main1/weights/latest.bin}"
DATA="${DATA:-docs/tank/traces/2026-12-01_08hkt}"
OUT="${OUT:-runs/finetune_official_2026-12-01_adv}"
CONFIG="${CONFIG:-tank/v10/config.finetune.json}"
EVAL="${EVAL:-1}"
DEFAULT_EXPECT=a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4
if [[ -z "${EXPECT+x}" && -z "${WEIGHTS_SHA256+x}" && -f "$CONFIG" ]]; then
  EXPECT="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1])).get("weights_sha256",""))' "$CONFIG")"
else
  EXPECT="${EXPECT-${WEIGHTS_SHA256-$DEFAULT_EXPECT}}"
fi

python3 -c 'from tank.v10 import VERSION; print("======== VERSION %s official finetune ========" % VERSION)'
echo "weights=$WEIGHTS data=$DATA out=$OUT config=$CONFIG eval=$EVAL host=$(hostname) date=$(date -Is) job=${SLURM_JOB_ID:-local}"

python3 -c 'import json,os,sys
p=os.path.join(sys.argv[1],"manifest.json")
if os.path.isfile(p):
    d=json.load(open(p))
    if d.get("fetch_status")=="blocked":
        sys.stderr.write((d.get("blocker") or "trace fetch is blocked")+"\n")
        raise SystemExit(1)
' "$DATA"

if [[ ! -f "$WEIGHTS" ]]; then
  echo "missing $WEIGHTS" >&2
  echo "expected sha256 $EXPECT" >&2
  echo "The finished Stage 2 file is runs/main1/weights/latest.bin from the 2e9 run (job 144362). It is not in git." >&2
  exit 1
fi
GOT="$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$WEIGHTS")"
if [[ -n "$EXPECT" && "$EXPECT" != "any" && "$GOT" != "$EXPECT" ]]; then
  echo "weights sha256 $GOT" >&2
  echo "expected $EXPECT" >&2
  exit 1
fi
if [[ "$(readlink -f "$OUT")" == "$(readlink -f "$(dirname "$(dirname "$WEIGHTS")")")" ]]; then
  echo "refusing to write the fine-tune into the league run $OUT" >&2
  exit 1
fi
if [[ -e "$OUT/weights/latest.bin" || -e "$OUT/finetune.json" ]]; then
  echo "$OUT already holds a fine-tune; set OUT to a new directory" >&2
  exit 1
fi
if [[ ! -f "$CONFIG" ]]; then
  echo "missing $CONFIG" >&2
  exit 1
fi

nvidia-smi -L || true
# Install into this conda base only what is missing or wrong, then re-check.
. tank/v10/deps.sh

python3 -m tank.v10.finetune --config "$CONFIG" --weights "$WEIGHTS" --weights-sha256 "$EXPECT" --data "$DATA" --out "$OUT"

VERDICT="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["verdict"])' "$OUT/finetune.json")"
echo "verdict=$VERDICT"
if [[ "$VERDICT" != "candidate" ]]; then
  echo "verdict $VERDICT: no fine-tune output; the league weights $EXPECT stay and nothing is exported"
  exit 0
fi

if [[ "$EVAL" == "1" ]]; then
  python3 -m tank.v10.export --weights "$OUT/weights/latest.bin" --run "$OUT" \
    --loadout boost --mode argmax --out "$OUT/tank_v10_finetune_export.js"
else
  echo "EVAL=0: export is skipped"
fi
