# tank/v10

The v10 training paradigm: a small policy trained from random initialization by league
self-play (PPO) on `tank/sim`, the simulator written from the official text. It uses no
code, weights or rewards of v5–v8 and nothing of `tank/scripted/engine/`.

**State: untrained.** No v10 weights exist in this repository. Nothing here was submitted.
No GPU has run this code. Design: `docs/tank/V10_DESIGN.md`. What was built, how it differs
from the design and what was measured: `docs/tank/V10_IMPLEMENTATION.md`.

| File | What it is |
|---|---|
| `agent.js` | the front end, used unchanged in training (Node) and deployment (QuickJS): observation → belief → options → network → commands; also the label mode that reads another strategy's packets as options |
| `spec.json`, `spec.py` | sizes declared by `agent.js`; the record layout shared with Python |
| `model.py` | the actor (same arithmetic as `agent.js`), its imitation likelihood, and the training-only critic |
| `state.py` | full simulator state for the critic; potential and place utility |
| `rollout.py` | matches on `tank.sim` with persistent JS contexts; worker pool; shadow seats that label a scripted strategy while it plays |
| `league.py` | tables: self, past snapshots, scripted anchors, farm, and (opt-in) sparring clones |
| `ppo.py`, `train.py` | advantages, update, run loop, checkpoints, resume, logs |
| `guard.py` | config validation, stage caps, what a run needs before it starts or resumes |
| `preflight.py` | the checks a `probe` or `main` run must pass on the training host; writes `preflight.json` |
| `fit.py`, `probe.py` | maximum-likelihood fit of the actor to labelled decisions; the Stage 1 capacity probe against sc45 |
| `clones.py` | sparring clones from official exports: manifest, lock, fit, check |
| `evaluate.py` | paired, seat-rotated place comparison with split guards; reads the Stage 1 learning gate |
| `export.py` | single-file export and its checks; never writes a runscript |
| `bench.py` | host benchmark (`bench.json`) |
| `splits.py`, `SPLIT_LOCK.json` | seed streams, anchors, held-out opponents |
| `config.smoke.json`, `config.probe.json`, `config.json` | stage `smoke`, `probe`, `main` |
| `tests/` | 72 tests |

## What stops a run that should not start

A config names its `stage`. `train.py` refuses, before it writes anything, when

- the config is invalid (`guard.check_config`): wrong seed stream for the stage, a match that is
  not the official 21 / 1200 / 3 outside smoke, a held-out opponent among the anchors, a sampled
  rule switch that official material has settled, a stage over its cap, a clone fitted with
  another `agent.js`;
- `SPLIT_LOCK.json` does not match the working tree;
- the stage is `probe` or `main` and the run directory has no `preflight.json` that passed on
  this host for exactly this config, `agent.js`, `spec.json`, engine and split lock;
- a run is resumed with another `agent.js` (never allowed), or with another config, engine,
  split lock or worker count without `--accept-change "reason"` (the reason is written into
  `run.json`).

`preflight.py` in turn fails when the engine files are not the ones `tank.sim.validate` stamped
(`tank/sim/VALIDATED.json`), when the four reference matches do not play out identically on
this host, when JavaScript and torch disagree on a log-probability, when an export differs
between Node and QuickJS or mishandles a malformed observation, when there is no CUDA device,
no full `bench.json` from this host, or a stage gate is missing or failed. The last three can
be waived with a recorded reason (`--waive environment=...`); the others cannot.

Stage `smoke` needs no preflight, plays smoke seeds only and stops at 400,000 decisions.

## Setup on the training host (one RTX 4080)

```
git fetch origin train/tank-v10 && git checkout train/tank-v10
python3 -m venv .venv && . .venv/bin/activate
pip install numpy quickjs==1.19.4
pip install torch --index-url https://download.pytorch.org/whl/cu124    # the CUDA build that matches the host's driver
node --version                                                           # 20 or newer
python3 -c "import torch; print(torch.__version__, torch.cuda.is_available(), torch.cuda.get_device_name(0))"
```

Optional, for the tests and the validation that read official files out of git history
(without it those tests are skipped and say so):

```
python3 -m tank.sim.validate --out /tmp/sim_validation --fetch     # about 5 minutes on 4 cores; no --stamp
```

## Checks (CPU, minutes)

```
python3 -m tank.sim.tests.run --out runs/sim_tests.json
python3 -m tank.sim.tests.run --suite tank/v10/tests --out runs/v10_tests.json
python3 -m tank.v10.splits --check
python3 -m tank.v10.train --config tank/v10/config.smoke.json --run runs/smoke
```

## Stage 0: benchmark

Nothing below has been run on the target host. No GPU figure in this repository is a measurement.

```
python3 -m tank.v10.bench --out runs/bench.json            # about 10 minutes, no training
```

It records rollout decisions per second for 1, 2, 4, … processes, where rollout time goes,
critic samples per second at minibatch 4,096 / 16,384 / 65,536 with and without mixed
precision, peak GPU memory, and one whole iteration split into rollout and learner. Then,
**before** any preflight (a preflight is bound to the config's hash):

1. set `rollout.workers` in `config.probe.json` and `config.json` to the process count with
   the best total rate (usually the number of physical cores minus one or two for the learner);
2. choose the largest critic for which `iteration.learner_share` is at most 0.5; if even the
   default (4 blocks × 32 channels) exceeds it, lower `critic.blocks`, or turn `ppo.amp` on if
   the benchmark shows it helps and the losses stay finite in a smoke run;
3. commit `bench.json` under `docs/tank/traces/` with the host description.

## Stage 1a: capacity gate (CPU only)

Can the 84k-parameter actor, through this front end, play like sc45 at all? The probe plays
sc45 on the simulator with the front end watching, fits the actor from random initialization
to sc45's decisions, and plays the fitted actor against sc45 on 200 dev seeds. Gate
`stage1_capacity`: fitted actor minus sc45, mean place, at most +0.15.

```
python3 -m tank.v10.probe --run runs/capacity --workers 12
```

The fitted weights are a diagnostic. They are never an initialisation of the learner.

The review VM's result is committed (`docs/tank/traces/v10_followup_2026-11-13/v10_capacity_probe.json`:
difference +0.056, one-sided upper bound +0.125, passed). A preflight accepts a gate file
measured with the same `agent.js` and engine files, so that file can be given to `--gate` as
it is; running the probe again on the training host is cheap and also exercises the host.

## Stage 1b: learning probe from random initialization (at most 5e7 decisions)

```
python3 -m tank.v10.preflight --config tank/v10/config.probe.json --run runs/probe1 \
    --bench runs/bench.json --gate runs/capacity/probe.json
python3 -m tank.v10.train --config tank/v10/config.probe.json --run runs/probe1
python3 -m tank.v10.evaluate --candidate v10:runs/probe1/weights/latest.bin:shield \
    --reference js:tank/baselines/controller.js --split dev --seeds 200 --pool controller \
    --workers 8 --gate stage1_learning --run runs/probe1 --out runs/probe1/gate_learning.json
```

Gate `stage1_learning`: mean place below 2.3 against three `controller` bots (2.5 is what an
equal player gets). A missed gate stops the line (`docs/tank/V10_DESIGN.md` section 9).

## Stage 2: main run (at most 2e9 decisions or 48 hours; resumable)

```
python3 -m tank.v10.preflight --config tank/v10/config.json --run runs/main1 \
    --bench runs/bench.json --gate runs/capacity/probe.json --gate runs/probe1/gate_learning.json
python3 -m tank.v10.train --config tank/v10/config.json --run runs/main1
python3 -m tank.v10.train --config tank/v10/config.json --run runs/main1 --resume

# checkpoint and loadout choice (validation), then one preregistered test block
python3 -m tank.v10.evaluate --candidate v10:runs/main1/weights/latest.bin:boost:argmax \
    --reference js:tank/scripted/candidates/sc45.js --split validation --allow-validation --seeds 1200 \
    --pool calibration --workers 8 --out runs/main1/val_boost.json
python3 -m tank.v10.evaluate ... --split test --prereg docs/tank/eval/<file>.json --block 0

# spread over the two rule switches no official material decides
python3 -m tank.v10.evaluate ... --variant pierce_mixed_corner=destructible --variant crate_tries=7

# export and its checks; the result is a file, not a submission
python3 -m tank.v10.export --weights runs/main1/weights/latest.bin --run runs/main1 \
    --loadout boost --out runs/main1/tank_v10_export.js
```

A player is `v10:<weights>[:loadout[:mode]]` or `js:<file>`. The mode is `sample` unless
`argmax` is given; `export.py` writes `argmax` unless `--mode sample` is given. Evaluate the
mode that will be exported.

`train.log` starts with the version and gets one line per 100 matches; `log.jsonl` has one
row per iteration (each iteration once, also after a resume); `run.json` records the stage,
config, hashes, host, the preflight that admitted the run, accepted changes and
`trained_decisions`.

## How long (estimates, labelled)

No stage has run on a GPU. `preflight.py` prints the estimate that counts: the decisions of the
stage divided by the rate `bench.json` measured on that host (`checks.bench.estimate`).

What is known is from the review VM (4 virtual CPUs, no GPU, `docs/tank/traces/v10_followup_2026-11-13/`):
rollouts with random weights run at 3,515 / 5,258 / 7,561 decisions per second on 1 / 2 / 4
processes (a quick sample of 0.51 / 0.67 / 1.0 s), and the capacity probe took 17.3 minutes on
3 processes (2.1 recording, 12.7 fitting on the CPU, 2.4 playing). Rollouts are CPU work, so the
following is arithmetic from those per-process rates, **not a measurement of the target**:
with 12 rollout processes at 1,900 to 3,500 decisions per second each, and if the GPU learner
keeps up (unmeasured), Stage 1b (5e7 decisions) would take roughly 20 to 37 minutes and Stage
2 (2e9 decisions) roughly 13 to 24 hours. The configs cap them at 6 and 48 hours. Trained
policies play longer matches than random ones, which changes matches per hour but not
decisions per second.

## Sparring clones (optional, opt-in)

A clone is the same actor fitted to the packets one player sent in official `training.jsonl`
exports. It is a league opponent only. The repository holds exports of this team's own seats
and none of another player, so there is nothing to clone a rival from yet; the pipeline has
been exercised on this team's own exports and on exports written by the simulator.

Before any export of another seat is fetched for this, read `docs/tank/official/SOURCE.json`
(`later_revision`): on 2026-11-13 the official page dropped the sentence that exports of any
seat may be used for opponent research, and the API reference describes another seat's export
as "a public projection without source or account identity". Whether to use such files is
Jacky's decision, and their format has not been seen here (`clones.parse` reads the player
from the metadata and would reject a file without one).

```
python3 -m tank.v10.clones manifest --dir exports/ --created-at created.json --out runs/clones/manifest.json
python3 -m tank.v10.clones lock --manifest runs/clones/manifest.json --name rival_a --agent-id <uuid> [--top1]
python3 -m tank.v10.clones fit --lock tank/v10/clones/rival_a.lock.json --dir exports/ --out runs/clones/rival_a
python3 -m tank.v10.clones check --clone runs/clones/rival_a
```

then `"clones": 0.1, "clone_dirs": ["runs/clones/rival_a"]` in the config's `league` (lower
another share by the same amount) and a new preflight. The player of an export is read from
its metadata, never from a file name; the split is by job and match; a lock is written once;
rows of the top-1 player need `--top1`, which requires a creation time after
2026-11-13T00:00:00Z for every job (`SPLIT_LOCK.json`, `top1_rows`). Exports carry no
creation time, so `--created-at` takes it from the platform's job list.

## Not here

- No trained weights, no GPU measurement, no platform timing, no submission.
- No clone of any rival (no rival export exists in the repository).
- Not built: larger clone networks on the GPU, turn-aware routes, the full exploit counters,
  a held-out v10 agent from an independent training seed, a distillation fallback. Each is
  listed with its reason in `docs/tank/V10_IMPLEMENTATION.md` section 6.
