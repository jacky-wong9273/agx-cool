#!/bin/bash
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base
# Plan A W3: supervised fit of the residual to v10 LIVE (PLAN_v11_A_hybrid.md §4.5).
# Submit ONLY after Jacky's separate yes for W3, from the repo root:  sbatch poker/v11a/w3.sbatch
# Needs python3 + numpy, and node >= 18 (the corpus phase plays v10 LIVE's exact JS bytes).
# numpy on CPU: the GPU in the lock line is not used. Outputs stay outside the repo.
# Optional env: V11A_INIT (registered weights/ file whose motif units stay frozen; default w1_draft.json,
# or the W2-kept file once it is committed and registered), V11A_OUT, V11A_CORPUS_SEED.
set -eo pipefail
REPO="$SLURM_SUBMIT_DIR"
cd "$REPO/poker/v11a"
OUT="${V11A_OUT:-$HOME/v11a_out/w3_${SLURM_JOB_ID:-manual}}"
INIT="${V11A_INIT:-w1_draft.json}"
SEED="${V11A_CORPUS_SEED:-31000}"
mkdir -p "$OUT"
git -C "$REPO" rev-parse HEAD > "$OUT/git_head.txt"
sha256sum "$REPO/poker/runscript.js" weights/*.json > "$OUT/input_sha256.txt"
node --version > "$OUT/node_version.txt"
python3 train_w3.py check > "$OUT/check.json"
python3 train_w3.py corpus --deals 3000 --seed "$SEED" --out "$OUT" > "$OUT/corpus_stdout.json"
python3 train_w3.py fit --approved-w3 --init "$INIT" --out "$OUT" > "$OUT/fit_stdout.json"
python3 train_w3.py report --out "$OUT" > "$OUT/report_stdout.json"
sha256sum "$OUT"/w3_candidate.json "$OUT"/corpus.npz > "$OUT/output_sha256.txt"
