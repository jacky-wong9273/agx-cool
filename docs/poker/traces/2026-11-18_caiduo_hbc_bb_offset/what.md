# What this checkout changes

One size map, one gradient cut, and a new run directory. The split, the features, the widths, the 77415-parameter count, the AdamW schedule, the patience rule, the legality check, and the G1, G2, and G3 thresholds do not move. `poker/runscript.js` is not edited. No tip is posted. No GPU job is submitted. Holdout decisions stay unparsed.

The size head output is an offset in big blinds. `raw = lo + offset_bb * scale`, where `scale` is that hand's `level.bb` (100 on every decision in this corpus) and is not a statistic fitted on the split. There is no sigmoid and no softplus. The v2 map `lo + sigmoid(z) * (hi - lo)` is gone from `LineNet`, from the loss, and from `decode_to`. Decode is still `floor(raw + 0.5)`, then clamped to `[lo, hi]`. Offset 0 decodes to `lo`, the minimum raise, not to the middle of the window.

On bet and raise rows the size loss is the mean of `|offset_bb - target_offset_bb|`. That is `|raw - target| / scale` without `log1p`. A one-chip miss at bb 100 is 0.01. A 100-chip miss is 1. The gradient of that term with respect to the offset has magnitude 1 whenever the offset is not exact, so a one-chip miss is not shrunk the way a squared residual or `log1p` shrinks it. Empty size batches contribute 0. The coefficient on the sum with masked type cross-entropy is 1. v1's BCE is not added back.

`LineNet.forward` returns `size_head(trunk.detach())`. The size loss trains `size_head`. It does not back-propagate into the GRU, the projection, the trunk, or the type head. The type loss still trains the trunk. There is no flag that turns this off. A fixed coefficient and per-batch balancing are not implemented. The #226 note listed those as different controls. Jacky accepted stop-grad.

The default run directory is `$HOME/caiduo-hbc/runs/size-bb-offset-stopgrad`. `train.sbatch` and `run_fit.sh` both default `CAIDUO_RUN` there. The fit refuses a directory named `first-fit` or `size-bb-v2`, and it still refuses any directory that already contains `gradient_started.json` or `g3_started.json`. Checkpoints from v1 and v2 are not loaded. A v2 `state_dict` would be the wrong map: those weights were a sigmoid logit, and this head reads them as blinds.

`poker/caiduo_hbc/train.sbatch` keeps the locked header: `#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=02:00:00 --mail-type=ALL`, then `. $HOME/anaconda3/etc/profile.d/conda.sh` and `conda activate base`. It sources `deps.sh`, which installs numpy and a cu124 torch when the active interpreter needs them and re-checks CUDA. The 54 sealed files are already in `poker/caiduo_hbc/data`. The sbatch does not pass `fetch --refresh`, does not read `agx_cool_api_key`, and does not print it. The job queues on the batch partition. It does not assume the 4080 is free. When the allocation starts, the fit still exits without killing anything if `nvidia-smi` shows `tank.v10`, `poker/v10/train`, or `poker.v10`.

Jacky checks the tree out locally and copies the whole tree, including `.git`, onto the farm. This checkout does not `git pull` a slim orphan there and does not start the job.

Submit, after that copy, from `~/poker`:

```bash
cd ~/poker && mkdir -p runs/slurm && sbatch poker/caiduo_hbc/train.sbatch
```

The sbatch path is `poker/caiduo_hbc/train.sbatch`. The default run directory is `$HOME/caiduo-hbc/runs/size-bb-offset-stopgrad`.
