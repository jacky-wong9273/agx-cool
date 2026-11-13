# What

Code: `tank/sim/` (new simulator), `tank/v10/` (training, evaluation, export, benchmark, splits, tests). Docs: `docs/tank/SIM_SPEC.md`, `SIM_PARITY.md`, `V10_IMPLEMENTATION.md`, `docs/tank/official/` (the official text as retrieved, with URLs, time and hashes). `docs/tank/SEED_REGISTRY.json` gains the five v10 streams.

Not changed: `tank/runscript.js`, `poker/`, `tank/scripted/` (including the frozen engine), live weights, MAIN and TEST. No submission, no tip, no merge, no GPU job, no TEST-slot probe. No trained v10 weights exist.

| File | What it records | Headline |
|---|---|---|
| `official_docs.json` | URLs, retrieval times, sizes, sha256, headers of the official text | `tank.en.md` 58,252 bytes, sha256 `805bba04…`, last modified 2026-11-11 |
| `sim_tests.json` | simulator unit suite | 153 tests, 153 pass |
| `sim_parity.json` | differential against 30 official replays and 26 exports, maps and supplies from the seed | 30,487 ticks, 0 differ; 5,973 observations, 0 differ |
| `sim_knockouts.json` | the same run with one behaviour changed at a time | 10 alternatives break the corpus, 5 do not |
| `sim_exports.json` | 76 later official exports without replays: map, spawn, format, solo replay | 76 of 76 maps and spawns; 26,736 calls, 0 unexplained |
| `sim_conformance_s11.json` | the two example strategies of section 11 | interface passes; published outcomes not reproducible |
| `v10_tests.json` | v10 unit suite | 47 tests, 47 pass |
| `v10_smoke_train.json` | 3-iteration CPU smoke of the trainer | 5,034 decisions, 0 errors |
| `v10_signal_run.json` | bounded CPU run from random initialization, with a paired comparison against its own initialization | 721,660 decisions; place 3.654 against 3.979 on 60 smoke seeds |
| `v10_export_check.json` | export of those smoke weights and its checks | equal on 5,730 of 5,730 calls under Node and QuickJS; marked `smoke_run`, not to be submitted |
| `v10_bench_review_vm_quick.json` | quick benchmark on the 4-vCPU review VM | `target_host` false; no GPU figure |

All v10 runs used the `smoke` stream (124,000,000), which is never evidence. The `validation` and `test` streams are untouched. The run weights and the exported file are not committed; their sha256 are in the reports.

Reproduce: `docs/tank/SIM_PARITY.md` (simulator reports) and `tank/v10/README.md` (v10 checks).
