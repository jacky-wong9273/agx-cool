#!/bin/bash
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base
# C1p refit. Imitation only: pad the snapshot-fixed 6-class W3 with a zero raise_x
# output, keep its learned hidden units, freeze the W2 set (23 L1 + 5 L2), and
# fit a new decision-time corpus onto the 7-class menu.
# Submit from the repo root after Jacky's separate yes:
#   V11A_W2_INIT=/path/to/w2_kept.json sbatch poker/v11a/w3.sbatch
# Do not set V11A_OUT=$HOME/v11a_out/w3_snapshot. That directory is the read-only init.
# Do not reuse leaked candidate 6a119ecc or corpus content 8098688a.
# This script stops after the refit report. G1, then G2, are separate commands
# (docs/poker/CUT_v11_A_C1p_rx.md). Fail G1 and do not start G2.
# numpy on CPU: the GPU in the lock line is not used.
# Needs python3 + numpy, and node >= 18 (the corpus plays v10 LIVE's exact JS bytes).
set -eo pipefail
REPO="$SLURM_SUBMIT_DIR"
cd "$REPO/poker/v11a"
OUT="${V11A_OUT:-$HOME/v11a_out/c1p_w3_${SLURM_JOB_ID:-manual}}"
SNAP="$HOME/v11a_out/w3_snapshot"
case "$OUT" in
  "$SNAP"|"$SNAP"/*) echo "refused: V11A_OUT must not be $SNAP" >&2; exit 1;;
esac
W3="${V11A_W3_SNAPSHOT:-$HOME/v11a_out/w3_snapshot/w3_candidate.json}"
W2="${V11A_W2_INIT:?set V11A_W2_INIT to the w2_kept.json whose sha256 is 091ca4c56e547a5e28f52aa0263e67271a9a17f5e9ff5ed8d368628efb578beb}"
W3_SHA="1ca6ead0084ca32ab6a17595dcdcfa3acb1eb76026c4175f73900b349a826305"
W2_SHA="091ca4c56e547a5e28f52aa0263e67271a9a17f5e9ff5ed8d368628efb578beb"
SEED="${V11A_CORPUS_SEED:-31000}"
mkdir -p "$OUT"
echo "$W3_SHA  $W3" | sha256sum -c -
echo "$W2_SHA  $W2" | sha256sum -c -
git -C "$REPO" rev-parse HEAD > "$OUT/git_head.txt"
sha256sum "$REPO/poker/runscript.js" "$W3" "$W2" > "$OUT/input_sha256.txt"
node --version > "$OUT/node_version.txt"
python3 train_w3.py check > "$OUT/check.json"
python3 train_w3.py corpus --deals 3000 --seed "$SEED" --out "$OUT" > "$OUT/corpus_stdout.json"
python3 train_w3.py refit --approved-w3 \
  --w3-snapshot "$W3" --w3-sha "$W3_SHA" \
  --corpus "$OUT/corpus.npz" --out "$OUT" \
  --epochs 40 --batch 1024 --lr 0.001 --weight-decay 0.0001 --patience 5 --fit-seed 0 \
  > "$OUT/fit_stdout.json"
python3 train_w3.py report --weights "$OUT/w3_candidate.json" --corpus "$OUT/corpus.npz" --out "$OUT" \
  > "$OUT/report_stdout.json"
sha256sum "$OUT"/w3_candidate.json "$OUT"/corpus.npz > "$OUT/output_sha256.txt"
