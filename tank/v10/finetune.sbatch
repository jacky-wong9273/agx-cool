#!/bin/bash
# tank v10 official-MAIN fine-tune.
# NOT a tip. Does not post. Does not edit tank/runscript.js or poker/runscript.js.
# Does not start the league and does not overwrite runs/main1.
#
# Standing rule: this is a real file in tank/v10.
#
# Site format is locked (Jacky 2026-11-02, gpu2gate1). Do not change the
# partition or the conda lines. docs/TRAINING_SBATCH.md.
#
# Submit from the repo root on the GPU host:
#   cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/finetune.sbatch
#
# The weights check runs before deps.sh, so a missing or wrong checkpoint
# exits before any install. The hash is the finished Stage 2 latest.bin.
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

# If you use Anaconda, initialize it
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base

# ~/tank is the repo root.
cd "$HOME/tank"
mkdir -p runs/slurm

export PYTHONUNBUFFERED=1

WEIGHTS="${WEIGHTS:-runs/main1/weights/latest.bin}"
DATA="${DATA:-docs/tank/traces/2026-12-01_08hkt}"
OUT="${OUT:-runs/finetune_official_2026-12-01_adv}"
CONFIG="${CONFIG:-tank/v10/config.finetune.json}"
EVAL="${EVAL:-1}"
EXPECT=a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4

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
  echo "The finished Stage 2 file is \$HOME/tank/runs/main1/weights/latest.bin from the 2e9 run (job 144362). It is not in git." >&2
  exit 1
fi
GOT="$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$WEIGHTS")"
if [[ "$GOT" != "$EXPECT" ]]; then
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

python3 -m tank.v10.finetune --config "$CONFIG" --weights "$WEIGHTS" --data "$DATA" --out "$OUT"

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
