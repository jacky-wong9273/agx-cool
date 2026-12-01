# Why: tank v10 job wall, 2026-11-23

Base: `cce7d300d166a48feeb34a7a9f2977e1e6e8295b`, the tip of unmerged PR #235 (`cursor/tank-v10-rng-resume-6a2a`), itself stacked on #232 (`9ec20c25`). No Slurm job was submitted from here. No GPU was started. Nothing was tipped. This tree has no `runs/main1`. The farm file `runs/main1/ckpt.pt` was not read and was not rewritten.

## What the job did

Job 142551 resumed `runs/main1` on `gpu-4080-401` at `2026-11-23T12:10:04+08:00` from the #235 tree. Preflight passed. The CPU RNG load from #235 succeeded. About 30 minutes later the trainer exited. The exit summary was iteration 2125, 576,595,097 decisions, `seconds` 172868.1. `EVAL=1` then ran the 1,200-seed validation and the export.

Job 141395, the run that wrote the checkpoint #235 resumed, had saved iteration 2123 and 576,038,551 decisions at its 48-hour wall (`docs/tank/traces/v10_rng_resume_2026-11-23/`). From that save to the 142551 summary is 2 iterations and 556,546 decisions. `config.json` asks for 262,144 decisions per iteration; two targets are 524,288, and the loop keeps whole matches, so 556,546 is the same kind of overshoot.

## Which check was true

`config.json` `run` is iterations 7630, `max_decisions` 2,000,000,000, `max_hours` 48. `48 * 3600` is 172,800.

| Check | Left side | Cap | True |
|---|---:|---:|---|
| iteration | 2125 | 7630 | no |
| decisions | 576,595,097 | 2,000,000,000 | no |
| seconds | 172,868.1 | 172,800 | yes |

172,868.1 − 172,800 = 68.1 seconds. 172,868.1 / 3600 = 48.0189 hours. The iteration cap and the decision cap were still ahead. The true check was the clock.

`Trainer.load` does `self.seconds, self.logged_round = ck["seconds"], ck["logged_round"]`. `Trainer.step` does `self.seconds += t2 - t0` with `time.time`. `save` writes `seconds` into `ckpt.pt`. The loop broke when `tr.seconds >= 3600 * lim.get("max_hours", inf)`. On #235 that read the restored total. A checkpoint whose `seconds` are already 172,868.1 makes the next submit break before another step. That is the resume of the file job 142551 saved.

The wall of a submit is that submit. `max_hours` stays 48. It is the elapsed time of this train process.

## What was not done

No job was submitted. Training was not started. PR #235 was not merged. Nothing was tipped. `runs/main1/ckpt.pt` and `runs/main1/config.json` on the farm stay where they are. The sbatch partition line, the conda lines, `--time=48:00:00`, the seat bars, the #235 RNG restore, and the #232 bench host rule are unchanged. `EVAL` stays at its default, 1, and still runs after the trainer returns.
