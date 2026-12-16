# What: follow-up remeasured on 2026-11-13

Base: `train/tank-v10` at `df0f9f807e9f2f09170c15d1834827cfa44d06f5`. Host: review VM, 4 virtual CPUs, no GPU, Python 3.12.3, torch 2.15.0+cpu, Node v22.23.4. Finished `2026-11-13T12:47:32Z`. No weights from these runs are committed. v10 is code only and untrained.

## Recovered, then re-run

Recovered from the interrupted session, not rewritten from the design: `tank/sim/stamp.py`, `validate.py`, `ledger.json`, the stamp tests, and the edits to the simulator's parity, exports and unit tests; `tank/v10/clones.py`, `fit.py`, `guard.py`, `preflight.py`, `probe.py`, `tests/test_construct.py`, and the edits to `agent.js`, the trainer, the export and the configs. `docs/tank/official/2026-11-13_1042Z/` is the snapshot from that session. A fetch on this VM at `2026-11-13T11:56:10Z` returned the same bytes; `SOURCE.json` records the recheck. `V10_IMPLEMENTATION.md` was recovered and then edited so section 3.1 matches the files below.

The place comparison in the capacity probe is the number that does not match the interrupted session's transcript. This file uses the run below.

## Checks

| Check | Result | File |
|---|---|---|
| Simulator validation | Passed. Stamped `2026-11-13T12:20:29Z`. Engine sha256 `0eee3c6f63aa11058b41a49bca674da87d2859e49676ee12543c7791e3f841a2`. 74 replays, 77,653 ticks, 0 differ. 70 packet exports, 18,667 observations, 0 differ. 235 exports alone, 56,558 calls, 0 unexplained. Ledger 64 rules, problems []. | `sim_validation.json`, `tank/sim/VALIDATED.json` |
| Simulator tests, after the stamp | 169 pass, 0 fail, 0 skip, 43.12 s | `sim_tests.json` |
| v10 tests | 72 pass, 0 fail, 0 skip, 77.38 s | `v10_tests.json` |
| Split lock | consistent, differs [] | `v10_splits_check.json` |
| Capacity probe | Gate passed. See below. 1,039.2 s. Weights not committed. | `v10_capacity_probe.json` |
| Own-sc1 clone | 285 exports, 0 rejected. 59 fit / 15 held out. Held-out agreement 0.0035 → 0.52 in 35.8 s. Usable. Weights not committed. | `v10_clone_exercise.json` |
| Smoke, resume, refusals | See below. | `v10_smoke_checks.json` |
| Preflight, no waivers | Probe and main configs: config, split lock, simulator, front end and export pass. Environment, benchmark and the missing gate fail. Nothing admitted. | `v10_preflight_review_vm.json` |
| Export of the 5-iteration smoke weights | 485,393 bytes. Gates passed. QuickJS 1.039 ms/call (p99 1.366, max 1.803). | `v10_export_check.json` |
| Cold start | Merged `agent.js`: 13 of 20 time out, all 13 with a rival in view. Fixed file: 0 of 20. | `v10_cold_start_regression.json` |
| Quick benchmark | 3,514.7 / 5,257.6 / 7,561.2 decisions per second at 1 / 2 / 4 processes. `target_host` false. | `v10_bench_review_vm_quick.json` |

Short index: `v10_followup_checks.json`.

## Capacity probe

Teacher sc45, sha256 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, 3 workers, train-stream tail. Fit rows 724,696, held-out rows 121,720, 0 errors. One-step exact coverage on the held-out rows: 0.9228. Fit from random initialization, 30 epochs, 760.4 s: held-out agreement 0.0067 → 0.9201 (hull 0.938, turret 0.9723, skill 0.9996), negative log-likelihood 4.2598 → 0.2888. Play on dev seeds 0–199, anchor pool, 800 matches per arm, 142.6 s: fitted actor place 1.82625, sc45 1.770, delta +0.05625, SE 0.04184, upper bound +0.12508, lower bound −0.01258. Faults 0. Gate `stage1_capacity` passed because the upper bound is under +0.15. The lower bound is negative, so the sample does not separate the two. The fitted weights are a diagnostic and are not an initialisation.

## Smoke identity

Three runs of `config.smoke.json` reach the same weights at the end of iteration 3: sha256 `80168e0edfcb8777040d6d5c3ee543b51d5e8b1b16f7d93be56b4636043bea48`, 5,034 decisions, 25 matches, 0 errors, 0 learner faults. A resume from there to 5 iterations matches an uninterrupted 5-iteration run: sha256 `93d2259923b187d8a09a653d0e16d9b8139eb8ce3d3e70e2098b490e255beb06`, 8,356 decisions, 36 matches.

Refused, each before a new checkpoint: a fresh start in a used directory; a resume whose PPO clip differs; a probe-stage run with no preflight; a main-stage run with no preflight. An `--accept-change` resume recorded the reason and continued one iteration. `clipfrac` on that iteration was 0, and the weights match the unchanged run at iteration 4 (`8cbec37c78864137…`).

The smoke evaluation (8 seeds, 32 matches per arm, 0 errors) makes `stage1_learning` read as not passed, and the note says why: a smoke run, 8 seeds, the smoke split.

## Still external

The engine revision is unpublished. Two switches no material decides: `pierce_mixed_corner` and `crate_tries`. Rules that rest on the text alone, the section 11 opponents, the platform `Math.random` stream, and the CPU factor of 4.8 are unchanged unknowns. No rival export format has been seen. CUDA and mixed precision have not executed. The dropped section 13 is recorded; this change does not say whether a simulator-trained entry is still intended.

## Next commands, not run here

On the RTX 4080, after `bench.py` and after `rollout.workers` and the critic are sized in the configs:

```
python3 -m tank.v10.bench --out runs/bench.json
python3 -m tank.v10.preflight --config tank/v10/config.probe.json --run runs/probe1 \
    --bench runs/bench.json --gate docs/tank/traces/v10_followup_2026-11-13/v10_capacity_probe.json
python3 -m tank.v10.train --config tank/v10/config.probe.json --run runs/probe1
python3 -m tank.v10.evaluate --candidate v10:runs/probe1/weights/latest.bin:shield \
    --reference js:tank/baselines/controller.js --split dev --seeds 200 --pool controller \
    --workers 8 --gate stage1_learning --run runs/probe1 --out runs/probe1/gate_learning.json
```

The gate file above is valid on that host only while `agent.js` and the stamped engine files are the ones it names. Re-running `probe.py` there is the better first check. Stage 2 stays behind both gates. No submission and no TEST-slot timing probe is part of this change.
