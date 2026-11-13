# tank v10: what was built

**State: code only, untrained.** No v10 weights are in the repository. Nothing was submitted, tipped or merged. MAIN stays sc45 version 9 and TEST stays sc51 version 7 (`docs/tank/MODEL.md`). The design this starts from is `docs/tank/V10_DESIGN.md` (PR #212). The simulator it runs on is `tank/sim/` (`docs/tank/SIM_SPEC.md`, `docs/tank/SIM_PARITY.md`). Reports named below are in `docs/tank/traces/v10_impl_2026-11-13/`.

## 1. What exists

| Part | Where | Notes |
|---|---|---|
| Simulator | `tank/sim/` | Written from the official text of 2026-11-11. Shares no code with `tank/scripted/engine/`, which is untouched and remains the engine of the scripted line and of the live cycle tools. |
| Front end | `tank/v10/agent.js` | One file for training (Node) and deployment (QuickJS): observation → belief → options → network → commands. In training it samples and returns the feature rows, the chosen indices and their log-probabilities; Python never recomputes features. |
| Layout | `tank/v10/spec.json`, `spec.py` | 1,099 sparse rows, 80 dense inputs, 64 hidden units, 84,226 parameters. Generated from `agent.js`; a test fails if they drift. |
| Actor and critic | `tank/v10/model.py`, `state.py` | The actor repeats the arithmetic of `agent.js` (log-probabilities agree within 2e-4 in tests; 2.4e-6 in the 721,660-decision run). The critic sees the full simulator state and exists only in training. |
| Rollouts | `tank/v10/rollout.py` | Matches on `tank.sim`, persistent JS contexts, worker processes, no torch in workers. |
| League | `tank/v10/league.py` | Self 50%, past snapshots 25% (favouring the ones the learner does worst against), scripted anchors 20%, farm 5%. Held-out opponents cannot be drawn. |
| Learner | `tank/v10/ppo.py`, `train.py` | PPO, checkpoints, resume, logs, `run.json` with hashes and `trained_decisions`. |
| Evaluation | `tank/v10/evaluate.py` | Paired, seat-rotated place comparison; split guards; rule-variant runs. |
| Export | `tank/v10/export.py` | One file with weights embedded, and its checks. It refuses to write `tank/runscript.js` or `poker/runscript.js`. |
| Benchmark | `tank/v10/bench.py` | The measurement to make on the RTX 4080 before any stage. |
| Splits | `tank/v10/splits.py`, `SPLIT_LOCK.json`, `docs/tank/SEED_REGISTRY.json` | Five new streams, anchors and held-out opponents with hashes. |
| Configs | `tank/v10/config.smoke.json`, `config.probe.json`, `config.json` | CPU smoke, Stage 1 probe, main run. |
| Tests | `tank/sim/tests/` (153), `tank/v10/tests/` (47) | Standard library `unittest`. |

Setup, the benchmark recipe and the staged commands are in `tank/v10/README.md`.

## 2. Where the implementation departs from the design, and why

| Design (PR #212) | Built | Why |
|---|---|---|
| Sample unverifiable rule flags per match, official 0.8 / legacy 0.2 | Only `shell_cell` and `respawn_order` are sampled, uniformly over their alternatives | The new simulator settled the others against 30 replays: ten alternatives break the corpus (`sim_knockouts.json`), so training on them would train on rules known to be wrong. The two that are sampled are the ones no official material distinguishes. |
| Recorded maps as a separate validation and test split | Every split uses generated maps | `tank.sim` reproduces all 100 official maps with a known seed from the seed alone (30 in the fixture, 70 more in the later exports), so recorded maps are draws of the same generator. None of the 100 seeds lies in a v10 stream. |
| Four skills assumed in parts of the text | Five: shield, boost, cloak, repair, pierce | The current official text. |
| Zero-sum place utility, critic for all seats | Ego-centric critic per learner row, `U = Φ + residual`, no mean subtraction across seats | Only learner seats produce rows, and tables with anchors are not zero-sum for the learner. The utility itself is unchanged and still sums to zero over a table. |
| Loadout: learned 5-way categorical with an entropy floor | Drawn uniformly per match in training; chosen by paired validation for deployment | One decision per match is a weak learning signal, and a uniform draw is the entropy floor at its maximum. The deployed loadout was always going to be chosen by validation. |
| Entropy coefficient per head | One coefficient on the summed entropy of the heads | Simpler; per-head values are a tuning question for the dev split, not decided without data. |
| Learning rate 3e-4 with a KL target | KL early stop, then learning rate ÷1.5 on a stop and ×1.1 when KL is under half the target, within [1e-5, 1e-3] | Makes the KL target operative. In the bounded CPU run the rate climbed to its cap with KL about 0.003, so the cap and target need tuning on dev. |
| Past snapshots "favouring the ones the learner loses to" | Weight `((1 − u)/2)² + 0.05`, where `u` is the learner's running mean place utility at tables with that snapshot; at most 40 snapshots, the easiest old ones dropped first | As designed; stated here because the weighting rule is an implementation choice. |
| About 86k parameters, 24 options | 84,226 parameters, 26 hull-and-skill options, 24 turret-and-fire options | Counted from the built layout. |
| Mixed precision on the critic | Off by default (`ppo.amp`) | The CUDA path has never been executed. The benchmark reports it both ways. |
| Stage 1 capacity probe (fit the actor to sc45's decisions) | **Not implemented** | Needs a labelled-decision recorder for sc45 on the new simulator. Stage 1 here is the from-scratch learning probe only. |
| Sparring clones of live players | **Not implemented** | Optional in the design; needs post-lock exports and a new lock. |
| Turn-aware routes, full exploit counters | Plain BFS routes; partial counters | Kept the front end small until a probe shows what is missing. |
| Recorded top-1 rows | Nothing is fitted to top-1 rows | The 12 earlier duckduck holdout jobs count as seen (`SPLIT_LOCK.json` `top1_rows`). |

Unchanged from the design: random initialization, canonical frame by spawn corner, one JavaScript front end, belief state in code, option scorer with 64 hidden units, place utility with a score potential, league shares, new seed streams, held-out `ambusher` and `edge`, staged gates.

## 3. What has been run, and what it shows

Everything here ran on the review VM: 4 virtual CPUs, no GPU, torch 2.15.0 CPU build. None of it is a measurement of the target host and none of it is a strength claim.

| Check | Report | Result |
|---|---|---|
| Simulator tests | `sim_tests.json` | 153 tests, 153 pass, 0 skipped |
| v10 tests | `v10_tests.json` | 47 tests, 47 pass, 0 skipped |
| Split lock | `python3 -m tank.v10.splits --check` | consistent |
| Smoke training | `v10_smoke_train.json` | 3 iterations, 5,034 decisions, 25 matches, 3.3 s, 0 errors, 0 learner faults. Plumbing only. |
| Bounded learning-signal run | `v10_signal_run.json` | From random initialization on smoke seeds: 37 iterations, 721,660 decisions, 1,320 matches, 737 s on 3 workers. Stars per seat 0.55 → 3.61, kills 0.62 → 1.99, deaths unchanged at 2.70. Paired against its own initialization on 60 smoke seeds with three `controller` bots: place 3.654 against 3.979, difference −0.325, standard error 0.047. |
| Export check on those weights | `v10_export_check.json` | 481,394 bytes. 24 matches, 5,730 calls: 0 faults, 0 exceptions, 0 forfeits. Exported file equals the training front end on 5,730 of 5,730 calls and equals itself under QuickJS on 5,730 of 5,730. 1,484 injected malformed observations: 0 throws, 0 illegal packets. Local QuickJS 1.07 ms per call (p99 1.35, max 1.82). |
| Quick benchmark | `v10_bench_review_vm_quick.json` | Rollout 3,391 / 5,015 / 7,502 decisions per second at 1 / 2 / 4 processes with random weights; 61% of rollout time is the JS round trip. `target_host` is false. |

How to read the learning-signal run: the loop moves a random policy in the direction of the reward (it collects stars and gets kills it did not before, and places measurably better than its own starting point). It still places 3.65 of 4 against the weakest anchor, having learned nothing about survival. It is evidence that the gradient reaches the policy through the JavaScript front end and back, not that the design works. The weights are not committed and the export is marked `smoke_run`, `submit: no`.

## 4. Determinism

Given a seed and a worker count, rollouts are bit-reproducible: results are ordered by seed, not by finishing order. Matches are dispatched in batches of four per worker, so a different worker count plays a different number of matches per iteration and is a different run. The update is bit-reproducible on CPU with one torch thread, which is how the tests run it (same seed → same weights, with 0 and with 2 workers; resume → same weights as an uninterrupted run). With several threads the embedding-sum gradient is accumulated in thread order and the actor differs in the ninth decimal after one update. CUDA determinism has not been examined.

## 5. Budgets

Official limits (text, section 9): initialization 2.0 s, 0.2 s per call, 10 s per seat per match, 4 MiB source. `export.py` applies project limits of 2 MiB, 5.0 s per seat, 50 ms per call and 1.0 s initialization after multiplying local QuickJS time by 4.8. That factor is carried over from the scripted line (×3.2 seen on two forfeited matches of another file, ×1.5 margin). It has not been measured for v10. With it, the smoke export projects to 3.34 s per seat and 8.8 ms for the worst call. A TEST-slot timing probe is the only way to measure it and has not been approved.

## 6. Unresolved

Simulator (detail in `SIM_SPEC.md` section 5 and `SIM_PARITY.md` Limits):

1. The engine revision behind the official text is not published. Full state and observation parity is shown on 30 replays of 2026-10-16; on 76 exports of 2026-11-06 to 2026-11-09 only map, spawn, observation format and the seat's own mechanics can be checked, and they agree.
2. Implementation choices with no official evidence either way: which cell a shell occupies for visibility when between cells (`shell_cell`), the tie order of the respawn search (`respawn_order`), the retry count of crate placement.
3. Rules taken from the text and never seen in data: swapped-position shell clash, pierce at a mixed corner, a bomb covering only the start cell of a moving tank, respawn away from the spawn cell, more than 12 visible shells, `out_of_bounds` and `bomb_cooldown` rejections, a shared first rank, map sizes other than 21. The boost free turn is confirmed from frames only.
4. The published outcomes of the section 11 examples cannot be reproduced, because the official local opponents are not published.
5. The platform's `Math.random` stream and CPU speed are unknown.

Training:

6. No GPU has run this code. Every sizing in `config.json` and `config.probe.json` (workers, decisions per iteration, minibatch, critic size) is an assumption until `bench.py` is run on the RTX 4080.
7. The capacity probe and the sparring clones are not implemented.
8. Hyperparameters are the design's initial values. The one observation so far is that KL stayed well under its target at the learning-rate cap on CPU.
9. Whether an 84k-parameter option scorer can reach sc45 is the open question the stages exist to answer.

## 7. Prerequisites before Stage 1

1. Approval to use the RTX 4080 host (none was used here).
2. `pip install -r tank/v10/requirements.txt` with a CUDA build of torch; Node 20 or newer.
3. `python3 -m tank.v10.bench --out runs/bench.json` on that host, committed with the host description; set `rollout.workers` and the critic size from it.
4. Both test suites and `python3 -m tank.v10.splits --check` on that host.
5. Separate approval for any TEST-slot timing probe and for any submission. Neither is part of this work.
