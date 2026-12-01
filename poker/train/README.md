# poker.train

League self-play PPO trainer for the `poker.sim` cash table
(`poker-4-cash` / `rsi-poker-4.1`), sized for a 24-hour run on one RTX 4080
16 GB. The design, its budget math, and what was left out are in
[`docs/poker/DESIGN_cash_nn_trainer.md`](../../docs/poker/DESIGN_cash_nn_trainer.md).

Nothing here reads, edits, exports to, or tips `poker/runscript.js`.

## Setup

Python 3.10+. Install a CUDA build of PyTorch that matches the driver, then:

```bash
pip install -r poker/train/requirements.txt
```

## The 24-hour run (one RTX 4080)

```bash
bash poker/train/run_24h_4080.sh runs/cash24
```

which is

```bash
python3 -m poker.train.train --preset full24h --run-dir runs/cash24 --device cuda
```

The script resumes from `runs/cash24/latest.pt` if a run is already there.
The 24 hours are total wall clock across restarts: 23.5 h of training, then
`final.pt` and a 30-minute final evaluation. Useful overrides: `--actors`
(default: CPU threads − 2), `--minibatch` (default 16384; the startup GPU probe
aborts above 14.5 GB), `--budget-hours`.

Progress is printed every minute and logged to:

| File | Contents |
| --- | --- |
| `train.jsonl` | banner, then one line per PPO update (losses, KL, clip fraction, explained variance, rates, GPU peak) |
| `hands.jsonl` | banner, then one learner-seat summary per 1000 hands per actor |
| `eval.jsonl` | duplicate evaluations of hourly snapshots and of `final.pt` |
| `latest.pt`, `final.pt`, `best.pt`, `snapshots/sNNN.pt` | checkpoints (`final.pt` is the run's output) |
| `final_report.json` | summary and final evaluation |

## Evaluate a checkpoint

```bash
python3 -m poker.train.evaluate --checkpoint runs/cash24/final.pt --decks 2000 \
    --snapshot s000=runs/cash24/snapshots/s000.pt
```

## Smoke run and tests (CPU is fine)

```bash
python3 -m poker.train.train --preset smoke --run-dir /tmp/poker-smoke   # about 3 minutes
python3 -m unittest poker.train.test_features poker.train.test_components  # seconds
python3 -m unittest poker.train.test_trainer                              # about 3 minutes
```

## Layout

| Module | Role |
| --- | --- |
| `config.py` | `TrainConfig`, `full24h` and `smoke` presets |
| `train.py` | learner process: actors, league, PPO updates, checkpoints, evaluation requests |
| `selfplay.py` | actor: batched tables, policy bank, episodes, hand logs |
| `features.py` | leak-free observation encoder |
| `equity.py`, `fasteval.py`, `data/preflop_equity.json` | hand strength from own cards and board only |
| `actions.py` | discrete action set ↔ legal `poker.sim` actions |
| `model.py` | policy-value network |
| `rewards.py` | chip rewards with public all-in EV adjustment |
| `ppo.py` | GAE, dual-clip PPO, magnet KL, GPU memory probe |
| `bots.py` | scripted league and evaluation opponents |
| `evaluate.py` | duplicate evaluation panels and CLI |
| `checkpoint.py` | atomic save and safe load |
