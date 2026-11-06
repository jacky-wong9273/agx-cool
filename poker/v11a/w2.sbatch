#!/bin/bash
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base
# Plan A W2: greedy motif ablation on the G2 development seeds, then a fresh-seed confirmation
# (PLAN_v11_A_hybrid.md §4.5). This selects weights by match results (tuning): submit ONLY after
# Jacky's yes, from the repo root:  V11A_FRESH_SEED=<base> sbatch poker/v11a/w2.sbatch
# Needs python3 + numpy, and node >= 18 (opponents v8/v9/v10 are exact JS bytes). CPU only.
set -eo pipefail
REPO="$SLURM_SUBMIT_DIR"
cd "$REPO/poker/v11a"
FRESH="${V11A_FRESH_SEED:?set V11A_FRESH_SEED: a fresh G2 seed base chosen by Jacky, >= 7000 away from 7700}"
OUT="${V11A_OUT:-$HOME/v11a_out/w2_${SLURM_JOB_ID:-manual}}"
mkdir -p "$OUT"
git -C "$REPO" rev-parse HEAD > "$OUT/git_head.txt"
sha256sum "$REPO/poker/runscript.js" weights/*.json > "$OUT/input_sha256.txt"
node --version > "$OUT/node_version.txt"
python3 w2_ablate.py check > "$OUT/check.json"
python3 w2_ablate.py run --approved-w2 --deals 3000 --dev-seed 7700 --fresh-seed "$FRESH" --workers 4 --out "$OUT" \
  > "$OUT/run_stdout.json"
sha256sum "$OUT"/w2_kept.json > "$OUT/output_sha256.txt"
