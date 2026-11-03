# train/poker-v11

Poker v11 only. Copy `poker/` and train from `poker/v11` (start with `pilot_m7.sbatch`; see `poker/v11/README.md`).

Frozen opponents, including the pinned MAIN v10, live in `poker/v11/frozen/`. Training outputs belong in `poker/v11/runs/`.
The v10 tree and its 20M run data stay on `train/poker-v10`.
This branch has no poker v9nn tree and no tank trainer.
Do not merge into `main`.
