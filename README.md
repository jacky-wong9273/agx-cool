# 財多身子弱 HBC training checkout

This branch is the 財多身子弱 hierarchical BC line only. The commit has no parent, so a clone of this branch does not download tank, earlier poker versions, or the trace archive on `main`.

The trainer and the 54 vendored sealed projections are from `c0cf0af1008904be739168b45c19b3065a6a4dc4` (`cursor/caiduo-hbc-sealed-data-c8ad`, PR #220, which includes the trainer from PR #219 at `552cde29c63af3dba95a82d36ad171cddba4be6a`). They were copied. The training logic was not rewritten.

`~/poker` is the repo root the sbatch file uses. The clone flags are in `docs/TRAINING_BRANCHES.md`. After the checkout is this branch:

```bash
cd ~/poker && mkdir -p runs/slurm && sbatch poker/caiduo_hbc/train.sbatch
```

Do not merge this branch into `main`. Do not merge `main` into this branch. Do not tip. `main` remains the archive. The cut is recorded in `docs/poker/traces/2026-11-16_caiduo_hbc_slim.md`.
