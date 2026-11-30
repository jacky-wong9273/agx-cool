# What this checkout changed

Parent tip `35fc66d7df4a2beadb251adad8c397c7d73d3130` (PR #240). Same branch `cursor/cfr-blueprint-lock-88d0`. Same PR, left open. Not a tip. No GPU job was submitted. The bars are unchanged: exact `0.70`, type `0.85`, postflop `0.45`, both-raise `0.50`, G3 `0.90`.

## CLI

`python -m poker.cfr_blueprint train --run-dir RUN_DIR` starts the locked farm run. `--probe` is a flag of `train` and is the CPU construction check. `python -m poker.cfr_blueprint --probe` still reaches that flag. A first word other than `train` is rejected. `train --help` exits 0 and lists `--run-dir` and `--probe`.

The sbatch line is unchanged:

```bash
python -m poker.cfr_blueprint train --run-dir "$RUN"
```

`RUN` still defaults to `$HOME/poker-cfr/runs/blueprint-v1`.

## Left locked

The header stays `#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=08:00:00`. Runtime stays conda base. Job name stays `cfr-blueprint-v1`. The non-probe path still calls `reserve_cuda`, which exits without killing a process whose command contains `tank.v10`, `poker/v10/train`, or `poker.v10`. It still does not compare hostnames. `MAX_CYCLES` stays 2000. `MCCFR_WALL_SECONDS` stays 23400, which is 6.5 hours. `poker/runscript.js` is unchanged (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, 1,184,992 bytes). `poker/caiduo_hbc/sealed.py`, the hierarchical trainer, and tank are unchanged.

## What ran on this VM

`python3 -m unittest poker.cfr_blueprint.tests.test_blueprint`: 12 tests, no GPU. The new test reads the sbatch's python argv, requires it to be `train --run-dir`, parses that argv, checks `python -m poker.cfr_blueprint train --help` and a flag-only `--probe --help`, rejects a misspelled command before any traversal, and runs `python -m poker.cfr_blueprint train --probe`. That probe is one cycle: 36 traversals, 169 infosets, 29 distill rows, numpy SGD, `act.js` 258,150 bytes. The in-process probe reports the same cycle. Torch AdamW did not run. The farm sbatch was not submitted. G1, G2, and G3 were not scored and are not claimed.

## Host, later

From `~/poker`, not from `~/tank`, and without ending the shell. `35fc66d7df4a2beadb251adad8c397c7d73d3130` is the tip that rejected `train`. Check out the tip of `cursor/cfr-blueprint-lock-88d0` after this revision. The PR body names that SHA. Leave any tank run and main1 alone.

```bash
cd ~/poker
git fetch origin cursor/cfr-blueprint-lock-88d0
git checkout --detach origin/cursor/cfr-blueprint-lock-88d0
mkdir -p runs/slurm
sbatch poker/cfr_blueprint/train.sbatch
```

If a tank job is still allocated, that `sbatch` queues behind it. If the job starts while nvidia-smi still shows `tank.v10`, `poker/v10/train`, or `poker.v10`, the script exits and leaves that process alone. Submit the same sbatch again later.
