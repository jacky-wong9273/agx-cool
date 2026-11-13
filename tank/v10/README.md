# tank/v10

The v10 training paradigm: a small policy trained from random initialization by league
self-play (PPO) on `tank/sim`, the simulator written from the official text. It uses no
code, weights or rewards of v5–v8 and nothing of `tank/scripted/engine/`.

**State: untrained.** No v10 weights exist in this repository. Nothing here was submitted.
Design: `docs/tank/V10_DESIGN.md`. What was built and how it differs from the design:
`docs/tank/V10_IMPLEMENTATION.md`.

| File | What it is |
|---|---|
| `agent.js` | the front end, used unchanged in training (Node) and deployment (QuickJS): observation → belief → options → network → commands |
| `spec.json`, `spec.py` | sizes declared by `agent.js`; the record layout shared with Python |
| `model.py` | the actor (same arithmetic as `agent.js`) and the training-only critic |
| `state.py` | full simulator state for the critic; potential and place utility |
| `rollout.py` | matches on `tank.sim` with persistent JS contexts; worker pool |
| `league.py` | tables: self, past snapshots, scripted anchors, farm |
| `ppo.py`, `train.py` | advantages, update, run loop, checkpoints, logs |
| `evaluate.py` | paired, seat-rotated place comparison with split guards |
| `export.py` | single-file export and its checks; never writes a runscript |
| `bench.py` | host benchmark (`bench.json`) |
| `splits.py`, `SPLIT_LOCK.json` | seed streams, anchors, held-out opponents |
| `config.smoke.json`, `config.probe.json`, `config.json` | CPU smoke, Stage 1 probe, main run |
| `tests/` | 47 tests |

## Setup

```
pip install -r tank/v10/requirements.txt      # torch with CUDA on the training host
node --version                                 # 20 or newer
git fetch origin cursor/tank-v8-4-sim-parity-467b   # optional: official corpus for two tests
```

## Checks (CPU, minutes)

```
python3 -m tank.sim.tests.run --out sim_tests.json
python3 -m tank.sim.tests.run --suite tank/v10/tests --out v10_tests.json
python3 -m tank.v10.splits --check
python3 -m tank.v10.train --config tank/v10/config.smoke.json --run /tmp/v10_smoke
```

## One RTX 4080: benchmark first

Nothing below has been run on the target host. No GPU figure in this repository is a measurement.

```
python3 -m tank.v10.bench --out runs/bench.json            # about 10 minutes, no training
```

It records rollout decisions per second for 1, 2, 4, … processes, where rollout time goes,
critic samples per second at minibatch 4,096 / 16,384 / 65,536 with and without mixed
precision, peak GPU memory, and one whole iteration split into rollout and learner. Then:

1. set `rollout.workers` in the configs to the process count with the best total rate
   (usually the number of physical cores minus one or two for the learner);
2. choose the largest critic for which `iteration.learner_share` is at most 0.5; if even the
   default (4 blocks × 32 channels) exceeds it, lower `critic.blocks`, or turn `ppo.amp` on if
   the benchmark shows it helps and the losses stay finite in a smoke run;
3. commit `bench.json` under `docs/tank/traces/` with the host description before Stage 1.

## Stages

Each stage has a cap and a gate (`docs/tank/V10_DESIGN.md` section 9). A missed gate stops the line.

```
# Stage 1: learning probe from scratch, at most 5e7 decisions
python3 -m tank.v10.train --config tank/v10/config.probe.json --run runs/probe1
python3 -m tank.v10.evaluate --candidate v10:runs/probe1/weights/latest.bin:shield \
    --reference js:tank/baselines/controller.js --split dev --seeds 200 --pool controller \
    --workers 8 --out runs/probe1/gate.json
#   gate: place.cand below 2.3

# Stage 2: main run, at most 2e9 decisions or 48 hours; resumable
python3 -m tank.v10.train --config tank/v10/config.json --run runs/main1
python3 -m tank.v10.train --config tank/v10/config.json --run runs/main1 --resume

# checkpoint and loadout choice (validation), then one preregistered test block
python3 -m tank.v10.evaluate --candidate v10:runs/main1/weights/latest.bin:boost:argmax \
    --reference js:tank/scripted/candidates/sc45.js --split validation --allow-validation --seeds 1200 \
    --pool calibration --workers 8 --out runs/main1/val_boost.json
python3 -m tank.v10.evaluate ... --split test --prereg docs/tank/eval/<file>.json --block 0

# rule-variant spread
python3 -m tank.v10.evaluate ... --variant shell_cell=front --variant respawn_order=yx

# export and its checks; the result is a file, not a submission
python3 -m tank.v10.export --weights runs/main1/weights/latest.bin --run runs/main1 \
    --loadout boost --out runs/main1/tank_v10_export.js
```

A player is `v10:<weights>[:loadout[:mode]]` or `js:<file>`. The mode is `sample` unless
`argmax` is given; `export.py` writes `argmax` unless `--mode sample` is given. Evaluate the
mode that will be exported.

`train.log` starts with the version and gets one line per 100 matches; `log.jsonl` has one
row per iteration; `run.json` records the config, hashes, host and `trained_decisions`.

## Not here

- No trained weights, no GPU measurement, no platform timing, no submission.
- The Stage 1 capacity probe of the design (fitting the actor to sc45's decisions) is not implemented.
- Clones of live players as sparring partners are not implemented.
