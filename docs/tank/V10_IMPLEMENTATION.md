# tank v10: what was built

**Current status (official MAIN version 13):** Stage 2 league PPO finished on 2026-11-30 at `2,000,107,094` decisions (job `144362`, exported as prior official MAIN version 12 `0330b221…`) and Stage 3 official-trace advantage fine-tuning (job `146788`, `tank/v10/finetune.py` / `tank/v10/finetune.sbatch` on `docs/tank/traces/2026-12-01_08hkt/`) produced the current submitted `tank/runscript.js` (official MAIN Tank **version 13**, 487,860 bytes, sha256 `3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04`, loadout `boost`, mode `argmax`, direct `act(o)` front end; see `docs/tank/MODEL.md`, `docs/tank/REPORT.md`, and `docs/reproduction/README.md`). Intermediate `runs/` checkpoints remain gitignored.

*Historical construction record (2026-11-13, pre-training):* When this implementation note was first written (before Stage 2 and Stage 3 ran on the GPU farm, when MAIN was still sc45 version 9 and TEST was sc51 version 7), the code was newly built from `docs/tank/V10_DESIGN.md` (PR #212) on `tank/sim/` (`docs/tank/SIM_SPEC.md`, `docs/tank/SIM_PARITY.md`). PR #213 built the simulator and the training code; the follow-up of 2026-11-13 built what PR #213 had left out and the safeguards around a run. That follow-up's worktree was never committed. The source here was recovered onto `df0f9f80` and then remeasured; section 3.1 is that review VM's 2026-11-13 measurement. Reports of the first round are in `docs/tank/traces/v10_impl_2026-11-13/`, those of the follow-up in `docs/tank/traces/v10_followup_2026-11-13/`.

**Read first.** On 2026-11-13 the official page dropped its section 13, the simulator, distillation and RL guide this work was commissioned from, and now says that strategies are to be improved from the rules and from one's own match logs and replays (`docs/tank/official/SOURCE.json`, `later_revision`; `SIM_SPEC.md` section 1). No rule changed, so nothing here became wrong. Whether the organisers still intend simulator-trained entries, and exports of other seats as study material, is not something this repository can settle. It is the first prerequisite in section 7.

## 1. What exists

| Part | Where | Notes |
|---|---|---|
| Simulator | `tank/sim/` | Written from the official text of 2026-11-11. Shares no code with `tank/scripted/engine/`, which is untouched and remains the engine of the scripted line and of the live cycle tools. |
| Validation stamp | `tank/sim/validate.py`, `stamp.py`, `ledger.json`, `VALIDATED.json` | One command re-runs every official comparison and the unit suite and stamps the engine hash, the counts and four reference matches. A rule ledger (64 rules) says how each rule is known. |
| Front end | `tank/v10/agent.js` | One file for training (Node) and deployment (QuickJS): observation → belief → options → network → commands. In training it samples and returns the feature rows, the chosen indices and their log-probabilities; Python never recomputes features. In label mode it does not choose: it maps the packet another policy sent onto its own options and reports how well that packet fits. |
| Layout | `tank/v10/spec.json`, `spec.py` | 1,099 sparse rows, 80 dense inputs, 64 hidden units, 84,226 parameters. Generated from `agent.js`; a test fails if they drift. |
| Actor and critic | `tank/v10/model.py`, `state.py` | The actor repeats the arithmetic of `agent.js` (log-probabilities agree within 2e-4 in tests and in every preflight). The critic sees the full simulator state and exists only in training. |
| Rollouts | `tank/v10/rollout.py` | Matches on `tank.sim`, persistent JS contexts, worker processes, no torch in workers. |
| League | `tank/v10/league.py` | Self 50%, past snapshots 25% (favouring the ones the learner does worst against), scripted anchors 20%, farm 5%, sparring clones 0% unless a config names them. Held-out opponents cannot be drawn. |
| Learner | `tank/v10/ppo.py`, `train.py` | PPO, checkpoints, resume, logs, `run.json` with stage, hashes, the preflight that admitted the run and `trained_decisions`. |
| Admission | `tank/v10/guard.py`, `preflight.py` | Stages (`smoke`, `probe`, `main`), caps, config rules, the preflight a probe or main run needs, and what a resume may change. Section 5. |
| Capacity probe | `tank/v10/fit.py`, `probe.py` | Stage 1a: fit the actor from random initialization to sc45's decisions on the simulator, then play it against sc45. Gate `stage1_capacity`. |
| Sparring clones | `tank/v10/clones.py` | Manifest, lock, split, fit, check and league seat for a clone of one player's official exports. Exercised on own exports only. |
| Evaluation | `tank/v10/evaluate.py` | Paired, seat-rotated place comparison; split guards; rule-variant runs; reads gate `stage1_learning`. |
| Export | `tank/v10/export.py` | One file with weights embedded, and its checks (Node, QuickJS under the platform's heap and stack limits, malformed observations, cold start). It refuses to write `tank/runscript.js` or `poker/runscript.js`. |
| Benchmark | `tank/v10/bench.py`, `mem.py` | The measurement to make on the RTX 4080 before any stage. Each critic size is freed. A size that does not fit an empty 16 GiB card with headroom (65,536 rows of the shipped critic) is `ran: false` and has no speed. 4,096 and 16,384 are attempted. The minibatch stays 16,384. |
| Splits | `tank/v10/splits.py`, `SPLIT_LOCK.json`, `docs/tank/SEED_REGISTRY.json` | Five streams, anchors and held-out opponents with hashes. |
| Configs | `tank/v10/config.smoke.json`, `config.probe.json`, `config.json` | CPU smoke, Stage 1b learning probe, main run. |
| Official-trace fine-tune | `tank/v10/finetune.py`, `official.py`, `official_fetch.py`, `config.finetune.json`, `finetune.sbatch` | Stage 3 advantage (and historical NLL) fine-tune of the finished Stage 2 actor on official MAIN `training.jsonl` traces, with 200-seed dev screen (`docs/tank/FLY_v10_official_finetune.md`). |
| Submit | `tank/v10/probe.sbatch`, `train.sbatch`, `finetune.sbatch`, `job.py`, `deps.sh` | Repository-root `batch` Slurm wrappers (`docs/TRAINING_SBATCH.md`). `deps.sh` installs missing numpy, quickjs 1.19.4, the cu124 torch wheel and Node 20+. `probe.sbatch` runs bench through the learning gate; `train.sbatch` runs Stage 2; `finetune.sbatch` runs Stage 3. |
| Tests | `tank/sim/tests/` (165), `tank/v10/tests/` (169) | Standard library `unittest` (97 `tank/v10` tests at the 2026-11-13 snapshot; expanded to 169 on `main`). |

The GPU-node submit, and the commands those sbatch scripts run, are in `tank/v10/README.md`.

## 2. Where the implementation departs from the design, and why

| Design (PR #212) | Built | Why |
|---|---|---|
| Sample unverifiable rule flags per match, official 0.8 / legacy 0.2 | Only `pierce_mixed_corner` and `crate_tries` are sampled, uniformly over their alternatives | The simulator settled the others: twelve alternatives break the 74 official replays (`sim_knockouts.json`), the respawn order is fixed by one official case, and `shell_cell` turned out to have one reading only. The two that are sampled are the two the ledger marks as undecided by text and data; a config that samples any other switch is refused. PR #213 sampled `shell_cell` and `respawn_order`; the follow-up corrected that. |
| Recorded maps as a separate validation and test split | Every split uses generated maps | `tank.sim` reproduces every official map with a known seed from the seed alone (285 exports), so recorded maps are draws of the same generator. None of those seeds lies in a v10 stream. |
| Four skills assumed in parts of the text | Five: shield, boost, cloak, repair, pierce | The official text. |
| Zero-sum place utility, critic for all seats | Ego-centric critic per learner row, `U = Φ + residual`, no mean subtraction across seats | Only learner seats produce rows, and tables with anchors are not zero-sum for the learner. The utility itself is unchanged and still sums to zero over a table. |
| Loadout: learned 5-way categorical with an entropy floor | Drawn uniformly per match in training; chosen by paired validation for deployment | One decision per match is a weak learning signal, and a uniform draw is the entropy floor at its maximum. The deployed loadout was always going to be chosen by validation. |
| Entropy coefficient per head | One coefficient on the summed entropy of the heads | Simpler; per-head values are a tuning question for the dev split, not decided without data. |
| Learning rate 3e-4 with a KL target | KL early stop, then learning rate ÷1.5 on a stop and ×1.1 when KL is under half the target, within [1e-5, 1e-3] | Makes the KL target operative. In the bounded CPU run of the first round the rate climbed to its cap with KL about 0.003, so the cap and target need tuning on dev. |
| Past snapshots "favouring the ones the learner loses to" | Weight `((1 − u)/2)² + 0.05`, where `u` is the learner's running mean place utility at tables with that snapshot; at most 40 snapshots, the easiest old ones dropped first | As designed; stated here because the weighting rule is an implementation choice. |
| About 86k parameters, 24 options | 84,226 parameters, 26 hull-and-skill options, 24 turret-and-fire options | Counted from the built layout. |
| Mixed precision on the critic | Off by default (`ppo.amp`) | The CUDA path has never been executed. The benchmark reports it both ways. |
| Stage 1 capacity probe: fit the actor to sc45's decisions | Built. sc45 plays on the simulator while `agent.js` in label mode maps each packet it sends onto the actor's options; the actor is fitted by maximum likelihood from random initialization; the fitted actor then plays sc45's seat on 200 dev seeds | The design's gate (within +0.15 place of sc45) is kept. Two things are measured that the design did not separate: how much of sc45's behaviour the option set can express at all (coverage), and how much of that the 84k network learns. Recording seeds are the last 100,000 of the train stream, which training never plays. |
| Probe weights | A diagnostic. Never an initialisation, never exported for submission, never committed | The goal is a policy of our own from random initialization. A learner started from a fitted sc45 would be a clone with a training history. |
| Sparring clones: 0.3 to 1.3M-parameter networks on the GPU | The same 84k actor, fitted on the CPU, seated through the ordinary JS host | A clone has to act through an `act(observation)` front end to sit at a table. A larger network would need a second front end and a second export path, each to be tested, for an opponent that is optional. The actor reaches 0.920 agreement with sc45 on held-out decisions (section 3.1), so it is not obviously too small for the purpose. Larger clones are not built. |
| Clones of live players, 10% of tables | Pipeline built, share 0 in every shipped config | The repository holds exports of this team's own seats only. Exercised on those and on exports the simulator writes. See the note on the official text above before fetching anything else. |
| One training run per seed, seeds unspecified | Config seed 0 to 3; run `s` plays train indices `s·2,500,000 + (n mod 2,400,000)` | Runs with different seeds share no match and none reaches the probe's recording seeds. A run that outlasts its range plays its own maps again with new policies. |
| Turn-aware routes, full exploit counters | Plain BFS routes; partial counters | Kept the front end small until a probe shows what is missing. |
| Recorded top-1 rows | Nothing is fitted to top-1 rows | The 12 earlier duckduck holdout jobs count as seen (`SPLIT_LOCK.json` `top1_rows`). `clones.py lock --top1` refuses any job without a creation time after 2026-11-13T00:00:00Z. |

Unchanged from the design: random initialization, canonical frame by spawn corner, one JavaScript front end, belief state in code, option scorer with 64 hidden units, place utility with a score potential, league shares, new seed streams, held-out `ambusher` and `edge`, staged gates.

## 3. What has been run, and what it shows

Everything in subsections 3.1 and 3.2 ran on the review VM during the 2026-11-13 pre-training construction checks (4 virtual CPUs, no GPU, torch 2.15.0 CPU build, Node 22.23.4) before Stage 2 and Stage 3 ran on the GPU farm. None of those VM runs was a measurement of the GPU host or of the later trained v10 models (MAIN v12 and MAIN v13).

### 3.1 Follow-up, on the final tree (`traces/v10_followup_2026-11-13/`)

| Check | Report | Result |
|---|---|---|
| Simulator validation | `sim_validation.json`, `tank/sim/VALIDATED.json` | Passed, stamped `2026-11-13T12:20:29Z`. 74 official replays, 77,653 ticks, 0 differ; 70 own-seat exports on real packets, 18,667 observations, 0 differ; 235 exports checked alone, 56,558 calls, 0 unexplained; ledger of 64 rules without a problem; four reference matches digested. |
| Simulator tests | `sim_tests.json` | 169 tests, 169 pass, 0 skipped, 43.12 s, after the stamp |
| v10 tests | `v10_tests.json` | 72 tests, 72 pass, 0 skipped, 77.38 s |
| Split lock | `v10_splits_check.json` | consistent, differs [] |
| Capacity probe (Stage 1a) | `v10_capacity_probe.json` | sc45 recorded on 600 + 100 matches of the train-stream tail: 724,696 + 121,720 decisions, 0 errors. The option set expresses sc45's packet exactly for one step in 92.28% of held-out decisions. Fit from random initialization, 30 epochs, 760.4 s on the CPU: held-out agreement on the whole decision 0.0067 → 0.9201 (hull 0.938, turret 0.9723, skill 0.9996), negative log-likelihood 4.2598 → 0.2888. Play on dev seeds 0 to 199 in sc45's seat, anchor pool, 800 matches per arm: fitted actor 1.82625, sc45 1.770, difference +0.05625 (standard error 0.04184, one-sided 95% upper bound +0.12508, lower bound −0.01258). Gate limit +0.15: **passed**. 0 faults. 1,039.2 s in all (127.2 recording, 760.4 fitting, 142.6 playing). |
| Clone pipeline on own exports | `v10_clone_exercise.json` | Manifest of 285 official exports, 0 rejected. Lock for this team's sc1 version: 74 matches, 59 to fit and 15 held out by match seed. 21,022 + 5,123 decisions. Held-out agreement 0.0035 → 0.52 (hull 0.8405, turret 0.6584, skill 0.9928) in 35.8 s. `clones check`: usable. |
| Smoke run, repeat, resume | `v10_smoke_checks.json` | Iteration 3 of three runs: 5,034 decisions, 25 matches, 0 errors, 0 learner faults, and the same weights (sha256 `80168e0edfcb8777…`, kept as `snap_000004.bin`, the actor that starts iteration 4). A run stopped at 3 and resumed to 5 ends with the weights of a run that did 5 without stopping (`93d2259923b187d8…`, 8,356 decisions, 36 matches). |
| Refusals | `v10_smoke_checks.json` | A probe-stage and a main-stage run without preflight, a fresh run into a used directory, and a resume with another config all exit before writing a new checkpoint, each with the command that would fix it. `--accept-change` records the reason and continues. The check that did so ran one further iteration; `clipfrac` was 0, and those weights match the unchanged run at the same iteration (`8cbec37c78864137…`). |
| Preflight on this VM | `v10_preflight_review_vm.json` | Config, split lock, simulator, front end and export pass. Environment (no CUDA, 12 workers on 4 CPUs), benchmark (none from this host) and gates fail, as they should here. No waiver was given and no run was admitted. |
| Evaluation and gate reading | `v10_smoke_checks.json` | 8 smoke seeds, 32 matches per arm, 0 errors. Gate `stage1_learning` reads as not passed and says why (a smoke run, 8 seeds, the smoke split). |
| Export check | `v10_export_check.json` | 485,393 bytes. 4,878 calls: exported file equals the training front end on 4,878 and equals itself under QuickJS on 4,878. 1,489 malformed observations: 0 throws, 0 illegal packets. 24 cold starts: 0 failures. Local QuickJS 1.039 ms per call (p50 1.030, p99 1.366, max 1.803). |
| Cold-start regression | `v10_cold_start_regression.json` | `agent.js` as merged in PR #213: 13 of 20 mid-match cold starts never return (all 13 with a rival in view). Fixed file: 0 of 20. |
| Quick benchmark | `v10_bench_review_vm_quick.json` | Rollout 3,515 / 5,258 / 7,561 decisions per second at 1 / 2 / 4 processes with random weights (0.51 / 0.67 / 1.0 s); 61.5% of rollout time is the JS round trip. `target_host` is false. |

How to read the capacity probe. It answers one question: can this front end and this 84k network represent a player of sc45's level at all? On this run the fitted actor's mean place is 1.82625 against sc45's 1.770, difference +0.05625 (standard error 0.04184). The one-sided 95% upper bound is +0.125, under the limit of +0.15, so the gate passes. The lower bound is −0.013, so this sample does not separate the two. It is not a result about v10. The fitted actor is an imitation of sc45; it is discarded, and the learner starts from random weights. What the probe removes is one way for the main run to fail for an uninteresting reason: a representation that cannot get within 0.15 of sc45.

How to read the clone exercise. It shows the pipeline runs end to end on official files and refuses what it should (tests list the refusals). A clone fitted to 21,022 decisions agrees with its target on 0.52 of the held-out decisions; that is a weak clone, and no table in any shipped config seats one.

### 3.2 First round (PR #213), for reference

These ran on the code as merged in PR #213. `agent.js`, the configs and the trainer have changed since, so they are history, not evidence about the present tree. Reports: `traces/v10_impl_2026-11-13/`.

| Check | Report | Result |
|---|---|---|
| Smoke training | `v10_smoke_train.json` | 3 iterations, 5,034 decisions, 25 matches, 3.3 s, 0 errors, 0 learner faults. Plumbing only. |
| Bounded learning-signal run | `v10_signal_run.json` | From random initialization on smoke seeds: 37 iterations, 721,660 decisions, 1,320 matches, 737 s on 3 workers. Stars per seat 0.55 → 3.61, kills 0.62 → 1.99, deaths unchanged at 2.70. Paired against its own initialization on 60 smoke seeds with three `controller` bots: place 3.654 against 3.979, difference −0.325, standard error 0.047. |
| Export check on those weights | `v10_export_check.json` | 481,394 bytes. 24 matches, 5,730 calls: 0 faults, 0 exceptions, 0 forfeits. Exported file equals the training front end on 5,730 of 5,730 calls and equals itself under QuickJS on 5,730 of 5,730. 1,484 injected malformed observations: 0 throws, 0 illegal packets. Local QuickJS 1.07 ms per call (p99 1.35, max 1.82). |
| Quick benchmark | `v10_bench_review_vm_quick.json` | Rollout 3,391 / 5,015 / 7,502 decisions per second at 1 / 2 / 4 processes with random weights; 61% of rollout time is the JS round trip. `target_host` is false. |

How to read the learning-signal run: the loop moves a random policy in the direction of the reward (it collects stars and gets kills it did not before, and places measurably better than its own starting point). It still places 3.65 of 4 against the weakest anchor, having learned nothing about survival. It is evidence that the gradient reaches the policy through the JavaScript front end and back, not that the design works. The weights are not committed and the export is marked `smoke_run`, `submit: no`.

## 4. Determinism

Given a seed and a worker count, rollouts are bit-reproducible: results are ordered by seed, not by finishing order. Matches are dispatched in batches of four per worker, so a different worker count plays a different number of matches per iteration and is a different run; a resume with another worker count is refused unless the change is accepted and recorded. The update is bit-reproducible on CPU with one torch thread. `config.smoke.json` sets `torch_threads` to 1, so the smoke run repeats exactly (section 3.1); without it, two runs on 4 threads agreed after the first update and differed after the second. CUDA determinism has not been examined, and the probe and main configs do not set `torch_threads`.

Resume loads `ckpt.pt` with `map_location` set to the training device, so the actor, the critic and both optimizer states stay there. The file stores `torch.get_rng_state()`, a CPU byte tensor. On CUDA that map moves the tensor onto the GPU, and `torch.set_rng_state` raises `TypeError: RNG state must be a torch.ByteTensor` (the resume of `runs/main1/ckpt.pt` after the #232 preflight). Load copies those bytes to a contiguous CPU byte tensor and does not rewrite the file. `docs/tank/traces/v10_rng_resume_2026-11-23/` is the measurement.

`max_hours` is the elapsed time of this train process (`time.monotonic` from the start of `run`). It is 48 in `config.json` and 6 in `config.probe.json`. `Trainer.seconds` is the sum of step time. Save writes it to `ckpt.pt` and resume loads it back; later steps add to it. The cap reads the elapsed time of this process. Job 142551 loaded the Stage 2 checkpoint, trained to iteration 2125 (576,595,097 decisions) and exited with `seconds` 172868.1. That is past 48 hours (`48 * 3600` is 172800). The iteration cap is 7630 and the decision cap is 2e9. On the #235 check, which compared that restored total with `max_hours`, another submit of the file saved at that summary would stop before another iteration. `docs/tank/traces/v10_job_wall_2026-11-23/` is the record. The exit summary now also carries `job_wall_s`.

## 5. What stops a run that should not start

A config names its stage. `train.py` calls `guard.admit` before it writes or starts anything.

| Situation | What happens |
|---|---|
| Config invalid: wrong seed stream for the stage, a match that is not the official 21 / 1200 / 3 outside smoke, a held-out opponent among the anchors, a sampled rule switch that official material has settled, a decision cap above the stage's (400,000 smoke, 5e7 probe), a clone fitted with another `agent.js`, a train-stream seed outside 0 to 3 | refused |
| `SPLIT_LOCK.json` does not match the working tree | refused |
| Stage `probe` or `main` without a `preflight.json` in the run directory that passed on this host for exactly this config, `agent.js`, `spec.json`, engine and split lock | refused |
| Fresh run into a directory that holds a checkpoint | refused |
| Resume with another `agent.js` | refused, always |
| Resume with another config, engine, split lock or worker count | refused unless `--accept-change "reason"`; the reason goes into `run.json` |

`preflight.py` checks, in this order: the config; the split lock; the simulator (engine files have the stamped hash, the last validation passed, the four reference matches play out identically on this host); the front end (`spec.json` matches `agent.js`, JavaScript and torch agree on log-probabilities within 2e-4 on fresh matches, label mode works); the export (Node, QuickJS, malformed observations, cold start, projected budgets); the environment (CUDA device, enough CPUs for the workers); the benchmark (a full `bench.json` for this `agent.js` and engine, with the time estimate for the stage; the GPU, its memory and the CPU count must match, and the hostname may differ only when both machines are an RTX 4080 SUPER with that same memory and CPU count, and a bench from different GPU hardware is refused); the gates (`stage1_capacity` for a probe; that and `stage1_learning` for the main run). A split-lock mismatch names each file and both hashes, and the report is written before the simulator, the front end or the GPU is started. Environment, benchmark and gates can be waived with a recorded reason. The others cannot.

The gates are read, not asserted: `stage1_capacity` from a `probe.json` with at least 200 dev seeds that is not a smoke run; `stage1_learning` from an evaluation of the latest weights of a probe-stage run on the first 200 or more dev seeds against three `controller` bots under default rules, mean place below 2.3.

What this does not stop: someone editing `guard.py`. It is a guard against mistakes, not against intent.

## 6. Budgets

Official limits (tank text section 9 and the API reference, `docs/tank/official/2026-11-13_1042Z/common.en.md`): initialization 2 s, 200 ms per call, 10 s of CPU per seat per match, 4 MiB source, 128 MiB heap, 1 MiB stack, 64 KiB per action. The API reference adds that CPU time under load may be about 1.5 times its idle value. `export.py` runs the exported file under QuickJS with the heap and stack limits and applies project limits of 2 MiB, 5.0 s per seat, 50 ms per call and 1.0 s initialization after multiplying local QuickJS time by 4.8. That factor is carried over from the scripted line (×3.2 seen on two forfeited matches of another file, times the 1.5 for load). It has not been measured for v10. With it, the smoke export of section 3.1 projects to 3.25 s per seat and 8.7 ms for the worst call. Job 141259 on `gpu-4080-401` (2026-11-17, engine and `tank/v10` byte-identical to `486e22fa` after the CRLF restore) measured the same formula at mean 2.0711 ms and init 0.1096 s, projected seat 6.491 s, which misses 5.0 s. The worst call and the init still passed. `docs/tank/traces/v10_quickjs_seat_2026-11-17/` is the review-VM diagnosis and the QuickJS change that follows it. That VM is not the 4080, and the 4080 has not remeasured the change. A TEST-slot timing probe is the only way to measure the 4.8 factor and has not been approved.

## 7. Prerequisites, in order

1. **Jacky's reading of the official text change** (top of this file). If simulator-trained entries or other seats' exports are no longer intended, the plan changes before any GPU hour is spent.
2. Approval to use the RTX 4080 host. None was used here.
3. On that host, `tank/v10/README.md` is the submit path: `sbatch tank/v10/probe.sbatch`, then, after the learning gate passes, `sbatch tank/v10/train.sbatch`. Each job sources `tank/v10/deps.sh` after `conda activate base` and installs numpy, quickjs 1.19.4, the cu124 torch wheel and Node 20+ into that base when they are missing or wrong. The first job then runs the benchmark, writes `rollout.workers` from the best rate into a run-local config (a preflight is bound to the config it was given), runs `python3 -m tank.v10.probe` on that host, preflights, trains Stage 1b within the 5e7 / 6 hour cap, and writes the learning gate. The review VM file `traces/v10_followup_2026-11-13/v10_capacity_probe.json` stays that VM's measurement. The sbatch passes the probe it just ran.
4. A missed capacity gate or learning gate ends `probe.sbatch`. That job does not submit Stage 2.
5. `train.sbatch` preflights with both gates and trains Stage 2 (2e9 decisions or 48 hours of this train process, and `--resume` when a checkpoint is already there). Cumulative trained seconds in the checkpoint stay a total; the wall starts again each process. It returns before preflight when the learning gate is missing or failed.
6. The critic stays at the shipped size (channels 32, blocks 4, hidden 128). The probe minibatch stays 8,192 and the main minibatch stays 16,384. The bench frees each critic size and records 65,536 rows as not run on a 16 GiB card, with no speed. `workers.json` in the run directory records the bench row the job chose.
7. Separate approval for any TEST-slot timing probe and for any submission. Neither sbatch posts or writes a runscript.

## 8. Unresolved

Simulator (`SIM_SPEC.md` section 5, `SIM_PARITY.md` Limits, `tank/sim/ledger.json`):

1. The engine revision behind the official text is not published, and no replay is later than 2026-11-09. Parity is shown on 74 replays and 285 own-seat exports with one pair of version strings, one map size and default length and lives.
2. Two switches no official material decides: a pierce shell at a mixed steel-and-destructible corner, and how many redraws a crate group gets (at least 7 are seen). Both are sampled in training.
3. Rules that rest on the text alone: more than 12 visible shells, a `bomb_cooldown` rejection, the order of skills before crew commands, deaths before pickups, a respawn search through terrain, sizes other than 21. The respawn order rests on one official case. `winner` on a shared first rank is a choice nothing reads.
4. The published outcomes of the section 11 examples cannot be reproduced: the official local opponents are not published.
5. The platform's `Math.random` stream and CPU speed are unknown.
6. The official page no longer carries the simulator guide. Fourteen rules cite it; two of them are stated nowhere else on the present page and are reproduced on data (`ledger.json`, `text_now`).

Training:

7. Stage 2 finished on the farm at `2,000,107,094` decisions (job `144362`, MAIN v12 `0330b221…`; earlier wall-clock resume record in `docs/tank/traces/v10_job_wall_2026-11-23/`) and Stage 3 advantage fine-tuning finished in job `146788` (MAIN v13 `3f7fbae5…`, inlined in `tank/runscript.js`). Intermediate `runs/` checkpoints and `runs/bench.json` remain gitignored and not in git. `config.json` keeps `amp` false. Sizing in the shipped configs is unchanged.
8. Hyperparameters are the design's initial values.
9. The capacity gate passed on this VM (one-sided upper bound +0.125 against a limit of +0.15). The same sample's lower bound is −0.013, so it does not separate the fitted actor from sc45. Whether PPO from random initialization finds such a policy in 2e9 decisions is the open question the stages exist to answer, and nothing here answers it.
10. Not built, each by decision: larger clone networks (section 2); turn-aware routes and the full exploit counters (until a probe shows what the front end lacks); a held-out v10 agent from an independent training seed (needs a second main run); a distillation fallback (the design invokes it only after a failed main run).
11. No clone of any rival exists, and the format of another seat's export has not been seen.
