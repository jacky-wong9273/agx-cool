#!/usr/bin/env bash
# Jacky's one command for tank v8.12a (Amendment A of INTENT_v8_12). The
# clone-then-RL sequence is train.sbatch; by hand it is:
#   bash tank/v8/run.sh bc --out runs/v812a/bc
#   bash tank/v8/run.sh --full --bc-init runs/v812a/bc/bc.pt --out runs/v812a/train
#   bash tank/v8/run.sh gate --cand runs/v812a/train/checkpoints/<tip.json weights>
# The first word picks the module: bc (tank.v8.bc, TK-R1), gate
# (tank.v8.gate_v7, TK-M6 and --fidelity for TK-M5), anything else is the
# trainer. --full is v8.12a: the v8.12 blocks below with the grass and
# ability-idle streaks floored at -0.5/tick, the path term
# phi(d') - phi(d) (phi the integral of the alpha below; a star spawn,
# another seat's pickup or a wall opening re-baselines with no pay; the
# idle tick is charged unless d' is a new best), MAIN v7 as a third
# teacher, teachers seated in odd warm/nets rounds and every late round
# (4 of {4 nets, v5, v6, v7}), 40 held matches per net picked on
# checkpoint_score + 1.645*SE, and a fresh-seed re-score of each new tip.
# The locked v8.12 sheet is --curriculum v812.
# v8.12 (--curriculum v812) plays 40000 rounds x 1200 ticks. Rounds 1-4000 are path-warm on
# the platform's one star (not a multi-star populate). Path α/β are
# 0.04·exp(1-u) and 0.06·exp(u), u = clip(d/40, 0, 1), d the length after
# the step. Warm elevates α0/β0 to 0.16/0.24 and anneals them to 0.04/0.06.
# No mid-zero scale and no wave cap. Adam's warm block peaks at 5e-3.
# The learning rate re-warms every 4000 rounds. Weights and Adam moments
# are not reset. Rounds 4001-32000 are four nets, one match, no teacher,
# on a separate learning-rate schedule that peaks at --lr (1e-3). Rounds
# 32001-40000 seat 4 of 6 from v5, v6, and the four nets, one match.
# Edge-cleaner and kill-focus are not in that pool. The tip is taken only
# from that last block. Each bot is a shared encoder plus three parallel
# trunks (move / shoot / ability). Move and shoot read ability-on at index
# 348. The ability trunk does not run on cooldown. CUDA when present, CPU
# otherwise.
# v8.11 exactly: bash tank/v8/run.sh --full --curriculum v811
# There is no early stop. This command is not a live tip. Do not post it.
# Samples (Jacky 2026-10-21): the default is staged, not --sample-every 20.
# Rounds 1-1000 write at most one sample per 100 rounds. Later rounds write
# one sample per 1000. --sample-every 0 writes none. A positive
# --sample-every N is a flat override.
# v8.10 exactly: bash tank/v8/run.sh --full --curriculum v810
# v8.9 exactly: bash tank/v8/run.sh --full --curriculum v89
# Without --full a CPU-only torch runs the 2-round x 100-tick smoke.
# v8.8 exactly: bash tank/v8/run.sh --full --curriculum v88
# v8.7 exactly: bash tank/v8/run.sh --full --curriculum v87
#   (or --curriculum stages): 1000 at 5 stars, 5000 at 3 on the center
#   column, 4000 at one star. Re-warm fractions 1, 1/2, 1/4. Stage finals
#   in checkpoints/stage{A,B,C}/.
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
# points, ties shared. v8.7 and v8.6 charge -0.5 per idle window and 0.05
# for every miss. v8.8 (the --full default) charges idle-with-star -1
# (no live star is 0), wall or border fire -0.15, a blocked go -0.10, a
# bomb that hits only its owner -0.5, a skill that matters +2, a skill
# that does nothing -3, and an ordinary miss -0.05. A typical pile is
# -5.5, under one place step of 6. rho stays fixed through the warm block
# and tracks the league from round 2001. On v8.7 it stays fixed through
# stages A and B and tracks during stage C.
# --reward default is the v8.2 reward and simulator.
# Weights start Gaussian: He-normal trunk, N(0, 0.01^2) heads, zero biases.
# Adam peaks at 1e-3. v8.8 re-warms to that peak at every block (50-round
# ramp, then cosine to 1e-4). Entropy follows, 0.01 down to 0.001. The
# v8.7 stages re-warm to 1e-3, then 5.5e-4, then 3.25e-4. The optimizers
# are not rebuilt, except the four new ones at the v8.8 4-to-8 copy.
# See docs/tank/v8/TRAINING.md.
set -euo pipefail
VER="$(cd "$(dirname "$0")" && pwd)"
echo "======== VERSION tank-$(tr -d '[:space:]' < "$VER/VERSION") ========"
# Parent of the tank/ package. Copying tank/ is enough; no other repo path is required.
ROOT="$(cd "$VER/../.." && pwd)"
cd "$ROOT"
export PYTHONPATH="$ROOT${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONUNBUFFERED=1
python3 -m pip install -r "$VER/requirements.txt"
case "${1:-}" in
  bc) shift; exec python3 -m tank.v8.bc "$@" ;;
  gate) shift; exec python3 -m tank.v8.gate_v7 "$@" ;;
  *) exec python3 -m tank.v8.train "$@" ;;
esac
