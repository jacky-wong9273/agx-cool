#!/usr/bin/env bash
# Jacky's one command for tank v8.7. The full run is:
#   bash tank/v8/run.sh --full
# --full plays exactly 10000 rounds x 1200 ticks on a 348 -> 128 -> 128
# trunk (--hidden 128), on CUDA when present and on CPU otherwise. Those
# 10000 rounds are three star stages: A 1000 rounds at 5 stars, B 5000 at
# 3 stars on the center column, C 4000 at the platform's one star. Learning
# rate and entropy re-warm between stages. Weights and Adam moments
# continue. Each stage writes checkpoints/stage{A,B,C}/net_XX.pt. There is
# no early stop. Without --full a CPU-only torch runs the 2-round x 100-tick
# smoke and skips the stages.
# v8.6 exactly: bash tank/v8/run.sh --full --curriculum v86
#   (50 star-curriculum rounds, then 10000, the first 200 a bridge)
# v8.4 plays the platform engine (--engine platform) on the 32 recorded AGX
# maps (--map platform): executor, cadence, vision, hits, skills, bombs,
# kills, spawns, and observations as traced. Diagonal shells bounce off
# steel and can hit their owner, straight shells stop on steel, brick and
# mounds absorb. Fire is masked when the shot is a steel dud or can bounce
# back onto the shooter, and each shell that touches no rival costs 0.05.
# v8.5 pushes the nets onto the star: the breadcrumb walks the shortest open
# path to the nearest live star (else star site) and stays on at 0.1 a cell
# after the bridge, and the place reward ranks on points alone, seats tied
# on points sharing. Logs and the held league keep the official standings.
# v8.6 keeps that reward and benches the teachers. Twelve locked nets, three
# of each loadout (seat i is LOADOUTS[i % 4]), one of each skill per table.
# --farmers 0 (the default) seats no v5, v6, edge, or hunter. --farmers 1
# replaces one rotating shield net with v5. Scripted v5/v6 tables are eval
# probes only.
# v8.5 exactly: --league v85
# v8.4 exactly: --league v85 --breadcrumb center --breadcrumb-full 0 --place-key standings
# v8.3 exactly: --league v85 --shell-rules v8.2 --fire-guard off --wasted-shot 0 --hidden 256
#   --breadcrumb center --breadcrumb-full 0 --place-key standings
# Seat CPU budget of a module, on the recorded platform calls with QuickJS
# scaled to the platform: python3 -m tank.v8.budget --module best.js
# Stage A keeps 5 stars live and pays +8 per star. Stage B keeps 3, on
# (10, 10), (10, 7), and (10, 13), and pays +5. Stage C is the platform
# one-star rule and pays +2, so it can be tipped. The farmers stay benched.
# Skill tables are the seating in every stage. Stage A cannot place a bomb.
# Stages B and C can. The breadcrumb is the star path: 0.5, then 0.3, then
# 0.1 a cell. A death returns the walk, so a respawn cannot be paid twice.
# --league v85 is the old teacher-table / mixed shuffle and the v8.5 bridge.
# Every 20 full rounds a held league runs. Each net keeps its own best 3
# files at checkpoints/net_XX/top{1,2,3}.pt (that net only, not a shared pack).
# best.js loads the single top1 named by checkpoints/tip.json.
# Score: mean_place - 0.05*mean_score - 0.15*mean_kills.
# Reward (--reward rank), all in official points: +2 star, +3 kill,
# -0.5 hp lost; a death costs 2 + rho * ticks out of play / 50 (the respawn
# trip, or every tick left for the final one); place +9/+3/-3/-9 on
# points, ties shared; -0.5 per idle window; -0.25 per wave of rival stars.
# rho starts at 1 and stays there through stages A and B. It tracks the
# league's points per live window during stage C. Stage C plays the
# platform's one-star rules.
# --reward default is the v8.2 reward and simulator.
# Weights start Gaussian: He-normal trunk, N(0, 0.01^2) heads, zero biases.
# Adam peaks at 1e-3. Stage A ramps there over 50 rounds, then cosines to
# 1e-4 by round 1000. Stages B and C re-warm to 5.5e-4 and 3.25e-4, then
# cosine to 1e-4 again. Entropy follows the same fractions, from 0.01 to
# 0.001. The optimizers are not rebuilt. See docs/tank/v8/TRAINING.md.
set -euo pipefail
echo "======== VERSION tank-v8.7 ========"
VER="$(cd "$(dirname "$0")" && pwd)"
# Parent of the tank/ package. Copying tank/ is enough; no other repo path is required.
ROOT="$(cd "$VER/../.." && pwd)"
cd "$ROOT"
export PYTHONPATH="$ROOT${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONUNBUFFERED=1
python3 -m pip install -r "$VER/requirements.txt"
exec python3 -m tank.v8.train "$@"
