# Why: tank v10 sbatch, 2026-11-14

Base: `train/tank-v10` at `0edd34936ed59b7628e5bd900d6007c6a12f591e`. No Slurm job was submitted. No GPU was started. Nothing was tipped, and `tank/runscript.js` and `poker/` were not edited.

## What Jacky asked for

He rejected presenting the v10 training task as a chain of `python -m` commands to paste on the host. The host command should be a short `sbatch`. The bench, the capacity probe, preflight, the learning probe and the learning evaluation belong inside that job, and they stop when a gate fails. Stage 2 is a later job, and only after the learning gate exists and passed.

The shape of the script is the one he locked on 2026-11-02 for `gpu2gate1`, written in `docs/TRAINING_SBATCH.md` on `train/tank-v8.12` at `561ba1df2f5361c3a72d31e7d39b1da27ef4a3e5` and already used by `tank/v8/train.sbatch` there. Partition `batch`. Then `. $HOME/anaconda3/etc/profile.d/conda.sh` and `conda activate base`. His tree on the GPU node is `~/tank` as the repo root. Slurm opens the log path in the submit directory, so the `mkdir` is part of the submit line.

## What that rules out

A blank partition, `EDIT_PARTITION`, `module load`, and a venv in place of those two conda lines. A symlink in place of the sbatch file. Reusing the review VM's capacity-gate file as the only measurement the job passes to preflight. Starting Stage 2 from the probe job, or starting it when the learning gate is missing or failed. A tip, or a write of `tank/runscript.js`.

## What was chosen

Two real files, so the probe job has no switch that starts Stage 2.

`tank/v10/probe.sbatch` is the default job: bench to `runs/bench.json`, `rollout.workers` from that bench's best rate written into `runs/probe1/config.json` (the shipped configs stay as they are, because a preflight is bound to the config it was given), `python3 -m tank.v10.probe` on this host, preflight, Stage 1b within the shipped 5e7 / 6 hour cap, then the learning evaluation. `require-gate` exits 1 when a gate file is missing or did not pass, after the file has been written.

`tank/v10/train.sbatch` is the second submit. Its first Python command is the learning-gate check. Then the capacity gate, a run-local copy of `config.json`, preflight with both gates, and the main train (2e9 decisions or 48 hours, `--resume` when a checkpoint is already there). Validation evaluate and export run after training unless `EVAL=0`. The export path is `runs/main1/tank_v10_export.js`.

The worker count is the best `decisions_per_s` at or under the job's `--cpus-per-task`. On this farm that value is 4; a request for 16 is not accepted. An equal rate takes the smaller count. The shipped critic is copied unchanged; `workers.json` records `learner_share` when the bench has it. A run that already has a checkpoint keeps the config it started with, so a resume does not move `rollout.workers` under it.

## Revision: the first submit had no torch

Jacky submitted `tank/v10/probe.sbatch`. It reached `import torch` and exited with `ModuleNotFoundError: No module named 'torch'`. Anaconda base on that host has Python and does not already have the trainer.

The install belongs in the job, after the two conda lines and `cd "$HOME/tank"`, so the host command stays the same `sbatch` line. `tank/v10/deps.sh` is sourced by both jobs. It installs numpy, quickjs==1.19.4 and the cu124 torch wheel only when the package is missing or the wrong build, and Node 20.20.2 when `node` is missing or older than 20. It re-checks torch, CUDA, numpy, quickjs and `node --version` in a new interpreter. If CUDA torch still cannot be imported, the job stops before bench, probe or train.

The main job reads the learning gate and the capacity gate before that install, so a missing gate returns before the download. The partition, the 4 CPU request and the two conda lines are unchanged.
