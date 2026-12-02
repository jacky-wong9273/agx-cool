# Why this MAIN tip

Jacky, in the Tank Game Expert chat at 17:24:43 HKT Asia/Hong_Kong on 2 Dec 2026, said: "Finetuning is completed with claude's version, in C:\Users\jackywong\Projects\~\tank-v10-seat\runs. Check the content and tip to main."

The usual MAIN bar was then reported as not met. There is no 1200-seed `val_vs_league.json`. The only play comparison is the job's 200-dev-seed screen. Jacky was told that and asked to run the confirmatory evaluate first.

Jacky, same chat, 17:31:27 HKT Asia/Hong_Kong on 2 Dec 2026, after that warning: "Directly tip."

This receipt posts official MAIN only. TEST was not posted. Poker was not posted. Git main was not merged. This receipt was left open.

## The bar this tip skips

The usual confirmatory bar is 1200 validation seeds, calibration pool, `ub` < 0 versus league weights `a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4`. `finetune.json` records that command under `confirm`. It was not run. There is no `val_vs_league.json`. This receipt does not claim a 1200-seed pass, a live official G2 or Stage 4 result, or that this export is proven better than the live MAIN v12 it replaced.

## What the 200-seed screen actually is

Job 146788 trained three epochs and stopped on `holdout_plateau`. Holdout-gain ranking named best epoch 1. The play screen then chose among those three epochs and kept epoch 2, the one with the lowest paired dev delta. Choosing the best of three is biased toward luck. The screen's own reading says so: exploration, not the confirmatory bar.

Kept epoch 2, 200 calibration-pool dev seeds, clean (0 errors, 0 faults, 0 forfeits, 0 host restarts):

- delta −0.0125 (candidate mean place minus league mean place)
- se 0.015219293164339483
- ub +0.01253573725533845
- lb −0.03753573725533845
- place 1.09375 versus 1.10625
- win rate 0.91375 versus 0.90375
- mean points 36.48125 versus 36.02

The upper bound is above 0. The point delta is below 0. That is not a 1200-seed `ub` < 0 result. Epoch 1 on the same 200 seeds had delta +0.02875 (ub +0.05385819361133551). Epoch 3 had delta +0.0025 (ub +0.02723520189492423). Both were clean. Epoch 2 won the screen because its delta was the lowest and was below 0.0.

Holdout gain after epoch 1 was 0.0010974783741470795, the best of the three. Epoch 2's holdout gain was 0.0006874543157032145. Holdout NLL moved from 0.3848912328079857 before training to 0.3878994227833348 at the holdout-gain best epoch. The play screen, not the holdout-gain rank, selected the weights that were exported.

## Why this file

The export is the epoch-2 weights, loadout boost, mode argmax. Weights sha256 `582b829e8d58b86c909a178518059e4f24ff5ec42349c38181dfdaf8b4a9215a`, equal to `weights/epoch_2.bin`. `trained_decisions` 2000194298 = base 2000107094 + 87204 fine-tune rows. The base weights are the live MAIN v12 league file `a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4`. The trace code hash `0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe` is the live MAIN export that played the 231-match trace. It is not the hash of this fine-tune export.

Job 146788 started at 16:55:50 HKT on 2 Dec 2026 on gpu-4080-402 (NVIDIA GeForce RTX 4080 SUPER). Objective advantage. Data `docs/tank/traces/2026-12-01_08hkt`: 231 official MAIN v12 matches, 185 train and 46 holdout. Verdict `candidate`. The trainer tree was unmerged PR #246 at `71d5d7c9d04b2152f32fd2e1f1b33259068bac50`. This receipt branch starts from git main `bf7f57c370a27b06306fcccabb8b688919493db5` and does not start from that tree.

Export gates passed on the recorded check. Projected seat CPU 2.326 s, worst call 24.214 ms, init 0.281 s, against the written bars 5.0 s, 50.0 ms, and 1.0 s. Those bars are unchanged. No waiver.

No other export was posted. The league v12 file, the first fly, the warm fly, the observe export, and the wall export stay off this tip.
