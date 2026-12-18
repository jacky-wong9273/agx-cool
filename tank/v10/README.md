# tank/v10

The v10 training paradigm: a small policy trained from random initialization by league
self-play (PPO) on `tank/sim`, the simulator written from the official text. It uses no
code, weights or rewards of v5–v8 and nothing of `tank/scripted/engine/`.

**Current status (official MAIN version 13):** This tree trained the Stage 2 league actor (`2,000,107,094` decisions, job `144362`, exported as prior official MAIN version 12 `0330b221…`) and the Stage 3 official-trace advantage fine-tune (job `146788` on `docs/tank/traces/2026-12-01_08hkt/`, epoch 2, `2,000,194,298` total decisions) shipped in `tank/runscript.js` (official MAIN Tank **version 13**, 487,860 bytes, sha256 `3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04`, loadout `boost`, mode `argmax`, direct `act(o)` front end from `agent.js`; see `docs/tank/MODEL.md`, `docs/tank/REPORT.md`, and `docs/reproduction/README.md`). Intermediate `runs/` checkpoints (`.pt` / `.bin`) are gitignored and not stored in git; deployed weights are inlined in `tank/runscript.js`. Design: `docs/tank/V10_DESIGN.md`. Pre-training construction record: `docs/tank/V10_IMPLEMENTATION.md`.

## Submit

Submit from the `agx-cool` repository root. Slurm opens `runs/slurm/%x-%j.out` and `.err` in
the directory you submit from, before the script runs, so create that directory there:

```bash
mkdir -p runs/slurm && sbatch tank/v10/probe.sbatch
```

`probe.sbatch` is one job. It resolves `REPO_ROOT` (`SLURM_SUBMIT_DIR` under `sbatch`, or a
script-relative fallback), `cd`s to the repository root, and runs Stage 0 through the Stage 1
learning gate, in the order below, stopping when a command fails or a gate does not pass.
It does not start Stage 2.

When `runs/probe1/gate_learning.json` records a passing `stage1_learning` gate:

```bash
mkdir -p runs/slurm && sbatch tank/v10/train.sbatch
```

`train.sbatch` reads that gate, and the capacity gate, before preflight or training. A missing
file or a gate that did not pass ends the job there. Submitting it again resumes a Stage 2
checkpoint. The `#SBATCH` resource header keeps partition `batch`, while Conda activation
(`CONDA_SH` / `CONDA_ENV`, default `base`) and `REPO_ROOT` are parameterized
(`docs/TRAINING_SBATCH.md`). Run one of these two jobs at a time in a tree:
they share `runs/bench.json` and the gate files.

`probe.sbatch` asks for 4 CPUs and 10 hours (the Stage 1b cap is 6 hours of that
train process; the rest is bench, the capacity probe, preflight and the learning
evaluation). `train.sbatch` asks for 4 CPUs and 48 hours. Stage 2's `max_hours`
is 48 hours of this train process, recounted on every submit. `seconds` in
`ckpt.pt` is the total trained step time. This farm accepts `--cpus-per-task=4`.
A run that reaches the cap is resumed by submitting `train.sbatch` again; the
validation evaluate and the export then run once training has returned.
`EVAL=0 sbatch tank/v10/train.sbatch` skips those two.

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
| `bench.py`, `mem.py` | host benchmark (`bench.json`); which critic minibatch fits the free GPU memory |
| `job.py` | run-local `rollout.workers` from the bench's best rate, and the gate check a job exits on |
| `deps.sh`, `deps.py` | install numpy, quickjs 1.19.4, the cu124 torch wheel and Node 20+ into conda base when missing or wrong; all three sbatch files source `deps.sh` |
| `probe.sbatch` | Stage 0 through the Stage 1 learning gate, one Slurm job |
| `train.sbatch` | Stage 2, a second submit, after that gate has passed |
| `finetune.py`, `config.finetune.json`, `finetune.sbatch` | Stage 3 official-trace advantage (and historical NLL) fine-tune of the Stage 2 actor, 200-seed dev screen, schedule config, and 4-hour Slurm job |
| `official.py`, `official_fetch.py` | official MAIN `training.jsonl` corpus loader, outcome score-potential / place-utility reconstruction, and manual one-shot trace fetcher |
| `splits.py`, `SPLIT_LOCK.json` | seed streams, anchors, held-out opponents |
| `config.smoke.json`, `config.probe.json`, `config.json` | stage `smoke`, `probe`, `main` |
| `tests/` | 169 tests |

## What stops a run that should not start

A config names its `stage`. `train.py` refuses, before it writes anything, when

- the config is invalid (`guard.check_config`): wrong seed stream for the stage, a match that is
  not the official 21 / 1200 / 3 outside smoke, a held-out opponent among the anchors, a sampled
  rule switch that official material has settled, a stage over its cap, a clone fitted with
  another `agent.js`;
- `SPLIT_LOCK.json` does not match the working tree (the message names each file and both hashes);
- the stage is `probe` or `main` and the run directory has no `preflight.json` that passed on
  this host for exactly this config, `agent.js`, `spec.json`, engine and split lock;
- a run is resumed with another `agent.js` (never allowed), or with another config, engine,
  split lock or worker count without `--accept-change "reason"` (the reason is written into
  `run.json`).

On CUDA it also refuses before the first training step when another process already holds most of
the GPU, or when the configured minibatch does not fit in the free memory with headroom. The message
for a busy card includes the `nvidia-smi` text. A step that then runs out of memory frees the cache
and stops the run.

`preflight.py` in turn fails when the engine files are not the ones `tank.sim.validate` stamped
(`tank/sim/VALIDATED.json`), when the four reference matches do not play out identically on
this host, when JavaScript and torch disagree on a log-probability, when an export differs
between Node and QuickJS or mishandles a malformed observation, when there is no CUDA device,
no full `bench.json` from equivalent RTX 4080 SUPER hardware (same GPU memory and CPU count;
different GPU hardware is refused), or a stage gate is missing or failed. The last three can
be waived with a recorded reason (`--waive environment=...`); the others cannot.

Stage `smoke` needs no preflight, plays smoke seeds only and stops at 400,000 decisions.

## What the job activates

Each sbatch file (`probe.sbatch`, `train.sbatch`, `finetune.sbatch`) optionally initializes Conda (sourcing `CONDA_SH` if set, or `conda shell.bash hook` when `conda` is on `PATH`), activates `${CONDA_ENV:-base}`, resolves `REPO_ROOT` (`SLURM_SUBMIT_DIR` under `sbatch`, or a script-relative fallback) and `cd`s to the repository root, and then sources `. tank/v10/deps.sh` (after pre-install gate or weights checks in `train.sbatch` and `finetune.sbatch`):

```bash
if [[ -n "${CONDA_SH:-}" ]]; then
  . "$CONDA_SH"
elif command -v conda >/dev/null 2>&1; then
  eval "$(conda shell.bash hook)"
fi
if command -v conda >/dev/null 2>&1; then
  conda activate "${CONDA_ENV:-base}"
fi
REPO_ROOT="${REPO_ROOT:-${SLURM_SUBMIT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)}}"
cd "$REPO_ROOT"
```

`deps.sh` checks that active environment and installs only what is missing or the wrong build:

- numpy >= 1.26 and < 3
- `quickjs==1.19.4`
- torch from the cu124 wheel index `https://download.pytorch.org/whl/cu124`, when torch is missing, older than 2.3, or not a CUDA build
- Node 20.20.2 (linux-x86_64) under `$HOME/.local/share/agx-tank-v10`, when `node` is missing or older than 20

A new interpreter then imports torch, numpy and quickjs, checks that CUDA is available, and the shell reads `node --version`. The job stops before bench, probe or train when CUDA torch still cannot be imported after that install. A CUDA build that is new enough and has no visible device is left in place, and that same re-check stops the job. `tank/v10/requirements.txt` is the CPU list for tests and smoke runs. The shipped `config.probe.json` and `config.json` stay as they are.

## Checks (CPU, minutes)

These are local checks. They are separate from the GPU submit above.

```bash
python3 -m tank.sim.tests.run --out runs/sim_tests.json
python3 -m tank.sim.tests.run --suite tank/v10/tests --out runs/v10_tests.json
python3 -m tank.v10.splits --check
python3 -m tank.v10.train --config tank/v10/config.smoke.json --run runs/smoke
```

Optional, for the tests and the validation that read official files out of git history
(without it those tests are skipped and say so):

```bash
python3 -m tank.sim.validate --out /tmp/sim_validation --fetch
```

## What `probe.sbatch` runs

The commands in this section are the body of that job, in order.
Paths default to the ones shown; `BENCH`, `CAPACITY` and `PROBE` override them (`CPUS` defaults to `${SLURM_CPUS_PER_TASK:-4}`).

Before those steps the job sources `tank/v10/deps.sh`. That is the install and the re-check: numpy, `quickjs==1.19.4`, the cu124 torch wheel, and Node 20 or newer, each only when it is missing or wrong. The bench starts after that check passes.

1. Stage 0 bench, about 10 minutes, no training. It records rollout decisions per second for
   1, 2, 4, … processes up to the CPUs visible on the host, where rollout time goes, critic
   samples per second, peak GPU memory, and one iteration split into rollout and learner.
   A critic minibatch that does not fit in the free GPU memory with headroom is recorded
   `ran: false` and is not given a samples per second. On an empty 16 GiB 4080 the shipped
   critic is measured at 4,096 and 16,384 rows; 65,536 rows is skipped. The model and the
   caching allocator are released after each size. The training minibatch stays 16,384.

```bash
python3 -m tank.v10.bench --out runs/bench.json
```

2. `rollout.workers` becomes the process count with the best `decisions_per_s` among counts
   the job's 4 CPUs can run (an equal rate takes the smaller count). The bench may record
   higher counts when the host reports them; the count written here stays within
   `SLURM_CPUS_PER_TASK`. The result is a
   run-local copy, `runs/probe1/config.json`, plus `runs/probe1/workers.json` (the row, and
   `learner_share` when the bench has it). The shipped critic is copied as it is. A preflight
   is bound to the config it was given, so this copy is the config that preflight and train
   both load. A probe run that already has `ckpt.pt` keeps its copy.

```bash
python3 -m tank.v10.job apply-workers --bench runs/bench.json \
    --config tank/v10/config.probe.json --out runs/probe1/config.json --cpus 4
```

3. Stage 1a on this host. The probe plays sc45 with the front end watching, fits the actor
   from random initialization, and plays the fitted actor against sc45 on 200 dev seeds.
   Gate `stage1_capacity`: fitted actor minus sc45, mean place, at most +0.15. The fitted
   weights are a diagnostic and are never an initialisation of the learner. The review VM's
   file `docs/tank/traces/v10_followup_2026-11-13/v10_capacity_probe.json` (difference +0.056,
   upper bound +0.125, passed) is that VM's measurement. This job runs the probe here and
   passes `runs/capacity/probe.json` to preflight. A gate that did not pass stops the job
   before preflight and before training.

```bash
python3 -m tank.v10.probe --run runs/capacity --workers "$WORKERS"
python3 -m tank.v10.job require-gate --file runs/capacity/probe.json --name stage1_capacity
```

4. Preflight of the run-local probe config with that bench and that gate.

```bash
python3 -m tank.v10.preflight --config runs/probe1/config.json --run runs/probe1 \
    --bench runs/bench.json --gate runs/capacity/probe.json
```

5. Stage 1b, the learning probe from random initialization. `config.probe.json` caps it at
   5e7 decisions and 6 hours. When `runs/probe1/ckpt.pt` is already there, the same command
   is `--resume`.

```bash
python3 -m tank.v10.train --config runs/probe1/config.json --run runs/probe1
```

6. Stage 1 learning evaluate. The gate file is written either way. Gate `stage1_learning`:
   mean place below 2.3 against three `controller` bots (2.5 is what an equal player gets).
   A miss stops the job (`docs/tank/V10_DESIGN.md` section 9). Submitting `probe.sbatch`
   again rewrites the bench, the capacity gate and this learning gate.

```bash
python3 -m tank.v10.evaluate --candidate v10:runs/probe1/weights/latest.bin:shield \
    --reference js:tank/baselines/controller.js --split dev --seeds 200 --pool controller \
    --workers "$WORKERS" --gate stage1_learning --run runs/probe1 \
    --out runs/probe1/gate_learning.json
python3 -m tank.v10.job require-gate --file runs/probe1/gate_learning.json --name stage1_learning
```

## What `train.sbatch` runs

The commands in this section are the body of that job. Stage 2 starts only when both gate
files are present and passed, and `runs/bench.json` is present. The learning-gate check is
the first Python command in the script. `tank/v10/deps.sh` runs after those two gate checks
and the bench-file check, and before `apply-workers`. The install starts once both gates
are present and passed.

```bash
python3 -m tank.v10.job require-gate --file runs/probe1/gate_learning.json --name stage1_learning
python3 -m tank.v10.job require-gate --file runs/capacity/probe.json --name stage1_capacity
python3 -m tank.v10.job apply-workers --bench runs/bench.json \
    --config tank/v10/config.json --out runs/main1/config.json --cpus 4
python3 -m tank.v10.preflight --config runs/main1/config.json --run runs/main1 \
    --bench runs/bench.json --gate runs/capacity/probe.json --gate runs/probe1/gate_learning.json
python3 -m tank.v10.train --config runs/main1/config.json --run runs/main1
```

`config.json` caps the run at 2e9 decisions or 48 hours of this train process.
A later submit with a checkpoint passes `--resume` and keeps that run's
`config.json`. The checkpoint's `seconds` stay the total trained time.
Preflight accepts `runs/bench.json`
from another node when both are an RTX 4080 SUPER with the same GPU memory and the same
CPU count, and refuses a bench from different GPU hardware. The checkpoint already in the
run directory is left where it is. Resume loads it with `map_location` on the training
device and copies the CPU RNG bytes to a contiguous CPU byte tensor before restoring
them. The file is not rewritten. `BENCH`, `CAPACITY`, `PROBE` and `MAIN` override the paths.

With `EVAL=1` (the default) the job then does the validation reading and the export. The
export is a file under the run directory. A test-split reading needs its own preregistration
and is left for that file; this job does not write one.

```bash
python3 -m tank.v10.evaluate --candidate v10:runs/main1/weights/latest.bin:boost:argmax \
    --reference js:tank/scripted/candidates/sc45.js --split validation --allow-validation \
    --seeds 1200 --pool calibration --workers "$WORKERS" --out runs/main1/val_boost.json
python3 -m tank.v10.export --weights runs/main1/weights/latest.bin --run runs/main1 \
    --loadout boost --out runs/main1/tank_v10_export.js
```

A player is `v10:<weights>[:loadout[:mode]]` or `js:<file>`. The mode is `sample` unless
`argmax` is given; `export.py` writes `argmax` unless `--mode sample` is given. The validation
command above is the mode the export writes.

`train.log` starts with the version and gets one line per 100 matches; `log.jsonl` has one
row per iteration (each iteration once, also after a resume); `run.json` records the stage,
config, hashes, host, the preflight that admitted the run, accepted changes,
`trained_decisions` and `train_seconds` (the total trained step time). The trainer's
exit summary also has `job_wall_s`, the elapsed time of that process.

## How long (estimates, labelled)

Stage 2 ran on the farm across resumed 48-hour Slurm submissions (`docs/tank/traces/v10_job_wall_2026-11-23/`) and completed `2,000,107,094` decisions at iteration `7340` in job `144362` (exported as prior official MAIN version 12 `0330b221…`, then fine-tuned in job `146788` to official MAIN version 13 `3f7fbae5…`; `docs/tank/REPORT.md`).
The review-VM rates below are kept as the original pre-farm sizing estimates. `probe.sbatch` asks Slurm for 10 hours and
`train.sbatch` for 48. Inside those walls the configs stop Stage 1b at 6 hours of that
train process and Stage 2 at 48 hours of that train process. A resumed checkpoint's
`seconds` stay the total trained time. The cap reads this process's elapsed time.
Those caps stay 6 hours and 48 hours. `preflight.py` prints the estimate that counts: the decisions of
the stage divided by the rate `bench.json` measured on equivalent RTX 4080 SUPER hardware (`checks.bench.estimate`).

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

## Official-trace fine-tune

A small update of the finished league actor on our own official MAIN `training.jsonl` exports. It is not a new league and it does not call `fit`. On 2 Dec 2026, Slurm job `146788` ran the third (advantage) fly (`runs/finetune_official_2026-12-01_adv/`) on the 231 official MAIN v12 matches in `docs/tank/traces/2026-12-01_08hkt`, stopped on `holdout_plateau` at epoch 3, selected epoch 2 on the 200-dev-seed screen, and produced the export tipped as current live official MAIN **version 13** (`tank/runscript.js`, sha256 `3f7fbae5…`; receipt `docs/tank/traces/2026-12-02_v10_finetune_main_tip/`). The fly commands, the weights hash, and the Slurm script are in `docs/tank/FLY_v10_official_finetune.md`.

Submit from the `agx-cool` repository root:

```bash
mkdir -p runs/slurm && sbatch tank/v10/finetune.sbatch
```

The default checkpoint is `runs/main1/weights/latest.bin` (pinned by default to original Stage 2 job `144362` sha256 `a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4`, which is not in git; for from-scratch reproduction with newly trained Stage 2 weights, pass `EXPECT=<new_sha256>` or `EXPECT=any` to `finetune.sbatch`, or `--weights-sha256` to `tank.v10.finetune`, noting that `2026-12-01_08hkt` traces were played by the original v12 `0330b221…` actor). The train set is `docs/tank/traces/2026-12-01_08hkt` (prior live MAIN version 12). The default output is the third fly, `runs/finetune_official_2026-12-01_adv/`. The first fly (`runs/finetune_official_2026-12-01/`) and the warm fly (`runs/finetune_official_2026-12-01_warm/`) stay where they are, and a directory that already holds a fine-tune is refused. Loadout is boost and the export mode is argmax. Seat bars stay 5.0s / 50.0 ms / 1.0s.

`objective` `advantage` is the league's reward on the official outcomes:

- the score potential Phi, rebuilt from every seat's points in the observation `board`, and the place utility u at the end;
- A from `ppo.gae` with Phi as the critic and lambda 0.98;
- the league's clipped surrogate against the frozen league actor, on every said decision including place 4.

`objective` `nll` is the place-weighted likelihood of the first two flies.

The `update` block of `config.finetune.json`:

- a linear warmup over `warmup_epochs` from a fresh Adam, then a cosine from `lr` (under 3e-4) down to `lr_end`;
- full `minibatch` batches only;
- KL to the frozen league actor in the loss. Its coefficient starts at `kl_coef` and follows a proportional controller toward `kl_target` (`kl_adapt`), never below `kl_coef` and at most `kl_coef_max`;
- a step past `kl_stop × kl_target` is undone, and the rest of the schedule is divided by `kl_backoff`. The overshoot after `kl_backoffs` cuts ends the run.

An epoch is a candidate only with a positive held-out surrogate gain and no `holdout_nll_rise` blow-up. `holdout_patience` stops after that many epochs without a better gain. The `screen` block plays up to `max_candidates` candidates against the league weights on dev seeds (`screen_rows.jsonl`, resumable with `--screen-only`). `weights/latest.bin` is written only when the lowest paired delta is below `max_delta` (0); otherwise the verdict is `keep_league` and nothing is exported.

Holdout NLL, agreement and KL are diagnostics. The tip bar is 1200 validation seeds against the league weights with `ub` < 0, which `finetune.json` `confirm` spells out.

`python3 -m tank.v10.finetune --signal` prints the reward signal of a trace directory without weights. The reviews of the first two flies and the third-fly design are in `docs/tank/V10_FINETUNE_REVIEW.md`. The self-play assessment is `docs/tank/V10_SELFPLAY_FEASIBILITY.md`.

`evaluate.py` with `--out` appends every finished seed to `<out>.rows.jsonl` and resumes from it. It restarts a dead Node host and replays the match, and it replaces every host after `--recycle` (400) matches. `--merge` pools disjoint chunk reports into the single-run estimator (`docs/tank/EVALUATION.md` section 11).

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

These steps sit outside `probe.sbatch` and `train.sbatch`.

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

- Intermediate `runs/` checkpoints (`runs/main1/weights/latest.bin`, `ckpt.pt`, `runs/finetune_official_2026-12-01_adv/`) and `runs/bench.json` are gitignored and not committed in git; the deployed version-13 weights are inlined in `tank/runscript.js` (and its receipt copy in `docs/tank/traces/2026-12-02_v10_finetune_main_tip/tank_v10_finetune_export.js`). The training and export scripts themselves never post or overwrite `tank/runscript.js`.
- The 2026-11-23 job-wall change submitted no Slurm job and did not read or rewrite `runs/main1`.
- No clone of any rival (no rival export exists in the repository).
- Not built: larger clone networks on the GPU, turn-aware routes, the full exploit counters,
  a held-out v10 agent from an independent training seed, a distillation fallback. Each is
  listed with its reason in `docs/tank/V10_IMPLEMENTATION.md` section 6.
