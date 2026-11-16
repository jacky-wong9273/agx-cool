# Why: 財多身子弱 history-light checkout, 2026-11-16

Source tree: `c0cf0af1008904be739168b45c19b3065a6a4dc4` on `cursor/caiduo-hbc-sealed-data-c8ad` (PR #220, unmerged). That commit vendors the 54 sealed projections on top of the trainer at `552cde29c63af3dba95a82d36ad171cddba4be6a` (PR #219). No sbatch was submitted. No GPU was started. Nothing was tipped. `poker/runscript.js` was not edited.

## What was heavy

The tip tree is 974 files and 1961514726 bytes (1961.51 MB). `docs/tank` is 1905379309 bytes (1905.38 MB). `tank/` is 5569664 bytes. Earlier poker code (`poker/v8`, `v9`, `v10`, baselines, and `runscript.js`) is 2589659 bytes. The sealed projections that training does use are 44491467 bytes (44.49 MB), 54 `jsonl` files. A checkout of the PR branch still downloads the tank trace archive because those files are in the tip. The training branch has to have no parent, and its tip has to leave them out.

## What training actually opens

`train.sbatch` runs `deps.sh`, then `python -m poker.caiduo_hbc fetch`, `g0`, and `fit`. `protocol.py` loads `docs/poker/traces/2026-11-14_caiduo_hbc_line.json` and refuses a hash other than the lock in `sealed.py`. Fetch copies `poker/caiduo_hbc/data/{job_id}_seat{seat}.jsonl` when the sealed sha256 matches, and the sbatch does not pass `--refresh`. The tests also open `docs/poker/CAIDUO_HBC_LINE.md`, `docs/poker/traces/2026-11-14_caiduo_hbc_line.md`, and `docs/poker/traces/2026-11-15_caiduo_hbc_sealed.json`. The package does not import `tank` or `poker.v10`. The strings `tank.v10` and `poker/v10/train` are a GPU-occupancy refusal, not an import.

# What: 財多身子弱 history-light checkout, 2026-11-16

Kept 98 source files, 44882279 bytes (44.88 MB), plus the checkout README, this note, and `docs/TRAINING_BRANCHES.md`. Dropped 876 files, 1916632447 bytes (1916.63 MB).

Kept source groups:

| Group | Files | Bytes | Why it stays |
| --- | ---: | ---: | --- |
| `poker/caiduo_hbc/data` | 56 | 44491467 | 54 sealed training projections, plus the data README and gitignore |
| `poker (shipping and baselines)` | 1 | 67 | `poker/__init__.py` only. `runscript.js` and the baselines were dropped |
| `docs/poker (other)` | 3 | 122994 | CAIDUO_HBC_LINE.md (hashed by the protocol test), MODEL.md, REPORT.md |
| `docs (archive logs)` | 1 | 1109 | RULES.md |
| `poker/caiduo_hbc (trainer)` | 27 | 172238 | trainer, sbatch, deps, preflight, tests |
| `docs/poker/traces caiduo` | 8 | 94282 | sealed paradigm JSON (hashed by the trainer) and this line's notes |
| `(root)` | 2 | 122 | .gitignore and .gitattributes |

Dropped groups:

| Group | Files | Bytes |
| --- | ---: | ---: |
| `docs/tank` | 444 | 1905379309 |
| `tank` | 320 | 5569664 |
| `docs/poker/traces (earlier)` | 29 | 2375101 |
| `poker/v8 v9 v10` | 62 | 1383716 |
| `poker (shipping and baselines)` | 4 | 1205876 |
| `docs/poker (other)` | 11 | 305058 |
| `docs (archive logs)` | 4 | 408514 |
| `(root)` | 1 | 3222 |
| `scripts` | 1 | 1987 |

## Residual risks

- `docs/poker/MODEL.md` and `docs/poker/REPORT.md` are the source bytes. They still cite readonly snapshots that are not in this tree. They were not edited. The poker LIVE GUI-MOCK-1 v11 hash `94f279a8…` is not in this source tree, and this cut does not write it.
- `poker/runscript.js` is not here. The sbatch does not post and does not edit it. Do not tip from this branch.
- `docs/TRAINING_SBATCH.md` is not in the source commit. The locked partition and conda lines are in `poker/caiduo_hbc/train.sbatch` itself.
- Checks on this cut, with no GPU job and no torch install: `load_protocol()` matched the sealed hash and the 29/8/17 split. `test_sealed_data` and `test_deps` ran 12 tests. Staging the 54 files reported `fetched 0`. Tests that construct `LineNet` import torch and were not re-run. Torch is installed on the GPU by `deps.sh`, not vendored.
- A `--single-branch --depth 1` clone of this branch is 46 MB (`du -sh`). The same clone of `c0cf0af1` is 2.0 GB. The 46 MB is the sealed projections.
- The fit's GPU refusal looks for the substrings `tank.v10`, `poker/v10/train`, and `poker.v10` in another process's command line. Those trees are not on this branch. The check still works.
