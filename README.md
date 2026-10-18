# train/tank-v8.9

Tank v8.9 (three trunks, no warm, dense points-rank). Branched from `train/tank-v8.8` @ `31484ec`. Copy `tank/` and run `tank/v8.9/train.sbatch` or `bash tank/v8.9/run.sh --full`.

`tank/v8` is a symlink to `tank/v8.9` so `python -m tank.v8.train` keeps working.
`--full` is curriculum v89. `--curriculum v88` is the previous plan. Checkpoints default to `tank/v8.9/exports/`.
This branch has no poker trainer. Do not merge into `main`. Not a tip. Do not start `--full` on a GPU from this note.
