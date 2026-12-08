# tank/v10

The v10 training paradigm: a small policy trained from random initialization by league
self-play (PPO) on `tank/sim`, the simulator written from the official text. It uses no
code, weights or rewards of v5–v8 and nothing of `tank/scripted/engine/`.

**State: untrained.** No v10 weights exist in this repository. Nothing here was submitted.
No GPU has run this code. Design: `docs/tank/V10_DESIGN.md`. What was built, how it differs
from the design and what was measured: `docs/tank/V10_IMPLEMENTATION.md`.

## Submit

On the GPU node the repo root is `~/tank`. Slurm opens `runs/slurm/%x-%j.out` and `.err` in
the directory you submit from, before the script `cd`s, so create that directory there:

```bash
git fetch origin train/tank-v10 && git checkout train/tank-v10
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/probe.sbatch
```

`probe.sbatch` is one job. It `cd`s to `$HOME/tank` and runs Stage 0 through the Stage 1
learning gate, in the order below, and stops when a command fails or a gate does not pass.
It does not start Stage 2.

When `runs/probe1/gate_learning.json` records a passing `stage1_learning` gate:

```bash
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/train.sbatch
```

`train.sbatch` reads that gate, and the capacity gate, before preflight or training. A missing
file or a gate that did not pass ends the job there. Submitting it again resumes a Stage 2
checkpoint. The header, the partition `batch`, and the two conda lines are the locked
gpu2gate1 form (`docs/TRAINING_SBATCH.md`). Run one of these two jobs at a time in a tree:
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
| `model.py` | the actor (same arithmetic as `agent.js`, including sampling-temperature scaling and exact marginalized command-equivalence likelihood), the training-only 4-seat `Critic`, and the observation-only `TraceCritic` residual head |
| `state.py` | full simulator state for the critic; potential and place utility |
| `rollout.py` | matches on `tank.sim` with persistent JS contexts; worker pool; shadow seats that label a scripted strategy while it plays |
| `league.py` | tables: self, past snapshots, scripted anchors, farm, a frozen copy of the start, and (opt-in) sparring clones; optional `learner_loadouts`, `past_loadouts` and `anchor_weights` distributions |
| `ppo.py`, `train.py` | advantages, update (with optional `actor_warmup_iterations` linear LR ramp and post-step `undo_kl_breach` rollback), run loop, checkpoints, resume, logs; the weights-only start of a continuation (and optional `init_from.snapshots`) |
| `playcheck.py` | the pre-registered play check of a run that can move the actor: the weights as exported against the start, paired on dev seeds, head to head, on the calibration pool, and optionally on `strong_anchors` (`strong_pool`) |
| `continuation.py` | the frozen seat's utility against its warm-up baseline: a diagnostic of a continuation, retired as a decision |
| `guard.py` | config validation, stage caps, what a run needs before it starts or resumes, the files a continuation starts from |
| `preflight.py` | the checks a `probe` or `main` run must pass on the training host; writes `preflight.json` |
| `fit.py`, `probe.py` | maximum-likelihood fit of the actor to labelled decisions; the Stage 1 capacity probe against sc45 |
| `clones.py` | sparring clones from official exports: manifest, lock, fit, check |
| `official.py`, `finetune.py`, `finetune.sbatch`, `config.finetune.json`, `config.finetune_v13_all.json`, `config.finetune_v12_all.json` | official-MAIN multi-window trace loader (with cross-window `job_id` deduplication and stationary `job_hash` splitting), provenance audit, and dormant `sample`-mode fine-tune |
| `evaluate.py` | paired, seat-rotated place comparison with split guards (`calibration` and `strong_anchors` pools, `--field`); reads the Stage 1 learning gate |
| `export.py` | single-file export and its checks; never writes a runscript |
| `bench.py`, `mem.py` | host benchmark (`bench.json`); which critic minibatch fits the free GPU memory |
| `job.py` | run-local `rollout.workers` from the bench's best rate, and the gate check a job exits on |
| `deps.sh`, `deps.py` | install numpy, quickjs 1.19.4, the cu124 torch wheel and Node 20+ into conda base when missing or wrong; every v10 sbatch file sources `deps.sh` |
| `probe.sbatch` | Stage 0 through the Stage 1 learning gate, one Slurm job |
| `train.sbatch` | Stage 2, a second submit, after that gate has passed |
| `continue.sbatch`, `config.continue.json`, `config.continue_funded.json`, `config.continue_boost.json` | the continuation from the league weights (three learning seats, one frozen), its play check, the bar and an export only on a pass. `config.continue.json` is the record of the run that failed on 3 Dec; the guard refuses it for a new run. `config.continue_funded.json` is the funded baseline 4,000-iteration recipe (`docs/tank/V10_CONTINUATION_RESUME.md`); `config.continue_boost.json` adds boost-aligned learner curriculum, actor LR warmup, post-step KL rollback, championship anchor weights, and the `strong_anchors` play-check harm guard |
| `status.py` | reads a continuation's run directory before each job and names what is left: `new`, `train`, `evaluate`, `done`, `failed` or `refused` |
| `splits.py`, `SPLIT_LOCK.json` | seed streams, anchors, held-out opponents |
| `config.smoke.json`, `config.probe.json`, `config.json` | stage `smoke`, `probe`, `main` |
| `tests/` | 251 tests |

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
  `run.json`);
- a run from exported weights (`init_from`) names a file that is missing, has another sha256,
  or is a symlink; its run directory overlaps the run it reads; a learning rate lies outside
  (0, 3e-4); it carries no valid `play_check`, or the retired frozen-seat `continuation.check`; or
  its check already failed (`guard.check_continuation`, `check_start`).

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

Every sbatch file here runs these two lines, then `cd "$HOME/tank"`, then `. tank/v10/deps.sh`:

```bash
. $HOME/anaconda3/etc/profile.d/conda.sh
conda activate base
```

`deps.sh` checks that base environment and installs only what is missing or the wrong build:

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

The commands in this section are the body of that job, in order. Nothing here has been run on the target host. No GPU figure in this repository is a measurement.
Paths default to the ones shown; `BENCH`, `CAPACITY` and `PROBE` override them.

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

`train.log` starts with the version, then gets at most one line per 100 matches up to match
1,000 and one per 1,000 matches after that; `log.jsonl` has one
row per iteration (each iteration once, also after a resume); `run.json` records the stage,
config, hashes, host, the preflight that admitted the run, accepted changes,
`trained_decisions` and `train_seconds` (the total trained step time). The trainer's
exit summary also has `job_wall_s`, the elapsed time of that process.

## How long (estimates, labelled)

Stage 2 has been submitted on the farm (`docs/tank/traces/v10_job_wall_2026-11-23/`).
The rates below are still the review VM's. `probe.sbatch` asks Slurm for 10 hours and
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

A small update of a live actor on our own official MAIN `training.jsonl` exports, and the audit that decides whether those exports can train it. It is not a new league and it does not call `fit`. The fly commands, the weights hashes and the Slurm script are in `docs/tank/FLY_v10_official_finetune.md`.

```bash
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/finetune.sbatch
cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.finetune_v13_all.json sbatch tank/v10/finetune.sbatch
cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.finetune_v12_all.json sbatch tank/v10/finetune.sbatch
```

The default is the live MAIN version 13 actor on its 3 Dec window (`runs/finetune_official_2026-12-01_adv/weights/latest.bin`, `582b829e…`, on `docs/tank/traces/2026-12-03_08hkt`). `config.finetune_v13_all.json` pools both v13 daily windows (`2026-12-03_08hkt` and `2026-12-04_08hkt`, 459 unique matches), and `config.finetune_v12_all.json` pools all three v12 windows (`2026-12-01_08hkt`, `2026-12-02_08hkt`, and `2026-12-03_08hkt/excluded/v12`, 587 unique matches), deduplicating any overlapping `job_id` across windows.

`official.LIVE_ACTORS` pairs each live export with the weights it plays, and the trainer refuses any other pairing. After labelling, it measures how often the base actor's argmax is the logged decision. Every live export so far is argmax, so the run ends with verdict `unidentified` and trains nothing: argmax traces show no option other than the one taken (`docs/tank/V10_FINETUNE_PARADIGM.md`). The update below runs only for an export registered as `sample`.

The three 1 Dec flies (`runs/finetune_official_2026-12-01/`, `_warm/` and `_adv/`) stay where they are, and a directory that already holds a fine-tune is refused. Loadout is boost and the export mode is argmax. Seat bars stay 5.0s / 50.0 ms / 1.0s.

`objective` `advantage` is the league's reward on the official outcomes:

- the score potential Phi, rebuilt from every seat's points in the observation `board`, and the place utility u at the end;
- optional observation-only residual baseline `TraceCritic` (`advantage.value_warmup_epochs`, `value_lr` < 3e-4, `value_hidden`), fitted on training matches only so `U = Phi + v_psi` reduces Monte-Carlo terminal-jump variance without leaking holdout outcomes;
- A from `ppo.gae` with lambda 0.98;
- the league's clipped surrogate against the frozen starting actor, on every said decision including place 4, with optional exact marginalized command-equivalence likelihood (`marginal_likelihood: true`) over all `(hull, turret)` option pairs matching the logged command at the export's sampling `temperature`.

`objective` `nll` is the place-weighted likelihood of the first two flies.

The `update` block of `config.finetune.json`:

- a linear warmup over `warmup_epochs` from a fresh Adam, then a cosine from `lr` (under 3e-4) down to `lr_end`;
- full `minibatch` batches only;
- KL to the frozen starting actor in the loss (marginalized over the actor's hull distribution when `marginal_likelihood: true`). Its coefficient starts at `kl_coef` and follows a proportional controller toward `kl_target` (`kl_adapt`), never below `kl_coef` and at most `kl_coef_max`;
- a step past `kl_stop × kl_target` is undone, and the rest of the schedule is divided by `kl_backoff`. The overshoot after `kl_backoffs` cuts ends the run.

An epoch is a candidate only with a positive held-out surrogate gain (or positive match-clustered truncated-IS lower bound `trunc_gain - gain_z * gain_se` when `advantage.gain_z` > 0) and no `holdout_nll_rise` blow-up. `split_mode` selects `"chronological"` (default) or stationary `"job_hash"` train/holdout splitting across multi-day pools. `holdout_patience` stops after that many epochs without a better score. The run keeps one candidate, the best of them on the held-out score, before any play. The `check` block is the pre-registered play check (`playcheck.py`, `docs/tank/V10_CONTINUATION_CHECK.md` section 8): the candidate against the starting weights, head to head, on the calibration pool, and optionally on `strong_anchors` (`strong_pool`), with the rows in `<out>/check` and resumable with `--check-only`. `weights/latest.bin` is written only when head-to-head `ub` < 0, every pool reading has `lb` ≤ 0 and every match is clean; otherwise the verdict is `keep_league` and nothing is exported. A config with the retired `screen` block is refused.

Holdout NLL, agreement and KL are diagnostics. The tip bar is 1200 validation seeds against the league weights `a9759ab1…` with `ub` < 0, whatever the start, and `finetune.json` `confirm` spells it out.

`python3 -m tank.v10.finetune --signal` prints the reward signal of one or more trace directories without weights. The reviews of the first two flies and the third-fly design are in `docs/tank/V10_FINETUNE_REVIEW.md`. The 3 Dec review of all three flies and the v13 traces, with the revised paradigm, is `docs/tank/V10_FINETUNE_PARADIGM.md`. The self-play assessment is `docs/tank/V10_SELFPLAY_FEASIBILITY.md`.

`evaluate.py` with `--out` appends every finished seed to `<out>.rows.jsonl` and resumes from it. It restarts a dead Node host and replays the match, and it replaces every host after `--recycle` (400) matches. `--merge` pools disjoint chunk reports into the single-run estimator (`docs/tank/EVALUATION.md` section 11). `--field PLAYER` (repeatable) draws the opponents from the given players instead of a scripted pool; with the league actor as the only player it reads a candidate head-to-head.

## Continuation from exported weights

The league continued from the weights it ended at, with three learner seats and a frozen copy of the start at `frozen` tables (`docs/tank/V10_FINETUNE_PARADIGM.md` section 11). The fly commands are in `docs/tank/FLY_v10_official_finetune.md`.

```bash
cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.continue_funded.json CONT=runs/continue_funded1 sbatch tank/v10/continue.sbatch
cd ~/tank && mkdir -p runs/slurm && CONT=runs/continue_funded1 sbatch tank/v10/continue.sbatch

# Boost-aligned curriculum continuation (actor LR warmup, post-step KL rollback, boost learner seats, strong_anchors guard):
cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.continue_boost.json CONT=runs/continue_boost1 sbatch tank/v10/continue.sbatch
cd ~/tank && mkdir -p runs/slurm && CONT=runs/continue_boost1 sbatch tank/v10/continue.sbatch
```

The first line of each pair is job 1 of that continuation; the second is every job after it. With no variables set, the sbatch exits 0 at once: `runs/continue_2026-12-03` failed its check and is never resumed.

- **Start.** A continuation config's `init_from` names an actor blob and its sha256, the decisions it was trained on, the critic (a checkpoint plus the sha256 of the actor saved with it, or `"fresh"`), and optional exported actor `snapshots` (`{weights, weights_sha256, iteration}`) copied into `weights/seed_snap_*.bin` to populate `past` tables from iteration 1 without carrying optimizer or RNG state.
  - The trainer loads the blob and that checkpoint's `critic` weights only. No optimizer, iteration, league, snapshot or RNG state is carried from a training checkpoint.
  - The run directory must be new and outside the run that holds those files. No directory or file of the run tree may be a symlink.
  - The frozen weights (the start unless `init_from.frozen` names others) are copied to `weights/frozen.bin` and checked by sha256 on every start and resume.
- **Curriculum and learning.** Every learning rate stays in 0 < lr < 3e-4 (`guard.LR_CAP`). The first `critic_warmup_iterations` train the critic only: the actor and its optimizer do not move, and no snapshot is taken. Optional `continuation.actor_warmup_iterations` linearly ramps the actor step size from cold Adam without inflating the saved base LR, and `ppo.undo_kl_breach` checks post-step approximate KL after `opt_a.step()` and rolls back both actor weights and Adam moments if a minibatch exceeds `1.5 × kl_target`. Optional `league.learner_loadouts`, `league.past_loadouts` and `league.anchor_weights` align training tables with boost deployment and upweight championship anchors (`sc45`, `sc51`, `sc35`, `sc1`).
- **Check.** The config's `play_check` is fixed before the run (`playcheck.py`, `docs/tank/V10_CONTINUATION_CHECK.md` section 6).
  - At each of its `looks` and at the end of the run (the config's `iterations` or the decision cap), the trainer writes `weights/look_<iteration>.bin` and plays it, boost and argmax, against the start on dev seeds. It reads head to head (the start in every opponent seat), against the calibration pool, and optionally against `strong_anchors` (`strong_pool`), with the rows and `look_<iteration>.json` in `check/`.
  - An interim look stops the run when a reading is worse by `harm_z` se, when a match is not clean, or, from `futility_from`, when the head-to-head delta is not below 0. Only the final look passes: head-to-head `ub` < 0, every pool reading `lb` ≤ 0, every match clean.
  - A stop or a failed final look writes `check_failed` to `run.json`, and the run is never resumed. A job that dies during a look plays the rest of it on resume.
  - `log.jsonl` still has `phase` and `frozen_utility` per iteration, and each look records the frozen-seat comparison as `frozen_seat_diagnostic` with `"decides": false` (`continuation.py`).
- **Counts.** `run.json` `trained_decisions` is the start's count plus `run_decisions`. `run.max_decisions` caps `run_decisions`.
- **Jobs.** One run spans several 48-hour jobs (`docs/tank/V10_CONTINUATION_RESUME.md`).
  - `run.max_hours` ends each train process on that process's own clock.
  - `ckpt.pt` holds the actor, the critic, both optimizers, the league, the three RNGs, the counts and the play check. `--resume` restores all of it.
  - The run's end (`run.iterations`, `run.max_decisions`) and its `play_check` cannot change on resume.
  - League snapshots are read from the run's own `weights/`. An evicted snapshot is deleted only after the next save, so iterations replayed after a kill draw the same tables.
  - `run.json` `jobs` records each job's Slurm id, host, start iteration and module hashes.
- **Job.** `continue.sbatch` reads the same Stage 1 gates and bench as `train.sbatch`, and refuses start or reference weights with the wrong sha256 before `deps.sh`. It takes a lock on the run directory. After `deps.sh`, `python3 -m tank.v10.status` reads the run and the job does only what is left.
  - When `play_check.status` is `passed` and `latest.bin` is the final look's weights, it runs the unchanged primary bar (1200 validation seeds against `a9759ab1…`, calibration pool), the `--field` reading, and (when `STRONG=1`, the default) a diagnostic `strong_anchors` reading on the same 1200 validation seeds, each in six resumable chunks. A run cut by `max_hours` before its end is resubmitted with the second line above.
  - It exports only when the primary calibration bar passes. It tips nothing.

## Networks: inputs and initialisation

`tests/test_continue.py` (`NetworkDoc`) checks the ranges in this section against `state.py` and `spec.Layout`.

**Critic planes** (`state.py`; the stem's input, `TERRAIN + PLANES` = 22 channels over the 21×21 board in the seat's canonical frame):

| Channels | Group | Contents |
|---|---|---|
| 0–6 | terrain | one-hot: `.`, `g`, `w`, brick, damaged brick, mound, steel |
| 7–8 | own tank | own cell, own destination while moving |
| 9–11 | rival tanks | the cell of the rival at relative seat 1, 2, 3 |
| 12 | rival destinations | destination of any moving rival |
| 13–15 | pickups | star, ammo, repair |
| 16–17 | bombs | own bomb, other bombs (value: fuse left) |
| 18–21 | shells | own shell, other shells, shell dx, shell dy |

**Critic vector** (`vec`, `VEC` = 112): one block of `TANK_V` = 27 values per seat, own seat first, then the rivals by relative seat, then the clocks.

| Index | Group | Contents |
|---|---|---|
| 0–26 | own seat | the block below |
| 27–53 | rival 1 | the block below |
| 54–80 | rival 2 | the block below |
| 81–107 | rival 3 | the block below |
| 108–111 | clocks | tick share, ticks-left share, star phase, crate phase |

| Offset in a seat block | Group | Contents |
|---|---|---|
| 0–5 | status | alive, hp/3, lives/3, ammo/4, fire cooldown/5, reload/12 |
| 6–10 | skill | one-hot: shield, boost, cloak, repair, pierce |
| 11–12 | cooldowns | skill/150, bomb/40 |
| 13–18 | effects | shield/30, boost/40, cloak/40, pierce/60, spawn guard/20, shield hp/2 |
| 19–21 | score | kills/5, stars/5, points/30 |
| 22–26 | lifecycle | moving, respawn wait/30, left, eliminated, damage/10 |

The critic also reads the features of the board at the own cell (`own`).

**Actor record** (`spec.Layout`, `rec` = 843 columns per decision; agent.js `record`):

| Columns | Group | Contents |
|---|---|---|
| 0–1 | bookkeeping | tick, number of active features (not network inputs) |
| 2–129 | active features | up to `maxActive` = 128 row ids into `E` (1,099 rows); −1 pads |
| 130–209 | dense | 80 dense features |
| 210 | hull count | number of hull options |
| 211–522 | hull options | 12 options × 26 features |
| 523 | turret count | number of turret options |
| 524–835 | turret options | 12 options × 26 features |
| 836–842 | taken | hull option, turret option, skill legal, skill, bomb legal, bomb, log-probability (not inputs) |

The features are described in `docs/tank/V10_DESIGN.md` sections 3.4 and 3.5. The counts there are the proposal's, and the shipped ones are in `spec.json`.

**Initialisation.** Weight matrices are never initialised to zero.

| Network | Weights | Std | Biases |
|---|---|---|---|
| Critic: every convolution and linear layer but the value head | Gaussian | `model.critic_std(fan_in)` = 1/√(3·fan_in), with fan_in = in_channels × 9 for a 3×3 convolution. This is the variance of PyTorch's default uniform initialisation, which trained the league critic | 0 |
| Critic value head | Gaussian | `model.CRITIC_VALUE_STD` = 0.01, so that a fresh critic's U starts near Φ | 0 |
| TraceCritic `emb`, `dense`, `fc` | Gaussian | `model.critic_std(maxActive)` for `emb`; `model.critic_std(fan_in)` for `dense` and `fc` | 0 |
| TraceCritic `value` | Gaussian | `model.CRITIC_VALUE_STD` = 0.01, so that `Φ + v` starts near Φ | 0 |
| Actor `E` | Gaussian | 0.1 | |
| Actor `wh`, `wt`, `Wu` | Gaussian | 0.01 | `b0`, `b1`, `bh`, `bt` 0; `bu` −2.2 |
| Actor `Wd`, `W1`, `Wh`, `Wt`, `Woh`, `Wot` | orthogonal, gain √2 | | |

A run from exported weights (`init_from`) never initialises the actor: it loads the blob. The orthogonal matrices therefore only start a run from random initialisation (the probe and Stage 2). Changing them would change that procedure, and nothing here calls for it.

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

These steps sit outside `probe.sbatch`, `train.sbatch` and `continue.sbatch`.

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

- No trained weights, no GPU measurement, no platform timing, no submission. No Slurm job
  was started by the change that added these scripts.
- The 2026-11-23 job-wall change submitted no Slurm job and did not read or rewrite `runs/main1`.
- The 2026-12-03 continuation change submitted no Slurm job. The farm ran `continue.sbatch` once (`runs/continue_2026-12-03`), and it stopped at iteration 240 on the frozen-seat check (`docs/tank/V10_CONTINUATION_CHECK.md`). The 2026-12-04 play-check change submitted no Slurm job. The 2026-12-04 resume change submitted no Slurm job either, and the funded continuation has not run (`docs/tank/V10_CONTINUATION_RESUME.md`).
- No clone of any rival (no rival export exists in the repository).
- Not built: larger clone networks on the GPU, turn-aware routes, the full exploit counters,
  a held-out v10 agent from an independent training seed, a distillation fallback. Each is
  listed with its reason in `docs/tank/V10_IMPLEMENTATION.md` section 6.
