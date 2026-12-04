# The funded continuation across 48-hour jobs (4 Dec)

Jacky funded a continuation long enough for the 1,200-seed tip bar to see the league's late rate. This document fixes its budget, its play-check plan and its jobs, and how every job after the first reads the run directory and resumes it. It ran nothing on the farm: no GPU job, no tip, no change to `SPLIT_LOCK.json` or `tank/runscript.js`. `runs/continue_2026-12-03/` stays failed and is not exported.

## 0. Answer

- **Length.** 4,000 iterations: 40 critic-only, then 3,960 actor updates, against the 3,943 the 4 Dec review named. At the late league's pool rate that gives the unchanged bar 80.3% power. About 84 hours of training and 1.09×10⁹ decisions at the failed run's measured throughput (`traces/2026-12-04_continuation_resume/budget.json` `budget`).
- **Jobs.** Three 48-hour jobs on one run directory. Each job's train process stops itself at 36 hours, the per-process `max_hours` of #235, and the other 12 hours hold a look in flight, the final look and the bar. Job 1 trains to about iteration 1,608, job 2 to about 3,250, and job 3 finishes in about 19 hours (`budget.json` `jobs`).
- **Check.** The pre-registered play check of `V10_CONTINUATION_CHECK.md` is kept as it is: z 1.645, interim harm z 2.576, interim looks only stop, only the final look passes, and the same readings and seeds. Its looks are spread over the longer run: 240, 1000, 2000 and 3000, futility from 2000, and the end (section 3).
- **Resume.** The same command every time after job 1. Before preflight the job runs `python3 -m tank.v10.status`, which reads the run directory and names what is left: train, a look in flight, the final look, the bar, the export, or nothing. A failed check exits 0. Anything inconsistent exits 1 before preflight (section 6).
- **New refusals.** A resume that changes the run's end (`run.iterations`, `run.max_decisions`) or its `play_check` is refused, with no `--accept-change`. Both are part of the pre-registration.
- **Ships.** `tank/v10/config.continue_funded.json` (train seed 0, never used), `tank/v10/status.py`, and `continue.sbatch` with the status step and a lock. With its defaults the sbatch still exits 0 on the failed run.

## 1. Sources

| What | Where |
|---|---|
| Throughput: 75.83 s, 273,562 decisions and 206.9 matches per iteration, 4 workers, gpu-4080-401 | `docs/tank/traces/2026-12-04_continuation_check/run_reported.json` `derived.throughput` |
| Late rates, per-seed sd, bar se, look hours, shared noise between looks | `docs/tank/traces/2026-12-04_continuation_check/design.json` |
| The plan simulation | `operating()` in `docs/tank/traces/2026-12-04_continuation_check/design.py`, loaded by `budget.py` |
| Budget, jobs, five candidate plans | `docs/tank/traces/2026-12-04_continuation_resume/budget.py`, `budget.json` |
| `main1` resumes: jobs 141395, 141878, 142551 | `docs/tank/traces/v10_rng_resume_2026-11-23/why.md`, `docs/tank/traces/v10_job_wall_2026-11-23/why.md`, `REPORT.md` |
| The evaluate of job 141395 killed at the wall | `V10_FINETUNE_PARADIGM.md` section 11.1 |
| Site format, 48-hour wall, 4 CPUs | `docs/TRAINING_SBATCH.md` |

## 2. The budget

The bar reads 1,200 validation seeds against `a9759ab1…` on the calibration pool, se 0.0078. It passes on ub < 0, and that needs a true delta of −0.0194 for 80% power. On the same pool the league moved −0.0049 per 1,000 iterations between iterations 2123 and 7340 (`design.json`).

| Iterations | Actor updates | Effect at the late rate | Bar power |
|---|---|---|---|
| 1,000 | 960 | −0.0047 | 14.9% |
| 2,000 | 1,960 | −0.0096 | 34.1% |
| 3,000 | 2,960 | −0.0145 | 58.8% |
| 4,000 | 3,960 | −0.0195 | 80.3% |
| 5,000 | 4,960 | −0.0244 | 93.1% |

The rate is an average and fell between the league's two spans, so 80% is the most 4,000 iterations buy, not what they promise.

| Figure | Value | Source |
|---|---|---|
| training hours | 84.3 | 4,000 × 75.83 s |
| decisions at the end | 1.094×10⁹ | 4,000 × 273,562 |
| `run.max_decisions` | 1.2×10⁹ | 9.7% above that. It binds only if an iteration averages over 300,000 decisions. The target is 262,144 and the whole-match overshoot measured 11,418 |
| train-stream matches | 827,733 | 34% of seed 0's 2,400,000 indices, so no match repeats |
| `run.max_hours` | 36 | per train process (#235); section 4 |

Seed 0 of the train stream has not been used. The league (`config.json`) uses 1, the probe 2, and the failed continuation 3. The smoke and the fine-tune play other streams (`guard.TRAIN_SEEDS`). The rest of the config is `config.continue.json` as flown: the same start and critic, tables, learning rates (all below 3e-4), entropy and 40-iteration critic warm-up.

## 3. The play check over 4,000 iterations

The readings, seeds, z and harm z are those of `V10_CONTINUATION_CHECK.md` 6.6. No run has played dev 15000–16399, since the failed run carried the retired frozen-seat check. Only the looks move. `budget.py` simulates five schedules with `design.py`'s model, which uses the shared start arm, harm z 2.576 and 400,000 draws. "Export" is the probability that the check passes times the probability that the bar passes. The bar reads validation seeds, which are disjoint from the check's dev seeds.

| Plan | Looks | Futility from | No change: pass / mean iterations | Late rates: pass / export | Half the late rates: pass / export |
|---|---|---|---|---|---|
| A | 240, 1000, 2000, 3000 | 1000 | 0.9% / 1,878 | 98.6% / 79.2% | 87.4% / 30.2% |
| **B** | 240, 1000, 2000, 3000 | 2000 | 1.5% / 2,716 | 99.2% / 79.7% | 97.6% / 33.8% |
| C | 240, 480, 1000, 2000, 3000 | 1000 | 0.9% / 1,868 | 98.4% / 79.0% | 87.0% / 30.1% |
| D | 240, 2000 | 2000 | 2.6% / 2,972 | 99.4% / 79.8% | 97.9% / 33.9% |
| E | 240, 1000, 2000, 3000 | 3000 | 2.6% / 3,429 | 99.2% / 79.7% | 98.1% / 33.9% |

B is the plan.

- **Against E (futility from 3000).** B passes as often at the late and the half rates, and it ends a no-change run about 700 iterations, or 15 hours, sooner.
- **Against A (futility from 1000).** A saves another 840 iterations on a no-change run. But it stops about a tenth of the half-rate runs, which the bar still passes a third of the time.
- **Against D (fewer looks).** The harm look at 1000 ends a worse-at-the-late-rate run at a mean of 1,487 iterations against D's 1,954.
- **Within one job.** The looks at 240 and 1000 both fall in the first job.
- **Under no change.** B passes 1.5% and exports 0.07%. When the pool does not move (late head-to-head rate, flat pool), it exports 4.7%: the bar holds.

<!-- funded play_check plan -->
```json
{"split": "dev", "z": 1.645, "harm_z": 2.576, "looks": [240, 1000, 2000, 3000], "futility_from": 2000, "head_to_head": {"first": 15000, "seeds": 1000}, "pool": {"first": 16000, "seeds": 400, "pool": "calibration"}}
```

This block, `config.continue_funded.json` `play_check` and `budget.json` `chosen.play_check` are the same object, and a test checks that. The end is iteration 4,000 (or 1.2×10⁹ decisions, whichever comes first), and the final look is read there.

## 4. Jobs: 36 hours of training, 12 held back

`max_hours` is the elapsed time of one train process, read at the top of the loop (#235). A process can therefore run one more iteration, then a look that comes due, past 36 hours: at most 37.4 hours if the start's arm were played at that look too. The final look and the bar come after the loop.

| Job | Iterations | Looks | Hours |
|---|---|---|---|
| 1 | 0 → about 1,608 | 240 (and the start's arm), 1000 | 36.0 |
| 2 | about 1,608 → 3,250 | 2000, 3000 | 36.0 |
| 3 | about 3,250 → 4,000 | final | 15.8 + 0.7 final look + 2.8 bar = 19.3 |

In the worst last job, training ends just after 36 hours, then come the final look and the bar: 39.6 hours, with 8.4 hours of slack. The 12 hours hold one iteration, a look and the bar even if they run 3.4 times slower than measured.

The bar is 9,600 pool matches at 1.45/s with 4 workers and 9,600 field matches at the training rollout's 2.73/s, 2.8 hours in all. `design.json` `farm_cost` notes that the training rate is an upper bound on the time of matches between v10 seats. If the wall still cuts the bar, the next job resumes its chunks.

The split is the one `continue.sbatch` already documented, and the data gives no reason to move it. The train processes need 88.5 hours in all: 84.3 of training and 4.3 for the five looks and the start's arm. At 36 hours per process that is three jobs. At 40 it is still three, and the reserve's margin falls from 3.4 to 2.25 times the measured speed. Two jobs would need 44.3 hours per process. That leaves 3.7 hours for the 2.8-hour bar, a margin of 1.3 times the measured speed before deps and preflight are counted. Job 141395 lost its evaluate to the wall that way. A slower node needs a fourth job, which the status step handles like any other.

## 5. What `main1`'s resumes taught, and where each lesson lives

| Job | What happened | What holds it now |
|---|---|---|
| 141395 | Started fresh and saved `ckpt.pt` at the 48-hour wall, at iteration 2123 and 576,038,551 decisions. Its evaluate after training was killed at the wall, because `max_hours` 48 was the job's whole wall | `max_hours` 36 for the continuation, and 12 hours held back. Each bar chunk resumes its own rows |
| 141878 | Died in preflight on gpu-4080-403: the bench came from gpu-4080-401 | #232: a bench from another RTX 4080 SUPER with the same GPU memory and CPU count passes. `continue.sbatch` runs preflight in every job |
| (the next submit) | `Trainer.load` failed: `RNG state must be a torch.ByteTensor` (`map_location` put the CPU RNG on CUDA) | #235 `cpu_byte_rng` |
| 142551 | Resumed, then broke on the restored `seconds`, 172,868.1, which was past `48 × 3600` | The job-wall change: `max_hours` reads `_monotonic()` of this process. `Trainer.seconds` stays the total |
| … 144362 | The league's end, iteration 7340, 2,000,107,094 decisions: `a9759ab1…` | The bar's reference. `REF` cannot move |

The continuation adds what the league did not have: looks that must not be replayed, a final look, and a bar and an export that depend on that look. Job 1 is a weights-only load at the league's boundary: `init_from` names `runs/main1/weights/latest.bin` and the critic weights of `runs/main1/ckpt.pt`, both checked by sha256 and only read. Every later job loads the full `ckpt.pt` of its own run directory: actor, critic, both optimizers, league snapshots (each read as `weights/<key>.bin` of this run directory, not from the path the job that took it saved), the three RNGs, iteration, decisions, matches, trained seconds, the frozen seat's log and the play-check state. Nothing is warm-started from another run's checkpoint, and v10 has no `checkpoints/last`. `ckpt.pt` is replaced atomically every 10 iterations and on both sides of each look.

## 6. What each job does

`continue.sbatch`, from the top:

1. The Stage 1 gates and the bench, as before.
2. **A failed run exits 0.** If `CONT/run.json` says `check_failed`, the job exits before `deps.sh`. That is the default `CONT`, `runs/continue_2026-12-03`.
3. **The config.** With a checkpoint in `CONT`, the run's own `CONT/config.json` is used, and `CONFIG` is optional and must match it. Without one, `CONFIG` must be given: job 1 names it.
4. The start and reference sha256 checks, and the check that `CONT` is not the source run, as before.
5. **A lock.** `flock -n CONT/job.lock`: a second job on the same directory exits 1 while the first holds it.
6. `deps.sh`.
7. **`python3 -m tank.v10.status --run CONT [--config CONFIG] --out CONT/status.json`.** It reads and never writes the run, except `--out`. It prints the phase:
   - `new`: no checkpoint. Write the run-local config with the bench's workers, then preflight, then `train.py`.
   - `train`: preflight, then `train.py --resume`. That covers training to the end, a look in flight, the final look, and a `run.json` that lags `ckpt.pt`.
   - `evaluate`: the final look passed on `latest.bin`. Skip training.
   - `done`: the bar and the field reading are merged. Print them.
   - `failed`: the check stopped or failed. Exit 0.
   - `refused`: exit 1 with the problems.
8. **After training, `status` again.** Still `train` means `max_hours` ended this job: it prints the resubmit command and exits 0. `failed` exits 0. `evaluate` continues. `done` prints the merged bar and field reading and exits 0.
9. **The bar and the field reading**, six resumable chunks each, unchanged. A chunk that is already complete replays nothing. Then the export, only if ub < 0 and clean.

**What `status` inspects:**

- **Refusal rules.**
  - `run.json` `check_failed`, and a `stopped` or `failed` play check in `ckpt.pt`: phase `failed`.
  - A config with the retired `continuation.check`: refused.
- **The run tree.** Symlinks in `CONT`, `weights/`, `check/` and their parents are refused. So are run files without `ckpt.pt`: `run.json`, `check/`, or look and snapshot weights.
- **Configs.**
  - The run-local config against `run.json`'s config: pinned part, end and `play_check`.
  - `CONFIG`, when given, against the run-local config, apart from `rollout.workers`.
  - `guard.check_config`: the lr cap, the warm-up and the plan.
  - `guard.check_resume`: agent.js, version, simulator, split lock and workers. It also refuses a changed end or plan.
  - `guard.check_start`: the start weights and critic checkpoint still have their sha256, and the run is not inside the source run.
- **The checkpoint.**
  - The version.
  - Iteration, decisions, matches and trained seconds.
  - Not older than `run.json`. Newer by up to one save is a job that ended between the two writes, which the resume repairs.
  - `run.json`'s looks are a prefix of the checkpoint's.
  - Every league snapshot it lists is a file in `CONT/weights`. A missing one would quietly shrink the past tables, so it is refused.
- **`weights/frozen.bin`:** a real file with the start's sha256.
- **The play check.**
  - Its status and every look done: iteration, decision, both deltas.
  - The next look.
  - A look in flight: its iteration and the rows of each reading already on disk, which the resume does not play again.
  - The final look owed.
  - For a pass: `latest.bin` and `weights/look_<it>.bin` both have the final look's sha256, and `check/look_<it>.json` exists.
- **The bar.** Which chunks and merges exist, the merged bar's ub and cleanliness, and whether the export exists.
- **Code.** The tank/v10 modules whose sha256 changed since the run's last job. This is a note: `main1` needed #232 and #235 mid-run. `run.json` `jobs` records each job's host, Slurm id, start iteration and module hashes.

The trainer re-checks all of this itself on `--resume`: the preflight on this host, `check_resume`, `check_start`, `check_failed` and the frozen copy's sha256. `status` makes the decision visible before preflight, and it keeps a finished run from training at all.

**A look is never replayed.**
- `run()` saves before and after each look.
- `look_due` is false for an iteration that already has a record.
- A job that dies inside a look resumes at that iteration. It replays only the seeds whose rows are not on disk. The start's arm is cached in `check/<reading>_start.rows.jsonl` and played once per run.
- A job that dies after a look, but before the save after it, recomputes the same record from the complete rows and plays no match.

**A kill between saves.**
- A job killed between saves resumes from the last `ckpt.pt` and plays at most ten iterations again, with the same RNG.
- Snapshots evicted from the league are deleted only after the next save, so the replayed iterations draw the same tables. `test_resume.py` kills a job after an iteration that evicted a snapshot the last checkpoint lists. With the deletion at eviction time, as before, that test fails.
- The league reads each snapshot from the run directory it was given. A `CONT` spelled another way in a later job (relative or absolute) still finds its own files and never another run's.
- `latest.bin` and `look_<it>.bin` are written to a temporary file and renamed, so a kill cannot leave them torn.

**The end.** The run ends at `run.iterations` or at `run.max_decisions`, whichever comes first, and the final look is read there. If the decision cap ends the run on the iteration of an interim look, that look is not played as an interim one. The final look is read in its place, so the run always has a final look.

## 7. Commands

`~/tank` is the repo root. `CONT` is a real directory under it. If `~/tank/runs` is a symlink on the host, give `CONT=` a real path: the trainer refuses symlinks in the run tree.

Job 1:

```bash
cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.continue_funded.json CONT=runs/continue_funded1 sbatch tank/v10/continue.sbatch
```

Job 2 and every job after it, the same line each time, once the previous job has ended:

```bash
cd ~/tank && mkdir -p runs/slurm && CONT=runs/continue_funded1 sbatch tank/v10/continue.sbatch
```

To queue the next job behind the running one instead, add `--dependency=afterany:<previous job id>` after `sbatch`. A queued job that starts after the run has ended reads phase `done` or `failed` and exits 0.

Read the state without a GPU:

```bash
cd ~/tank && python3 -m tank.v10.status --run runs/continue_funded1
```

The job's own reading is `runs/continue_funded1/status.json`, written before training and again after it. Each look is a `look iteration …` line in `train.log` and an entry in `run.json` `play_check.looks`.

| End of a job's log | Meaning | Next |
|---|---|---|
| `phase train` … `submit this file again` | `max_hours` ended the train process | Job 2+ command |
| `in-run check: failed` / `stopped`, or `phase failed` | The check ended the run | Nothing. The run stays failed and is not exported |
| `bar against a9759ab1…: passed` and `tank_v10_export.js` | Better than the league weights on the bar | Review before any tip. The job tips nothing |
| `bar against a9759ab1…: not passed` | Not shown better | Nothing is exported |
| `refused` with problems | Something does not match | Fix what it names. Do not edit `ckpt.pt` or `run.json` |

## 8. Refusals

- `runs/continue_2026-12-03/`: `check_failed`. It exits 0 before `deps.sh`, `status` reads `failed`, and the trainer refuses `--resume`. It is never resubmitted or exported, and no new bar is applied to it.
- A config with `continuation.check`: refused by the guard, and by `status`.
- A new run without `CONFIG`; a `CONFIG` that is not the run's config; a changed `run.iterations`, `run.max_decisions` or `play_check` on resume (no override); and a changed pinned config, simulator, split lock or worker count without `--accept-change`.
- A checkpoint without `run.json` or without the run-local config; a `ckpt.pt` older than `run.json`; a checkpoint whose league snapshots are not all in `weights/`; a `frozen.bin` that is not the start; and a passed final look whose weights are not `latest.bin`.
- Run files without a checkpoint, such as a snapshot from a job 1 that died before its first save at iteration 10. Use a new directory, or move them away, and submit job 1 again.
- A second job holding the same `CONT`.
- Symlinks anywhere in the run tree.

## 9. What changed, and what did not

Changed:

- `tank/v10/config.continue_funded.json` is new.
- `tank/v10/status.py` is new.
- `continue.sbatch`: the status step, the lock, the run-local config on resume, and skipping training once the run's end is behind it.
- `guard.check_resume`: the end and the plan are pinned. `guard.code_files`.
- `train.py`:
  - atomic weight files;
  - eviction after the save;
  - league snapshots read from the run's own `weights/` on resume;
  - the final look when the decision cap ends the run on an interim look's iteration;
  - the `jobs` record in `run.json`.
- Tests: `tank/v10/tests/test_resume.py`.
- The FLY, TRAINING_SBATCH and README pages, and section 9 of the check review.

Not changed:

- The play-check rules (`playcheck.py`).
- The tip bar: 1,200 validation seeds, ub < 0 against `a9759ab1…`, and the calibration pool.
- The seat bars, 5.0 s / 50 ms / 1.0 s.
- The lr cap, 0 < lr < 3e-4.
- `config.continue.json`, the record of what flew.
- `config.finetune.json` and `finetune.sbatch`.
- `SPLIT_LOCK.json` and `tank/runscript.js`.
- No knob or terrain lever is revived.

## 10. Risks

- **The rate.** The late pool rate is an average, and it was falling. If the run moves head to head but not on the pool, it exports with probability 4.7%. That is the bar doing its job, at the cost of about 90 job-hours.
- **Nodes.** A job on hardware other than an RTX 4080 SUPER with the bench's GPU memory and CPU count fails preflight. It exits 1 before training, having written only `preflight.json`, and is resubmitted. A slower node adds a job.
- **The lock.** It is `flock` on the home filesystem. On NFS it is as good as the cluster's lock daemon. Submit the next job only after the previous one has ended, or with `afterany`.
- **Code between jobs.** A pull between jobs changes the program mid-run. `status` names the changed modules and `run.json` `jobs` records them, but only agent.js, the simulator, the split lock and the config are refused, as for `main1`. Leave `~/tank` at one commit for the run unless a fix is needed.
- **Determinism.** A resumed job replays the lost iterations with the restored RNG, and on CPU with one thread the result is the same bytes (`test_resume.py`). On the GPU, CUDA kernels can differ in the last bits from run to run, so a resumed run is a valid continuation of the same run, not a bitwise copy.
- **Storage.** `check/` grows by 5,600 match records per look, and `weights/` by one blob per look. The snapshots stay at 40 at most. Nothing else grows with the length.

## 11. Reproduce

```bash
python3 docs/tank/traces/2026-12-04_continuation_resume/budget.py
python3 -m unittest discover -s tank/v10/tests -t .
```
