# Why: tank v10 history-light checkout, 2026-11-16

Source tree: `486e22fa6ca09f76c5bf4f24d4073483a1eea04e` on `cursor/tank-v10-sbatch-7aa9` (PR #218, unmerged). Base of that PR: `train/tank-v10` at `0edd34936ed59b7628e5bd900d6007c6a12f591e`. No sbatch was submitted. No GPU was started. Nothing was tipped. `tank/runscript.js` and `poker/runscript.js` were not edited. `tank/sim/VALIDATED.json` was not restamped.

## What was heavy

The tip tree is 1017 files and 1918215162 bytes (1918.22 MB). `docs/tank/traces` from earlier cycles is 1904910537 bytes (1904.91 MB), 421 files. Poker on the same tip is 5362671 bytes. `tank/v8` through `tank/v8.7` are 3874729 bytes. A depth-1 clone still checks out the tip, so deleting those paths in a descendant of `main` does not make `~/tank` light. The branch has to have no parent.

## What training actually opens

`probe.sbatch` and `train.sbatch` run `tank.v10` deps, bench, probe, preflight, train, evaluate, and export. That package imports `tank.sim` (`arena`, `jshost`, `match`, `packet`, `rules`, `stamp`). Preflight calls `stamp.check`, which hashes the seven engine files named in `VALIDATED.json` and plays four reference tables. The split lock hashes eleven anchors and two holdouts. Those JavaScript files are opponents, not previous neural trainers. `tank/v10/tests/test_pipeline.py` reads `docs/tank/SEED_REGISTRY.json` and `tank/sim/tests/fixtures/official_maps.json`. The simulator tests read `docs/tank/official/tank.en.md`. v10 does not import `tank.scripted`, `tank.v8*`, `tank/runscript.js`, or `poker`.

LIVE opponent bytes were copied, not rewritten: `tank/scripted/candidates/sc45.js` is sha256 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, and `sc51.js` is sha256 `60632ebb03a05551d06412022a629cc1e3f6b667d641f2257db9f34e68d5dc3f`.
