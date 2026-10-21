# train/tank-v8.9

Tank v8.9 (three trunks, no warm, dense points-rank). Branched from `train/tank-v8.8` @ `31484ec`. Copy `tank/` and run `tank/v8/train.sbatch` or `bash tank/v8/run.sh --full`. `tank/v8/train.sbatch` ships as a real file in `tank/v8` on train branches (Jacky 2026-10-21), not a symlink.

`tank/v8` is the package directory, so `python -m tank.v8.train` imports it directly.
`--full` is curriculum v89. `--curriculum v88` is the previous plan. Checkpoints default to `tank/v8/exports/`.
This branch has no poker trainer. Do not merge into `main`. Not a tip. Do not start `--full` on a GPU from this note.
