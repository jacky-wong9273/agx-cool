# train/tank-v8.7

Tank v8.7 only (staged star curriculum). Copy `tank/` and run `tank/v8.7/train.sbatch`
or `bash tank/v8.7/run.sh --full`.

`tank/v8` is a symlink to `tank/v8.7` so `python -m tank.v8.train` keeps working.
Checkpoints default to `tank/v8.7/exports/`.
This branch has no poker trainer and no older tank revision.
Do not merge into `main`.
