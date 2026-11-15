# 財多身子弱 hierarchical behavior cloning

Runnable trainer for the sealed paradigm `caiduo-hbc-line-v1`. The protocol is `docs/poker/traces/2026-11-14_caiduo_hbc_line.json`. The why and what are `docs/poker/CAIDUO_HBC_LINE.md` (PR #217, head `da32831c8261617b629d35131667b7b592b22df9`). If this README and the JSON disagree, the JSON wins.

This checkout is the implementation branch. It is not `train/tank-v10`. The fit does not edit `poker/runscript.js` and does not post a tip.

## What the job runs

One-layer GRU over the current hand's public action list, a six-way legal type head, and a size head that emits integer `to` in `[minRaiseTo, maxRaiseTo)`. The label is the requested action. Applied actions are scored and are not the label.

The sbatch job checks that `agx_cool_api_key` is set and does not print it. It then installs numpy and a CUDA 12.4 torch wheel when conda base is missing them or torch is not a CUDA build, and exits if `import torch` fails or `torch.cuda.is_available()` is false after that install. That is the same re-check tank v10 added after conda base raised `ModuleNotFoundError: No module named 'torch'` (PR #218, `486e22fa6ca09f76c5bf4f24d4073483a1eea04e`). Node and quickjs are not installed. The job then fetches the 54 account-key `training.jsonl` files, hashes them, and runs G0 before any gradient. Counts are 29/8/17 jobs and 13658/3877/7838 decisions, with the original four at 1813. Holdout decision rows stay unparsed until G3, and G3 runs once, only after G1 and G2 pass. G3 still requires 7055/7838 and 1632/1813 exact requested actions and 0 legality faults.

Before the first gradient the fit reads `nvidia-smi` and exits if a process command contains `tank.v10`, `poker/v10/train`, or `poker.v10`. It does not kill that process and it does not set exclusive mode. It calls `torch.cuda.set_per_process_memory_fraction(0.25)` and exits if that reservation cannot be made. The gradient ceiling is 30 minutes. Checkpoints are `$HOME/caiduo-hbc/runs/first-fit` (`last.pt` and `best.pt` only), outside the git tree, outside `tank/`, and outside `poker/v10/runs/`.

Official `recent` objects are not action tokens. They are dropped and the key set is recorded, so the first fit uses the 77415-parameter net unless a train or inner decision actually keeps `recent`. The opponent block is the five player ids after `me.player`, modulo 6. `me.seat` is not a feature.

The job reads `agx_cool_api_key` from the environment and does not print it. HTTP 429 waits for the server's `retry-after` and tries again.

## Submit

On the GPU node the poker tree is `~/poker` and this trainer is `~/poker/poker/caiduo_hbc`. The sbatch file follows the locked gpu2gate1 header: partition `batch`, Anaconda `base`, and logs under `runs/slurm/`.

Submit when the 4080 is not already running tank. The job also exits, without killing anything, if `nvidia-smi` shows `tank.v10`, `poker/v10/train`, or `poker.v10`.

```bash
cd ~/poker && git fetch origin cursor/caiduo-hbc-trainer-e281 && git checkout cursor/caiduo-hbc-trainer-e281
cd ~/poker && mkdir -p runs/slurm && sbatch poker/caiduo_hbc/train.sbatch
```

## Smoke tests

CPU tests use synthetic exports. They do not need the 4080 or the 54 files:

```bash
python -m unittest poker.caiduo_hbc.tests.test_smoke
```
