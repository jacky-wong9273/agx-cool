#!/usr/bin/env bash
# Jacky's one command for tank v8.6. The full run is:
#   bash tank/v8/run.sh --full
# --full plays 50 star-curriculum rounds, then exactly 10000 rounds x 1200
# ticks on a 348 -> 128 -> 128 trunk (--hidden 128), on CUDA when
# present and on CPU otherwise. There is
# no early stop. Without --full a CPU-only torch runs the 2-round x 100-tick
# smoke and skips the curriculum.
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
# The curriculum keeps up to 5 stars live and pays +8 per star so the nets
# can learn the star signal the PR #40 farmers were vacuuming. The farmers
# are benched. Warm and full rounds use the same skill tables, and the nets
# cannot place a bomb during the curriculum.
# It also pays +0.5 per cell closed on that star path, as a potential: a
# death returns the walk, so a respawn cannot be paid twice.
# The first 200 full rounds are the bridge: star +8 -> +2, wave 5 -> 1,
# breadcrumb 0.5 -> 0.1, and net bombs on a growing share. Seating stays
# the skill tables. --league v85 is the old teacher-table / mixed shuffle.
# Every 20 full rounds a held league runs. Each net keeps its own best 3
# files at checkpoints/net_XX/top{1,2,3}.pt (that net only, not a shared pack).
# best.js loads the single top1 named by checkpoints/tip.json.
# Score: mean_place - 0.05*mean_score - 0.15*mean_kills.
# Reward (--reward rank), all in official points: +2 star, +3 kill,
# -0.5 hp lost; a death costs 2 + rho * ticks out of play / 50 (the respawn
# trip, or every tick left for the final one); place +9/+3/-3/-9 on
# points, ties shared; -0.5 per idle window; -0.25 per wave of rival stars.
# rho starts at 1 and tracks the league's points per live window after the
# bridge. The simulator plays the platform's one-star rules in this mode.
# --reward default is the v8.2 reward and simulator.
# Weights start Gaussian: He-normal trunk, N(0, 0.01^2) heads, zero biases.
# Adam peaks at 1e-3 (the 50 curriculum rounds are the warmup) and cosines
# to 1e-4 across the 10000. Entropy stays 0.01 through the curriculum, then
# 0.01 -> 0.001 across the 10000. See docs/tank/v8/TRAINING.md.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
export PYTHONUNBUFFERED=1
python3 -m pip install -r tank/v8/requirements.txt
exec python3 -m tank.v8.train "$@"
