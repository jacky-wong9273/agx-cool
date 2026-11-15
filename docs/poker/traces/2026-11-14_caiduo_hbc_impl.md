# 財多身子弱: the hierarchical BC trainer

**No fit was started. No GPU job was started. Nothing was tipped.** This note is the implementation of paradigm `caiduo-hbc-line-v1`. The sealed protocol is still `2026-11-14_caiduo_hbc_line.json`. The why and the feature layout are still `docs/poker/CAIDUO_HBC_LINE.md` (PR #217, head `da32831c8261617b629d35131667b7b592b22df9`). Those two files and the paradigm trace are unchanged. The 54-job split is unchanged.

## Why

PR #217 sealed the paradigm and stopped before a trainer. The note says "No trainer is added here." A person could not check out that branch and run the fit. The trainer has to exist on its own branch, follow the sealed recipe, and leave the 90% bar where it is: at least 7055/7838 and 1632/1813 exact requested actions, and 0 legality faults. 7054/7838 and 1631/1813 still fail.

## What

`poker/caiduo_hbc` is that trainer. It does not edit `poker/runscript.js`, does not call `scripts/submit.sh`, and does not checkout `train/tank-v10`.

The host submit is one line, from the poker tree on the GPU node:

```bash
cd ~/poker && mkdir -p runs/slurm && sbatch poker/caiduo_hbc/train.sbatch
```

`poker/caiduo_hbc/train.sbatch` is a real file, not a symlink. It copies the locked gpu2gate1 header from `docs/TRAINING_SBATCH.md` on `train/tank-v8.12` at `561ba1df2f5361c3a72d31e7d39b1da27ef4a3e5`: partition `batch`, then `. $HOME/anaconda3/etc/profile.d/conda.sh` and `conda activate base`. Time is two hours so the 54-file fetch, G0, and the replay check fit around the 30-minute gradient ceiling. Inside the job it cds to `poker/caiduo_hbc` the way the v10 reference cds to `poker/poker/v10`, sources `deps.sh` (cu124 torch when the active interpreter has no CUDA build, then a re-check), fetches and hash-checks the 54 files, runs G0, then the fit. The fit does the nvidia-smi yield, the 0.25 memory cap, training, G1, G2, and G3 once after G2. Anaconda `base` is the runtime. The tank tree is still refused.

Data and checkpoints are outside the git checkout, outside `tank/`, and outside `poker/v10/runs/`. The 54 files stay out of git. A finished run keeps `last.pt` and `best.pt` in the run directory and deletes the optimizer state.

G0 hashes every file and parses decision JSON for train and inner only. It aborts unless the counts are 13658 / 3877 / 7838 and the original four are 1813. The train process receives a train manifest. The inner process receives an inner manifest and a checkpoint. They are separate OS processes and do not share a shuffle buffer. G3 is a third process. It runs only after G0, G1, and G2 pass, and only once: `g2_pass.json` binds the checkpoint sha256, and `g3_started.json` is created exclusively before any holdout decision is parsed.

The label is the requested action. Applied actions are scored beside it. The type head is masked at −1e9. Bet and raise `to` is `floor(raw + 0.5)` inside `[minRaiseTo, maxRaiseTo)`. The loss is masked cross-entropy plus BCE-with-logits on the requested size. fp32, AdamW, seed 20261114, cosine learning rate from 3e-4 at epoch 1 to 3e-5 at epoch 40, batch 256, at most 40 epochs, grad clip 1.0, patience 5 on inner exact requested action with a 0.005 minimum gain. An epoch with a legality fault is ineligible. Before the first gradient the process reads `nvidia-smi`, exits if a command contains `tank.v10`, `poker/v10/train`, or `poker.v10`, and sets `torch.cuda.set_per_process_memory_fraction(0.25)`. It does not kill the other process and does not set exclusive mode.

`recent` on the official export is not an action token. G0 drops it when `rotationHand == 1` or when any key is outside `{seat, player, street, type, to, position}`, and it records the key set. The recent flag turns on for the whole model only when a train or inner decision keeps such a token, and that decision is made before the first gradient. Holdout rows do not choose the flag. With the flag off the parameter count is 77415. A count outside 70000–90000 aborts.

The opponent block is the five player ids after `me.player`, modulo 6. `players[i].seat == i` on the export, and the hero's array index is `me.seat`. Walking array indexes from `me.player` would put the hero in the opponent block, because `me.seat` and `me.player` differ on most decisions. `me.seat` is not a feature. The export seat remains `me.player`.

The replay check reads train and inner public replays only, before the first gradient. It compares the observation's public action list and board to `agx.public-replay.v1` events when that body is a list of acts with `seat`, `player`, `street`, `action`, and `to`. Any other shape is recorded and skipped. Showdown holes are not read. Holdout replays are not requested.

CPU smokes live in `poker/caiduo_hbc/tests/test_smoke.py`. They use synthetic exports. They do not need the 4080 or the 54 files.

A local G0, with the 54 files kept outside git, passed: 13658 / 3877 / 7838 decisions, original four 1813, `label_illegal` 0, holdout decisions parsed 0, `recent_flag` false. Every train and inner `recent` object was dropped. The only key set was `board`, `hand`, `shown`, `winners`. Observation `rules` was `rsi-poker-4.0` on all 17535 discovery decisions. `me.seat == me.player` on 2936 of those decisions. The opponent player-id walk matched `(me.player + k) % 6` on all 17535, and the hero was not in the block. One train replay, job `0dd86d72-7d61-4793-b4af-89f0db93b561` seat 2, matched all 487 public action lists and boards. No gradient was taken. No GPU job was started. Nothing was tipped.
