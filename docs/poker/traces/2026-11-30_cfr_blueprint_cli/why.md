# Why the farm command was rejected

Parent tip `35fc66d7df4a2beadb251adad8c397c7d73d3130` (PR #240, branch `cursor/cfr-blueprint-lock-88d0`). Jacky checked that SHA out on the 4080 farm in `~/poker`. The worktree was clean except untracked `runs` leftovers. He then ran `mkdir -p runs/slurm && sbatch poker/cfr_blueprint/train.sbatch`. The job passed the dependency check and exited before any CFR traversal.

The dependency check reported numpy 2.2.5, torch 2.14.1+cu130, CUDA 13.0, `cuda_available` true, and GPU NVIDIA GeForce RTX 4080 SUPER.

The process printed:

```
usage: __main__.py [-h] [--run-dir RUN_DIR] [--probe]
__main__.py: error: unrecognized arguments: train
```

`poker/cfr_blueprint/train.sbatch` runs `python -m poker.cfr_blueprint train --run-dir "$RUN"`. `locked.py` says the sbatch calls `train` with the locked defaults. The parser on that tip accepted only `--run-dir` and `--probe`, so `train` was an extra positional and the process exited 2. No blueprint was written.

The Slurm header, conda base, the job name `cfr-blueprint-v1`, the run directory, the nvidia-smi preflight, `MAX_CYCLES` 2000, and the 6.5 hour wall were not the fault. Dropping `train` from the sbatch would have matched the old parser and would have changed the host command. The host command stays. The module accepts `train`.
