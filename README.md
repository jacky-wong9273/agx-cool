# Tank v10 training checkout

This branch is the tank v10 probe and train line only. The commit has no parent, so a clone of this branch does not download earlier tank versions, poker, or the trace archive on `main`.

The trainer bytes are from `486e22fa6ca09f76c5bf4f24d4073483a1eea04e` (`cursor/tank-v10-sbatch-7aa9`, PR #218). They were copied. The training logic was not rewritten.

`~/tank` is the repo root the sbatch files use. The clone flags are in `docs/TRAINING_BRANCHES.md`. After the checkout is this branch:

```bash
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/probe.sbatch
```

Stage 2 is a second submit, and only after the learning gate has passed:

```bash
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/train.sbatch
```

Do not merge this branch into `main`. Do not merge `main` into this branch. Do not tip. `main` remains the archive. The cut is recorded in `docs/tank/traces/v10_slim_2026-11-16/`.
