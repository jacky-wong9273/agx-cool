# What: tank v10 job wall, 2026-11-23

Base: `cce7d300d166a48feeb34a7a9f2977e1e6e8295b`, unmerged PR #235. This note is on `cursor/tank-v10-job-wall-6f97`. The PR names the commit. The change is the `max_hours` check in `tank/v10/train.py`.

## The cap

`run` reads `time.monotonic` on entry. Each trip through the loop compares that elapsed time with `3600 * max_hours`. `max_hours` stays 48 in `config.json` and 6 in `config.probe.json`. `Trainer.seconds` is still the sum of step time. `save` still writes it, `load` still restores it, and a later step still adds to it. The checkpoint keys are the same set, so the 141395 / 142551 file loads as saved.

The decision cap is unchanged. `guard.decision_cap` on the main config is 2,000,000,000. A resume already at that count returns with the new clock still at the start of the call. A resume 10 decisions under it, whose stored `seconds` are already past 48 hours, takes the step that reaches 2e9 and then returns. The iteration cap is unchanged at 7630.

The trainer still returns from `run` when the cap is reached: it breaks, saves, closes the pool, and returns. `train.sbatch` then runs the `EVAL=1` block. There is no new signal handler and no new EVAL policy.

The exit summary has `seconds` (the total trained time) and `job_wall_s` (the elapsed time of this call).

## Files

| Path | Role |
|---|---|
| `tank/v10/train.py` | `_monotonic`. The cap reads it. `seconds` stays in the checkpoint. |
| `tank/v10/tests/test_job_wall.py` | Resume past 48h, this job's wall, the 2e9 cap, and the shipped limits. |
| `tank/v10/train.sbatch`, `tank/v10/probe.sbatch` | Comments only. The commands, the partition, the conda lines, and the time limits are unchanged. |
| `tank/v10/README.md`, `docs/tank/V10_IMPLEMENTATION.md`, `docs/tank/MODEL.md`, `docs/tank/REPORT.md` | The wall sentence and this job's figures. |
| `job_wall.json` | The exit arithmetic and the CPU run. |

`tank/v10/export.py`, `tank/v10/guard.py`, `tank/v10/preflight.py`, `tank/v10/evaluate.py`, `tank/v10/deps.sh`, `tank/v10/config.json` and `tank/v10/config.probe.json` are unchanged. `export.LIMITS` stays `seat_cpu_s` 5.0, `call_ms` 50.0, `init_s` 1.0. `FACTOR` stays 4.8 and `CALLS` stays 600.

## What this VM ran

`python3 -m unittest discover -s tank/v10/tests -t .` ran 119 tests, OK, 75.425 s. `python3 -m unittest tank.v10.tests.test_job_wall` ran the 6 new tests, OK, 0.936 s. Python 3.12.3, torch 2.15.0+cpu, `torch.cuda.is_available()` false. No `sbatch` was run. The rows in `job_wall.json` are this process plus the exit figures in `why.md`. They are not a reading of the farm checkpoint.

## Host

Leave `runs/main1` where it is, including `ckpt.pt` and `config.json`. Leave `runs/bench.json` and the gate files. Do not run `probe.sbatch`. That job rewrites the bench and the probe gates. Checkout this branch and submit `train.sbatch` again. `EVAL` stays at its default, 1.

```bash
git fetch origin cursor/tank-v10-job-wall-6f97 && git checkout cursor/tank-v10-job-wall-6f97
git checkout HEAD -- .
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/train.sbatch
```

`git checkout HEAD -- .` puts back tracked files if the copy changed line endings. It does not delete `runs/`. Do not delete `runs/main1/ckpt.pt`.
