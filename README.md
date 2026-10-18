# train/tank-v8.8

Tank v8.8 only (ability-scale charges, 50000-round curriculum). Copy `tank/` and run `tank/v8.8/train.sbatch`
or `bash tank/v8.8/run.sh --full`.

`tank/v8` is a symlink to `tank/v8.8` so `python -m tank.v8.train` keeps working.
Checkpoints default to `tank/v8.8/exports/`.
This branch has no poker trainer and no older tank revision.
Do not merge into `main`. Not a tip.
