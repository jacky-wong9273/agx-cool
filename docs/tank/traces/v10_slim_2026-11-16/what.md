# What: tank v10 history-light checkout, 2026-11-16

Kept 156 source files, 2001698 bytes (2.00 MB), plus the checkout README, this note, and `docs/TRAINING_BRANCHES.md`. Dropped 861 files, 1916213464 bytes (1916.21 MB).

Kept source groups:

| Group | Files | Bytes | Why it stays |
| --- | ---: | ---: | --- |
| `tank/scripted (except locked opponents)` | 9 | 188039 | only the locked opponent scripts were kept; this row's kept bytes are those scripts |
| `docs/tank (other)` | 9 | 407342 | MODEL, REPORT, the v10 design notes, and SEED_REGISTRY.json (the pipeline test reads every base) |
| `docs/tank/traces/v10_*` | 56 | 439220 | this version's why/what and measurement JSON |
| `docs (archive logs)` | 2 | 5332 | RULES.md and TRAINING_SBATCH.md, which the sbatch header cites |
| `tank/v10` | 38 | 371751 | probe, train, deps, preflight, export, split lock, configs, tests |
| `tank/sim` | 29 | 292001 | imported by v10; stamp, engine hash, and sim tests |
| `docs/tank/official` | 7 | 252546 | sim tests and conformance open tank.en.md; the snapshot stays with it |
| `tank/baselines` | 4 | 45355 | split-lock anchors and holdout, and the stamp's reference tables |
| `(root)` | 2 | 112 | .gitignore and .gitattributes |

Dropped groups:

| Group | Files | Bytes |
| --- | ---: | ---: |
| `docs/tank/traces (earlier cycles)` | 421 | 1904910537 |
| `tank/v8*` | 209 | 3874729 |
| `docs/poker` | 42 | 2773079 |
| `poker` | 66 | 2589592 |
| `tank/scripted (except locked opponents)` | 96 | 1405548 |
| `docs/tank (other)` | 19 | 190263 |
| `docs (archive logs)` | 4 | 408514 |
| `tank (shipping files)` | 2 | 55993 |
| `(root)` | 1 | 3222 |
| `scripts` | 1 | 1987 |

The numbers are uncompressed blob sizes of the source tip. `audit.json` beside this file is the same table plus the kept paths and their blob ids.

## Residual risks

- Corpus replay tests skip on this orphan. `tank.sim.corpus` still names older commits, and the tests skip when those commits are absent. Preflight does not read that corpus. Fetching the commits would put the archive back in the clone. The replays stay on `main`.
- `docs/tank/MODEL.md` and `docs/tank/REPORT.md` are the source bytes. They still name earlier trace paths that are not in this tree. They were not edited, so the LIVE hashes in them are unchanged. Those dumps stay on `main`.
- `docs/tank/traces/v10_sbatch_2026-11-14/what.md` still says to check out `cursor/tank-v10-sbatch-7aa9`. That sentence is the record of 2026-11-14. The light checkout is this branch. See `docs/TRAINING_BRANCHES.md`.
- `tank/scripted` Python, the search that produced the locked opponents, is not here. The opponent scripts and their lock hashes are here. Regenerating a candidate belongs on `main`.
- `tank/runscript.js` is not here. Export writes a new file under the run directory. Do not tip from this branch.
- `stamp.check(play=True)` needs Node and the kept opponent scripts. It does not need the dropped traces. `deps.sh` still installs numpy, quickjs==1.19.4, a cu124 torch, and Node 20+ on the GPU. Those wheels are not vendored.
- Checks on this cut, with no GPU job and no torch install: `python3 -m tank.v10.splits --check` matched every lock hash, including sc45 `15409f8c…` and sc51 `60632ebb…`. `python3 -m unittest` on `tank.sim.tests` ran 169 tests in 46 seconds, including `stamp.check(play=True)` under Python 3.12.3 and Node v22.23.4, the versions named in `VALIDATED.json`. `tank.v10.tests.test_job` ran 25 tests. v10 tests that import torch were not re-run. `VALIDATED.json` was not rewritten.
- A `--single-branch --depth 1` clone of this branch is 3.1 MB (`du -sh`). The same clone of `486e22fa` is 1.9 GB.
