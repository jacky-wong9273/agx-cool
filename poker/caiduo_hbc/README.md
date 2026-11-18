# 財多身子弱 hierarchical behavior cloning

Runnable trainer for `caiduo-hbc-line-v3`. The job list, split, features, widths, schedule, and bars are still `docs/poker/traces/2026-11-14_caiduo_hbc_line.json` (`caiduo-hbc-line-v1`). The size map for this measurement is `docs/poker/traces/2026-11-18_caiduo_hbc_bb_offset/measurement.json`. The v2 log1p run stays recorded at `docs/poker/traces/2026-11-17_caiduo_hbc_size.json` and is not continued. The why and the feature layout of v1 are `docs/poker/CAIDUO_HBC_LINE.md` (PR #217, head `da32831c8261617b629d35131667b7b592b22df9`). The vendored projections are `docs/poker/traces/2026-11-15_caiduo_hbc_sealed.md`. If this README and those JSON files disagree, the JSON wins. v3 does not lower a gate and does not claim a pass.

This checkout vendors the sealed training files. It is not `train/tank-v10`. The fit does not edit `poker/runscript.js` and does not post a tip.

## What the job runs

One-layer GRU over the current hand's public action list, a six-way legal type head, and a size head that emits integer `to` in `[minRaiseTo, maxRaiseTo)`. The label is the requested action. Applied actions are scored and are not the label. The size head predicts an offset in big blinds: `raw = lo + offset_bb * level.bb`. The size penalty is the mean absolute value of that offset error. It is not v2's `log1p(|raw - target| / bb)` on a sigmoid fraction of the chip window, and it is not v1's BCE on that fraction. The size loss is stopped at the trunk: it trains `size_head` and does not back-propagate into the shared net. This is a measurement. It does not claim G2.

The 54 sealed public training projections live in `poker/caiduo_hbc/data`, one file per job, named `{job_id}_seat{seat}.jsonl`. Each sha256 is the value in the protocol. Counts are 29/8/17 jobs and 13658/3877/7838 decisions. The original four (1813 decisions) are the four holdout jobs with `in_original_holdout4`. `fetch` keeps a data-directory file whose hash and byte size already match, and replaces any other copy from that sealed tree. The default data directory is `$HOME/caiduo-hbc/data`, outside this checkout, because the job writes `fetch_log.json` and a replay cache beside the copies. A missing sealed file, or a sealed file whose sha256 does not match, exits with that fact. The locked sbatch runs with `agx_cool_api_key` unset and does not print it. `fetch --refresh` is the only download. The operator has to pass that flag, and the key has to be set, and it runs only for a file that still does not match after the sealed tree is checked. A file that already matches is not downloaded again.

The sbatch job installs numpy and a CUDA 12.4 torch wheel when conda base is missing them or torch is not a CUDA build, and exits if `import torch` fails or `torch.cuda.is_available()` is false after that install. That is the same re-check tank v10 added after conda base raised `ModuleNotFoundError: No module named 'torch'` (PR #218, `486e22fa6ca09f76c5bf4f24d4073483a1eea04e`). Node and quickjs are not installed. The job runs G0 before any gradient. Holdout decision rows stay unparsed until G3, and G3 runs once, only after G1 and G2 pass. G3 still requires 7055/7838 and 1632/1813 exact requested actions and 0 legality faults.

Before the first gradient the fit reads `nvidia-smi` and exits if a process command contains `tank.v10`, `poker/v10/train`, or `poker.v10`. It does not kill that process and it does not set exclusive mode. It calls `torch.cuda.set_per_process_memory_fraction(0.25)` and exits if that reservation cannot be made. The gradient ceiling is 30 minutes. Checkpoints are `$HOME/caiduo-hbc/runs/size-bb-offset-stopgrad` (`last.pt` and `best.pt` only), outside the git tree, outside `tank/`, and outside `poker/v10/runs/`. The fit refuses `$HOME/caiduo-hbc/runs/first-fit` and `$HOME/caiduo-hbc/runs/size-bb-v2`. Both directories already started a gradient.

Official `recent` objects are not action tokens. They are dropped and the key set is recorded, so this fit uses the 77415-parameter net unless a train or inner decision actually keeps `recent`. The opponent block is the five player ids after `me.player`, modulo 6. `me.seat` is not a feature.

Public `replay.json` is a consistency check on train and inner ids only, requested without an account key. When that GET fails and the key is unset, the fit reports the public failure and does not retry with a key. Holdout replays stay unread until G3.

## Submit

On the GPU node the poker tree is `~/poker` and this trainer is `~/poker/poker/caiduo_hbc`. The sbatch file follows the locked gpu2gate1 header: partition `batch`, Anaconda `base`, and logs under `runs/slurm/`.

The sbatch queues on partition `batch`. It does not assume the 4080 is free and it does not set exclusive mode. When the allocation starts, the fit still exits, without killing anything, if `nvidia-smi` shows `tank.v10`, `poker/v10/train`, or `poker.v10`.

This checkout does not start the job. Jacky copies the whole tree, including `.git`, onto the farm. The job does not `git pull` and it does not read `agx_cool_api_key`.

```bash
cd ~/poker && mkdir -p runs/slurm && sbatch poker/caiduo_hbc/train.sbatch
```

## Smoke tests

CPU tests cover the model with synthetic exports. `test_sealed_data.py` hashes the 54 vendored files. Neither test needs the 4080:

```bash
python -m unittest poker.caiduo_hbc.tests.test_smoke poker.caiduo_hbc.tests.test_sealed_data
```
