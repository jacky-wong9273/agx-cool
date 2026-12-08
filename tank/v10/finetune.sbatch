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
# Full multi-window official trace audits (459 v13 matches; 587 v12 matches):
#   cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.finetune_v13_all.json sbatch tank/v10/finetune.sbatch
#   cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.finetune_v12_all.json sbatch tank/v10/finetune.sbatch
#
# The weights check runs before deps.sh, so a missing or wrong checkpoint
# exits before any install. The expected sha256 is CONFIG's weights_sha256.
# The default is the live MAIN version 13 actor (582b829e, the advantage fly's
# latest.bin) on its own official traces docs/tank/traces/2026-12-03_08hkt.
# The trainer refuses weights that did not play the traces (LIVE_ACTORS in
# tank/v10/official.py, then a provenance audit of every logged decision).
# v13 is an argmax export, so the run ends with verdict "unidentified":
# finetune.json holds the audit and the live place, nothing is trained and
# nothing is exported. docs/tank/V10_FINETUNE_PARADIGM.md.
# An OUT that already holds a fine-tune is refused, so the three 1 Dec flies in
# runs/finetune_official_2026-12-01, runs/finetune_official_2026-12-01_warm and
# runs/finetune_official_2026-12-01_adv are never overwritten.
# CONFIG picks the schedule file (and supplies default WEIGHTS, DATA, OUT when
# those variables are not explicitly set in the caller's environment).
# For an export registered as "sample", the trainer keeps one candidate (the
# best held-out epoch) and ends with the pre-registered play check of
# config.finetune.json "check" against the starting weights: head to head and
# against the calibration pool on dev seeds (tank/v10/playcheck.py,
# docs/tank/V10_CONTINUATION_CHECK.md). Only verdict "candidate" writes
# weights/latest.bin; with any other verdict nothing is exported and the live
# MAIN stays.
# A check that died leaves verdict "check_pending"; run
#   python3 -m tank.v10.finetune --check-only --out "$OUT"
# to resume it from the rows in $OUT/check, then export by hand.
# EVAL=1 (the default) exports a candidate into the fine-tune run directory
# with loadout boost and mode argmax. EVAL=0 skips that export. The 1200-seed
# validation evaluate against the league weights a9759ab1 is not part of this
# job; finetune.json "confirm" holds the command.
# docs/tank/FLY_v10_official_finetune.md.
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

WEIGHTS_SET="${WEIGHTS+1}"
DATA_SET="${DATA+1}"
OUT_SET="${OUT+1}"
WEIGHTS="${WEIGHTS:-runs/finetune_official_2026-12-01_adv/weights/latest.bin}"
DATA="${DATA:-docs/tank/traces/2026-12-03_08hkt}"
OUT="${OUT:-runs/finetune_official_2026-12-03_audit}"
CONFIG="${CONFIG:-tank/v10/config.finetune.json}"
EVAL="${EVAL:-1}"

if [[ ! -f "$CONFIG" ]]; then
  echo "missing $CONFIG" >&2
  exit 1
fi
if [[ -z "$WEIGHTS_SET" ]]; then
  WEIGHTS="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["weights"])' "$CONFIG")"
fi
if [[ -z "$DATA_SET" ]]; then
  DATA="$(python3 -c 'import json,sys; d=json.load(open(sys.argv[1]))["data"]; print(",".join(d) if isinstance(d,list) else d)' "$CONFIG")"
fi
if [[ -z "$OUT_SET" ]]; then
  OUT="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["run"])' "$CONFIG")"
fi

python3 -c 'from tank.v10 import VERSION; print("======== VERSION %s official finetune ========" % VERSION)'
echo "weights=$WEIGHTS data=$DATA out=$OUT config=$CONFIG eval=$EVAL host=$(hostname) date=$(date -Is) job=${SLURM_JOB_ID:-local}"

EXPECT="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["weights_sha256"])' "$CONFIG")"

python3 -c 'import json,os,sys
raw=sys.argv[1]
dirs=[raw] if os.path.exists(raw) else [s.strip() for part in raw.split(",") for s in part.split(os.pathsep) if s.strip()]
for root in dirs:
    p=os.path.join(root,"manifest.json")
    if os.path.isfile(p):
        d=json.load(open(p))
        if d.get("fetch_status")=="blocked":
            sys.stderr.write((d.get("blocker") or "trace fetch is blocked")+"\n")
            raise SystemExit(1)
' "$DATA"

if [[ ! -f "$WEIGHTS" ]]; then
  echo "missing $WEIGHTS" >&2
  echo "expected sha256 $EXPECT ($CONFIG weights_sha256)" >&2
  echo "MAIN v13 plays 582b829e: \$HOME/tank/runs/finetune_official_2026-12-01_adv/weights/latest.bin (the advantage fly's epoch 2)." >&2
  echo "The league weights a9759ab1 are \$HOME/tank/runs/main1/weights/latest.bin from the 2e9 run (job 144362). Neither is in git." >&2
  exit 1
fi
GOT="$(python3 -c 'import hashlib,sys; print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$WEIGHTS")"
if [[ "$GOT" != "$EXPECT" ]]; then
  echo "weights sha256 $GOT" >&2
  echo "expected $EXPECT" >&2
  exit 1
fi
if [[ "$(readlink -f "$OUT")" == "$(readlink -f "$(dirname "$(dirname "$WEIGHTS")")")" ]]; then
  echo "refusing to write the fine-tune into $OUT, the run that holds its starting weights" >&2
  exit 1
fi
if [[ -e "$OUT/weights/latest.bin" || -e "$OUT/finetune.json" ]]; then
  echo "$OUT already holds a fine-tune; set OUT to a new directory" >&2
  exit 1
fi

nvidia-smi -L || true
# Install into this conda base only what is missing or wrong, then re-check.
. tank/v10/deps.sh

python3 -m tank.v10.finetune --config "$CONFIG" --weights "$WEIGHTS" --data "$DATA" --out "$OUT"

VERDICT="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["verdict"])' "$OUT/finetune.json")"
echo "verdict=$VERDICT"
if [[ "$VERDICT" == "unidentified" ]]; then
  echo "verdict unidentified: the traces are argmax play of $EXPECT; $OUT/finetune.json holds the audit and the live place."
  echo "Nothing is trained or exported. docs/tank/V10_FINETUNE_PARADIGM.md"
  exit 0
fi
if [[ "$VERDICT" != "candidate" ]]; then
  echo "verdict $VERDICT: no fine-tune output; the starting weights $EXPECT stay and nothing is exported"
  exit 0
fi

if [[ "$EVAL" == "1" ]]; then
  python3 -m tank.v10.export --weights "$OUT/weights/latest.bin" --run "$OUT" \
    --loadout boost --mode argmax --out "$OUT/tank_v10_finetune_export.js"
else
  echo "EVAL=0: export is skipped"
fi
