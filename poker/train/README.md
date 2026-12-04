# poker.train

League self-play PPO trainer for the `poker.sim` cash table
(`poker-4-cash` / `rsi-poker-4.1`), sized for a 24-hour run on one RTX 4080
16 GB. The design, its budget math, and what was left out are in
[`docs/poker/DESIGN_cash_nn_trainer.md`](../../docs/poker/DESIGN_cash_nn_trainer.md).

Nothing here reads, edits, or tips `poker/runscript.js`. A checkpoint can be
exported to a separate, new AGX `act(view)` file (below); the exporter refuses
to write `runscript.js`, and an exported file is not a tip.

## Setup

On the 4080 node the job uses the existing conda `base` environment, the same
one tank training uses. That environment needs Python 3.10+ and a CUDA build
of PyTorch (`poker/train/requirements.txt` is the dependency list). Do not
create a separate environment for this job.

## The 24-hour run on the 4080 node

The checkout on that node is `~/poker`, the repo root. From there:

```bash
cd ~/poker && mkdir -p runs/slurm && sbatch poker/train/train_24h_4080.sbatch
```

`mkdir -p runs/slurm` has to happen before `sbatch`. Slurm creates
`runs/slurm/poker-cash-nn-24h-<jobid>.out` and `.err` in the directory you
submit from, before the script changes directory.

`poker/train/train_24h_4080.sbatch` is the locked site format: partition
`batch`, one GPU, and

```bash
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base
```

It then runs `bash poker/train/run_24h_4080.sh runs/cash24`.

Two numbers differ from the tank pilot, and both are safe to edit:

- `--cpus-per-task=16`. Self-play is the bottleneck: one actor process per
  CPU, with two CPUs kept for the learner thread and the evaluation process.
  Sixteen CPUs means 14 actors, the 16-thread row in the design (about 500M
  hands in 23.5 h). The tank pilot's 4 CPUs would leave 2 actors. The trainer
  reads `SLURM_CPUS_PER_TASK` and resizes, and it does not use the whole
  machine's CPU count. Lower this number if the queue rejects 16.
- `--time=26:00:00`. The trainer stops itself after 24 hours of its own clock:
  23.5 h of training, then the final evaluation, which it abandons after 60
  minutes. The extra two hours are startup slack so Slurm does not kill the
  job first.

There is no memory request, matching the working tank script, so the
partition default applies. A full-size actor peaked near 0.7 GB on the dev
VM; 14 of them plus the learner is on the order of 12 GB of host RAM.

Submitting the same command again resumes from `runs/cash24/latest.pt`. The
24 hours are total wall clock across restarts. If
`runs/cash24/final_report.json` is already there, the script exits 0 and does
not train again.

The run directory is `runs/cash24/`:

```bash
python3 -m poker.train.train --preset full24h --run-dir runs/cash24 --device cuda
```

with `--resume` once `latest.pt` exists. Without Slurm, the same job is
`bash poker/train/run_24h_4080.sh runs/cash24`. Other overrides: `--minibatch`
(default 16384; the startup GPU probe aborts above 14.5 GB), `--budget-hours`.

Progress is printed every minute and logged to:

| File | Contents |
| --- | --- |
| `train.jsonl` | banner, then one line per PPO update (losses, KL, clip fraction, explained variance, rates, GPU peak) |
| `hands.jsonl` | banner, then one learner-seat summary per 1000 hands per actor |
| `eval.jsonl` | duplicate evaluations of hourly snapshots and of `final.pt` |
| `latest.pt`, `final.pt`, `best.pt`, `snapshots/sNNN.pt` | checkpoints (`final.pt` is the run's output) |
| `final_report.json` | summary and final evaluation |

## The cash-rnn run (`rnn-distill`)

The second paradigm, `docs/poker/DESIGN_cash_rnn_distill.md`, trains a small
recurrent student on the published observation at 50/100 and distills it
from the full24h `best.pt` (s011; the trainer checks its weights sha256
`729309bd…`). With that file at `runs/cash24/best.pt` on the 4080 node:

```bash
cd ~/poker && mkdir -p runs/slurm && sbatch poker/train/train_rnn_4080.sbatch
```

That sbatch uses the tank resource line (4 CPUs, 2 actors) and runs
`poker/train/run_rnn_4080.sh`, which resumes `runs/cashrnn` or starts

```bash
python3 -m poker.train.train --preset rnn-distill --device cuda --seats 6 \
    --teacher runs/cash24/best.pt --run-dir runs/cashrnn
```

`--dry-run` prints the plan and writes nothing. Export with
`python3 -m poker.train.export_rnn --ckpt runs/cashrnn/best.pt --out export/cashrnn_best.js`.
It runs the same Node parity check and admitted-v10 gate as `export_js`,
plus the tighter margins of the design's section 8.
`--random-weights SEED` in place of `--ckpt` is a size and timing smoke,
never a posting candidate. `rnn-smoke` is the CPU-sized shape of the preset.

## Fine-tune on official traces (`rnn-trace-ft`)

`docs/poker/DESIGN_cash_rnn_trace_ft.md` fine-tunes a cash-rnn checkpoint
(by default only the live v12 weights, `runs/cashrnn/best.pt`, sha256
`631283ea…`) offline on collected official MAIN matches. The official
corpus folders (`manifest.json`, `jobs/`, `training/`, `replay/`) go under
`~/poker-official-traces/` on the 4080 node. Then:

```bash
cd ~/poker && mkdir -p runs/slurm && sbatch poker/train/train_trace_ft_4080.sbatch
```

It runs `run_trace_ft_4080.sh`:

```bash
python3 -m poker.train.trace_ft build --traces ~/poker-official-traces --init runs/cashrnn/best.pt \
    --out runs/trace_ft/data --require-manifest --workers 4
python3 -m poker.train.trace_ft train --data runs/trace_ft/data --init runs/cashrnn/best.pt \
    --out runs/trace_ft/run --device cuda
```

Only our own decisions from matches whose behavior policy is identified
train the policy. v11-era corpora give tendency tables only, so `train`
stops with "no usable own decisions" until a corpus with v12 matches
exists. Export `runs/trace_ft/run/best.pt` with `export_rnn` as above.
`python3 -m poker.train.trace_ft fixture --out /tmp/trace_ft_fixture` writes
synthetic official-format files and prints a CPU dry run. Those files are
not official data, and everything built from them says so.

## Evaluate a checkpoint

```bash
python3 -m poker.train.evaluate --checkpoint runs/cash24/final.pt --decks 2000 \
    --snapshot s000=runs/cash24/snapshots/s000.pt
```

## Export a checkpoint to an AGX `act(view)` JS file

From the repo root, with Node.js 18+ on `PATH`:

```bash
python -m poker.train.export_js --ckpt runs/cash24/final.pt --out export/cash24_final.js
```

(`python3` on the Linux nodes.) `--ckpt` also takes `runs/cash24/best.pt`,
`runs/cash24/latest.pt`, or `runs/cash24/snapshots/sNNN.pt`. A snapshot holds
only weights, so its configuration is read from `runs/cash24/config.json`;
for a snapshot copied out of its run directory, pass
`--config runs/cash24/config.json` (or that run's `final.pt`). Without
`--out`, the file is `export/<run>_<name>.js` (for example
`export/cash24_s012.js`). `export/` is git-ignored.

The output is one standalone script: the `features.py` encoder, the
`actions.py` action set, the CRN strength features, and the policy path of
`PolicyValueNet`, ported to plain JavaScript (`export_runtime.js`), with the
weights inlined. It defines `act(view)` the same way the live
`poker/runscript.js` does and reads only the view fields the Python encoder
reads. A thrown error or a non-finite logit returns a passive legal action.

Before writing anything, the exporter runs the new file in Node and the
checkpoint in PyTorch on the same 1000 `poker.sim` decisions (4, 5, and 6
seats, all streets, histories longer than 32 actions). It writes the file only
if all of these hold:

- the float16 network inputs are identical;
- legal logits and probabilities match the same module evaluated in float64
  within 1e-9;
- legal logits match the float32 module, as self-play runs it, within 1e-4
  (relative, floor 1), and probabilities within 1e-4;
- greedy and sampled choices (same uniform draw) and their decoded actions
  agree, and every action is legal.

Otherwise it prints the failures and exits non-zero. The same checkpoint and
flags always produce the same bytes.

| Flag | Default | Meaning |
| --- | --- | --- |
| `--policy` | `sample` | `sample` draws from the masked softmax with `Math.random()` (what self-play and `evaluate.py` play); `greedy` plays the argmax |
| `--weights` | `auto` | `auto` tries float32, then float16, then int8 (one float32 scale per output row) for the large Linear matrices, keeping those whose file is no larger than admitted poker v10 (int8 alone if none is), and writes the first that passes the QuickJS gate; or force `f32`, `f16`, `int8` |
| `--check N` | `1000` | decisions in the Node check; `0` skips it and needs no Node (not recommended) |
| `--report PATH` | none | also write the summary and check report as JSON |
| `--force` | off | replace an existing `--out` file (never `runscript.js`) |
| `--allow-oversize` | off | allow a file above 4096 KiB |
| `--skip-init-check` | off | write without the QuickJS gate below (not for a file meant for posting) |

The full24h network (2.55 M parameters) fits the 4096 KiB source cap only as
int8, about 3.3 MiB, and the QuickJS gate below rejects it.
For a float16 or int8 export, the check also prints how far the stored
weights move the policy from the checkpoint's float32 weights (logit and
probability gaps, total variation, greedy agreement). Read that line before
using the file. For int8 it was a mean total variation of 0.017 and 97.5%
greedy agreement on an untrained random full24h model, and 0.0008 and 99.9%
on a trained `smoke` run. The 24-hour run's numbers will differ.

rsi-poker-4.1 initializes the script in QuickJS 1.19.4 with a 2 second limit,
then allows 0.2 seconds per `act` and 20 seconds of CPU per seat (also
recorded in `poker/v8/README.md`). A time interrupt is not a catchable
exception, neither in init nor inside `act`'s `try`. The Node parity check
runs neither, so the exporter also runs a QuickJS gate, which needs
`pip install quickjs==1.19.4` (in `requirements.txt`). It runs the candidate
in that package interleaved with `export_admitted_v10.js`, a byte copy of
MAIN poker version 10 (sha256 `9fb1d1cd…`), the largest and slowest-loading
poker file official admission has passed. It writes the file only if the
candidate is no larger than v10 (1,184,992 bytes), its weights load, and
its median load CPU, its slowest `act` over three fixed views, and its mean
`act` over 100 fixed `poker.sim` views are each within 1.05 times v10's (the
spread of v10 timed against itself), with every action legal. It also
prints, for both files, mean `act` times 270 decisions (v10's official jobs)
against the 20 s seat budget, and whether six contexts loading at once in one
process all finish under `set_time_limit(2 / 3.2)`. Those two do not gate.
All of these are timings on the exporting machine, not on agx.cool, and
passing means "no heavier than a file admission passed", not "admission will
pass it".

Three posted full24h files failed admission `init_failed` at run 0, seed 0,
step 0: `cash24_best.js` (`730b8586…`), `cash24_best_fast.js` (`c25b7c72…`),
and the base85 `cash24_best_v2.js` (`71cb483c…`). The last passed the
exporter's earlier gate, a CPU ratio against the `c25b7c72…` loader. None of
them hit a published cap: they are under 4 MiB and load in a 16 MiB heap. Each
spends 3.4–11.4 times v10's load CPU and 6–8 times its `act` CPU, so no
loader change fits them. The cut that does is in section 17 of
`docs/poker/DESIGN_cash_nn_trainer.md`: trunk width 128, 2 blocks, a 1-layer
16-wide history transformer, 167,354 parameters. Section 14 has the
diagnosis and the numbers.

## Smoke run and tests (CPU is fine)

```bash
python3 -m poker.train.train --preset smoke --run-dir /tmp/poker-smoke   # about 3 minutes
python3 -m unittest poker.train.test_features poker.train.test_components  # seconds
python3 -m unittest poker.train.test_export                               # about 45 seconds; needs node and quickjs
python3 -m unittest poker.train.test_rnn                                  # about 7 seconds; needs node
python3 -m unittest poker.train.test_traces                               # about 10 seconds
python3 -m unittest poker.train.test_trainer                              # about 3 minutes
```

`test_export` builds small synthetic checkpoints in a temporary directory, plus
one with the full24h shape. It needs no trained weights.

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
| `export_js.py` | checkpoint → standalone AGX `act(view)` JS file, with the Node-vs-PyTorch check |
| `export_runtime.js` | the JS encoder, strength features, network, and policy that `export_js.py` fills with weights |
| `train_24h_4080.sbatch` | Slurm submission for the 24-hour job on the 4080 node |
| `run_24h_4080.sh` | what that sbatch runs: resume, or start `full24h` |
| `official.py`, `data/rsi-poker-4.1.*.schema.json` | cash-rnn: published observation from `poker.sim` views, seating phases, `recent`, the guide's schemas |
| `features_rnn.py`, `model_rnn.py` | cash-rnn encoder (version 2) and recurrent policy-value network |
| `selfplay_rnn.py` | cash-rnn actor: 6-max phase tables, street rewards, teacher phases |
| `export_rnn.py`, `export_runtime_rnn.js` | cash-rnn checkpoint → AGX `act(view)` JS, parity check, v10 gate, margins |
| `train_rnn_4080.sbatch`, `run_rnn_4080.sh` | the 24-hour `rnn-distill` job on the 4080 node |
| `test_rnn.py` | cash-rnn tests |
| `traces.py` | official trace loader: attribution, integrity, replay re-simulation, own-view parity, leak guard |
| `trace_data.py` | trace fine-tune dataset: labels, street rewards, behavior identification, tendency tables |
| `trace_ft.py` | `build` / `train` / `fixture` entrypoint for `rnn-trace-ft` |
| `trace_fixture.py` | synthetic official-format matches for tests and the dry run (not official data) |
| `train_trace_ft_4080.sbatch`, `run_trace_ft_4080.sh` | the trace fine-tune job on the 4080 node |
| `test_traces.py` | trace fine-tune tests |
