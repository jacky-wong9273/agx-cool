# Fly the official-MAIN fine-tune

This job fine-tunes the finished tank-v10.0 league actor on our own official MAIN version-12 traces from 08:00 HKT 30 Nov 2026 through 08:00 HKT 1 Dec 2026. The script itself does not tip, does not post, and does not write `tank/runscript.js`. It does not start the league and it does not overwrite `runs/main1`.

**Current status (official MAIN version 13):** The third (advantage) fly ran on 2 Dec 2026 as Slurm job `146788` on `gpu-4080-402`, stopped on `holdout_plateau` at epoch 3, selected epoch 2 on the 200-dev-seed screen (weights sha256 `582b829e8d58b86c909a178518059e4f24ff5ec42349c38181dfdaf8b4a9215a`), and produced the 487,860-byte `boost`/`argmax` export now shipped in `tank/runscript.js` as live official MAIN **version 13** (sha256 `3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04`; receipt `docs/tank/traces/2026-12-02_v10_finetune_main_tip/`, `docs/tank/MODEL.md`, `docs/tank/REPORT.md`).

The train directory is `docs/tank/traces/2026-12-01_08hkt/`. The 30 Nov one-shot under `docs/tank/traces/2026-11-30_oneshot_official_main/` stays on the branch and is not the default.

There are three flies:

- **First fly (done):** constant 3e-5 for 4 epochs, place-weighted NLL, written to `runs/finetune_official_2026-12-01/`. Output weights sha256 `446804c9981e4ed6be6fe525ae1690c6608b17a78abf7ebf9921b62262a3ff89`. Figures: `docs/tank/traces/2026-12-01_finetune_first/`.
- **Second (warm) fly (done):** the same place-weighted NLL with a warmup to 1e-4, a cosine, the KL backoff and best-holdout-NLL selection, written to `runs/finetune_official_2026-12-01_warm/`. It stopped on `kl` at epoch 3 after 5 undone steps, with holdout NLL −0.94%. 2.89% of held-out decisions changed. Weights `37e06b858b02b3741fd564e188bfe3a1749b194f280c24e155369d655103c8dd`, export `80bfe2b8…`. Its first 200 validation seeds against the league weights gave delta +0.03 with lb +0.0015, so it placed worse on those seeds. The other validation chunks were still running on gpu2gate1 when this was written, and no 1200-seed result is assumed. Figures: `docs/tank/traces/2026-12-02_finetune_warm/warm_run.json`.
- **Third fly (done — job `146788`, shipped as official MAIN version 13):** the league's advantage objective on official outcomes. The KL penalty follows a controller. Epochs are chosen by held-out advantage gain and by a 200-seed dev screen against the league weights, and the league weights are kept when nothing beats them. Output goes to `runs/finetune_official_2026-12-01_adv/`. Job `146788` selected epoch 2 (`582b829e…`) and exported `3f7fbae5…` (`docs/tank/traces/2026-12-02_v10_finetune_main_tip/`).

Why the third fly differs: the warm fly is the reference showing that NLL-only fine-tuning on our own argmax was not meaningful. `docs/tank/V10_FINETUNE_REVIEW.md`, from "The warm fly" onward, has the evidence and the formulas.

`finetune.sbatch` and `config.finetune.json` now default to the third fly. Both refuse an output directory that already holds `weights/latest.bin` or `finetune.json`, so neither earlier fly can be overwritten.

Prior live official MAIN at trace-collection time (verified from `GET /api/v1/me/competitions` and `GET /api/v1/me/competitions/{tank}/versions/12` on 30 Nov 2026, before the 2 Dec 2026 version-13 tip):

- version **12** (superseded on 2 Dec 2026 by version **13**, `3f7fbae5…`)
- code hash `0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe`
- source 487860 bytes, loadout boost, mode argmax
- created `2026-11-30T03:22:33.382754+00:00` (11:22:33 HKT)

The version GET does not re-serve `request_id` or `effective`. The confirm that created this `created_at` and this code hash is request `07641e74-cd08-59fa-a730-f0e4c13abcd9`, effective `next_round`, target round `2026-11-30T03:25:00Z` (11:25 HKT).

## Train set status

`docs/tank/traces/2026-12-01_08hkt/` holds the window. `manifest.json` has `fetch_status: complete`, so `finetune.sbatch` does not stop for a blocked corpus. It still exits if the league weights are missing or the hash is wrong.

Verified against the attached inventory, 272/272 training sha256 values match. No job is missing and no extra job is present. This checkout did not call the official API; the bodies are the attached jobs and training archive.

- 231 version-12 matches in `jobs/` and `training/`, 109,650 rows, places 50 / 64 / 66 / 51, code hash `0330b221…`. All 231 passed the boost and fault admission.
- 41 version-11 matches in `excluded/v11/`, 19,667 rows, hash `f597fd34…`. Not trained.
- 16 of 288 five-minute slots have no `mine=true` job, including 14:20–14:35 HKT 30 Nov. The full list is in the manifest.
- Replay sha256 values are recorded. Replay files are not on the branch.

Label pass of the 231 version-12 files (zero weights, 4 processes): 231/231, 0 unsayable rows, 89,494 positive-weight rows, 20,156 place-4 rows. The newest fifth, 46 matches from `2026-11-30T19:55:06Z` through `2026-11-30T23:40:17Z`, is the holdout. 185 matches are the update.

The advantage objective keeps place 4, so its update has 87,204 train rows (85 steps of 1024) and 22,446 holdout rows (`docs/tank/traces/2026-12-02_finetune_warm/standin_run.json`). Every row's `board` matched `me.score`, so the reward rebuilt for all 109,650 rows (`advantage_signal.json`). The one-shot label pass still describes only `2026-11-30_oneshot_official_main`.

Official TEST was still the iteration-1100 observe export, code hash `26869856d763549bfe6ea1bb8dc88bab213441c35bca3a1a475a36b1eb26ea9a`. Those traces are not in this directory.

The finished weights are not in git. Place the Stage 2 file from job 144362 at the repository-relative path:

```text
runs/main1/weights/latest.bin
sha256 a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4
```

`trained_decisions` on that run was 2000107094 at iteration 7340. The bin does not store the count. By default, if the file is missing or the hash differs, the job exits before training (for from-scratch reproduction with newly trained Stage 2 weights, pass `EXPECT=<new_sha256>` or `EXPECT=any` to `finetune.sbatch`, or `--weights-sha256` to `tank.v10.finetune`; see `docs/reproduction/README.md`).

## Checkout

From the `agx-cool` repository root on `main` (for a fresh clone, `git clone https://github.com/jacky-wong9273/agx-cool.git && cd agx-cool`):

```bash
sha256sum runs/main1/weights/latest.bin
```

To reproduce the third (advantage) fly, `runs/main1/weights/latest.bin` must match `a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4` (league). If the earlier fly directories are also present in `runs/`, their checksums are:

- `a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4` (league);
- `446804c9…` (`runs/finetune_official_2026-12-01/weights/latest.bin`, first fly);
- `37e06b85…` (`runs/finetune_official_2026-12-01_warm/weights/latest.bin`, warm fly).

Leave any existing fly directories where they are. The job writes `runs/finetune_official_2026-12-01_adv/`. The 1200-seed warm-fly chunks on gpu2gate1 ran the `501b9d4` code and are not touched by this job.

Optional provenance check, on CPU. It rebuilds the boost/argmax export of the league weights and should print `487860 0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe`, the live MAIN version-12 size and code hash. A match confirms that the training labels are this actor's own argmax play. A mismatch means this checkout's `agent.js` or `export.py`, or the league `run.json`, differs from the one that built version 12.

```bash
python3 -c 'import hashlib,json,numpy as np; from tank.v10.export import build; w=np.fromfile("runs/main1/weights/latest.bin","<f4"); t=json.load(open("runs/main1/run.json"))["trained_decisions"]; s=build(w,{"mode":"argmax","loadout":"boost"},"trained on %d decisions (run.json)." % t).encode(); print(len(s), hashlib.sha256(s).hexdigest())'
```

Optional, no weights: `python3 -m tank.v10.finetune --signal` prints the reward signal of the corpus. It should equal `docs/tank/traces/2026-12-02_finetune_warm/advantage_signal.json`.

## Launch

Same node class as the v10 league job: HKU `gpu2gate1`, partition `batch`, one GPU, RTX 4080 SUPER, `--cpus-per-task=4`. `rollout.workers` is 4: the label processes and the screen processes. No `bench.json` in this tree names a different winner inside the 4-CPU farm cap, so the fine-tune does not call `apply-workers`. The league config's 12 is the pre-bench initial and is not used here.

```bash
mkdir -p runs/slurm
sbatch tank/v10/finetune.sbatch
```

Slurm opens `runs/slurm/` relative to the directory you submit from, before the script `cd`s to `REPO_ROOT`. Submit from the `agx-cool` repository root.

The script asks for 4 hours. Labelling and training took 20.9 s on this node in the warm fly (`warm_run.json` `reported.seconds`), and `max_hours` 2 caps training. The screen then plays up to 3 candidates and one league arm on 200 dev seeds with 4 workers. The warm fly's first validation chunk played 2 arms on 200 seeds in 2209 s on 2 workers. Twice the arms on twice the workers is therefore an estimate of roughly 40 minutes, not a measurement.

The screen writes `screen_rows.jsonl` as seeds finish. Its hosts restart and recycle as in `docs/tank/EVALUATION.md` section 11. If the job dies during the screen, `finetune.json` says `verdict: "screen_pending"`, and this resumes it:

```bash
python3 -m tank.v10.finetune --screen-only --out runs/finetune_official_2026-12-01_adv
```

The sbatch exports only when the verdict is `candidate`. `EVAL=1` (the default) then runs `export` into the fine-tune directory with `--loadout boost --mode argmax`. With `keep_league` it prints the verdict and exits 0 without an export. The export keeps the documented seat bars at 5.0s / 50.0 ms / 1.0s.

## Confirm a candidate

Only a `candidate` verdict leads here. The bar is the 1200-seed paired validation of the fine-tune against the league weights it started from, with one-sided 95% `ub` < 0. `finetune.json` `confirm` holds the single-run command. Chunks of 200 survive a host death better, and each writes and resumes its own rows file:

```bash
for first in 0 200 400 600 800 1000; do
  python3 -m tank.v10.evaluate \
    --candidate v10:runs/finetune_official_2026-12-01_adv/weights/latest.bin:boost:argmax \
    --reference v10:runs/main1/weights/latest.bin:boost:argmax \
    --split validation --allow-validation --first $first --seeds 200 \
    --pool calibration --workers 2 \
    --out runs/finetune_official_2026-12-01_adv/val_vs_league_$first.json
done
python3 -m tank.v10.evaluate --merge runs/finetune_official_2026-12-01_adv/val_vs_league_{0,200,400,600,800,1000}.json \
  --out runs/finetune_official_2026-12-01_adv/val_vs_league.json
```

Re-running a chunk after a death resumes it from `val_vs_league_<first>.json.rows.jsonl`. The merged report is the single 1200-seed estimator (`docs/tank/EVALUATION.md` section 11). In it:

- `delta` is candidate minus league mean place, so negative is better.
- `ub` is the one-sided 95% upper bound.
- `seed_ranges` lists the six chunks, and `contiguous` must be true.

Read the fine-tune as no better than the league weights unless `ub` < 0. The screen's dev delta is not this bar. It chose among epochs, so it is biased toward luck.

The same `--merge` pools the warm fly's validation chunks, written by the `501b9d4` evaluate, once all six have finished (`docs/tank/traces/2026-12-02_finetune_warm/merge_check.json`).

Other overrides:

- `EVAL=0 sbatch tank/v10/finetune.sbatch` trains and screens, and skips the export.
- `EXPECT=<sha256|any>` (or `WEIGHTS_SHA256=<sha256|any>`, forwarded via `--weights-sha256` to `tank.v10.finetune`) overrides the default `a9759ab1…` Stage 2 weights SHA-256 pin for from-scratch reproduction.
- `OUT=<new dir>` writes elsewhere.
- `CONFIG=<file>` picks another schedule. `finetune.py` still refuses any of these:
  - an `lr` of 3e-4 or more;
  - a `kl_coef` of 0 or less;
  - a config without a `screen`, or with a screen on validation or test, or with `max_delta` above 0;
  - an output directory that already holds a fine-tune.
- `"objective": "nll"` in a config reproduces the place-weighted NLL of the first two flies.

## Watch

```bash
squeue -u "$USER"
tail -f runs/slurm/tank-v10-finetune-<jobid>.out
```

The log starts with `VERSION tank-v10.0 official finetune (advantage)`. Each epoch then prints one JSON line with these fields:

| Field | Meaning |
|---|---|
| `steps`, `undone` | steps attempted, and steps undone for KL, in the epoch |
| `lr`, `lr_scale` | the last rate used; `lr_scale` is 1.0 until the first KL backoff |
| `kl_coef` | the KL penalty β after the controller, never below 0.8 |
| `train_gain`, `holdout_gain` | surrogate gain mean((r − 1)·a) against the league actor; 0 at the league weights |
| `train_nll`, `holdout_nll` | place-weighted NLL, the first two flies' measure; a diagnostic now |
| `holdout_agree`, `holdout_changed` | share of held-out decisions whose argmax is inside the label, and 1 minus that |
| `holdout_changed_adv` | mean a of the logged decision on held-out rows whose argmax changed; negative means the changes left decisions that went badly |
| `holdout_kl` | mean KL to the league actor on the holdout |
| `minibatch_kl`, `kl_mean`, `kl_max` | KL after the last step, and over the epoch's kept steps |
| `seconds` | elapsed time |

After training, one summary line prints, and then the screen line `{"verdict": …, "selected_epoch": …, "screen": [...]}`.

The run directory holds:

- `run.json`, `finetune.json`, `log.jsonl`;
- `weights/epoch_<k>.bin` for each candidate;
- `screen_rows.jsonl`;
- with `candidate` only: `weights/latest.bin` and, when `EVAL=1`, `tank_v10_finetune_export.js` and its `.check.json`.

`finetune.json` adds these fields to the second fly's:

- `objective`;
- `advantage`: λ, clip, the critic, the raw mean and sd of A, and `train_by_place`;
- `zero_weight_rows_in_update`, `holdout_gain_after`, `holdout_changed_adv_after`, `selection_score`;
- `candidates` (epoch, file, sha256, held-out gain, NLL, agreement and KL);
- `kl_coef_end`;
- `screen` (every candidate's paired dev result, `chosen_epoch` and the rule);
- `verdict`, `selected_epoch`, `latest_weights_sha256`, `confirm`.

`trace_code_hash` replaces the second fly's `code_hash`. It is the MAIN export that played the traces, not the hash of any export of this fine-tune. `gates_passed` in the check file is the export check. Nothing in that directory is submitted.

Reading it:

- **Agreement before should be close to 1.** The labels are the league actor's own argmax play, so `holdout_agree_before` should be close to 1 (0.999946 in the warm fly). If it is not, stop and find out why.
- **A candidate needs a positive held-out gain.** An epoch counts only if `holdout_gain` > 0 and its holdout NLL is not 5% above the start. A lower holdout NLL alone does not count.
- **`keep_league` is an honest result.** It means no epoch beat the league weights on the held-out matches, or no candidate beat them on the dev seeds. There is then no `latest.bin`, and the base league weights stay unchanged.
- **`candidate` is not a tip.** It sends the chosen epoch to "Confirm a candidate".

Stop reasons in `finetune.json`:

- `null` — all configured epochs ran.
- `holdout_plateau` — `holdout_patience` (2) epochs in a row did not improve on the best held-out gain.
- `holdout_nll` — an epoch raised the holdout weighted NLL by more than 5% over the league weights. That epoch is never a candidate.
- `kl` — a minibatch moved the actor more than 1.5 × `kl_target` (0.003) from the frozen league actor after `kl_backoffs` (4) earlier overshoots. Each overshoot undoes its step, restoring both the weights and the Adam state, and divides the rest of the schedule by 1.5.
- `max_hours` — the 2-hour cap inside the trainer.

The holdout is checked after every epoch, including a partial epoch cut short by `kl` or `max_hours`.

## What the update is

Own official MAIN `training.jsonl` only, source hash `0330b221…`. Opponent names stay in the manifest. Opponent actions are not labels, and no other bot's code or weights are read.

The update is the league's own objective, computed from the outcomes of our decisions:

- **Reward.** The score potential Φ at each of our decisions, rebuilt from every seat's points in the observation `board`, and the place utility u at the end.
- **Advantage.** A = `ppo.gae` with Φ as the critic and λ 0.98, centred and scaled on the train rows.
- **Step.** The league's clipped surrogate on the logged decision, with r = π / π_league and clip 0.2, plus β × KL to the frozen league actor.
- **Rows.** Place 4 is in the update, so losing decisions are pushed down. Rows the v10 option list cannot say are dropped.
- **Holdout.** The newest fifth of the matches, by `created_at`, is held out.

Schedule (`config.finetune.json` `update`):

- 1024-row minibatches, full batches only: 85 per epoch.
- A linear warmup over epoch 1 to 1e-4, then a cosine to 1e-5 by the end of epoch 8.
- `kl_coef` 0.8 as the floor of the controller, `kl_adapt` 0.1 and `kl_coef_max` 16.
- `kl_target` 0.003, `kl_stop` 1.5, `kl_backoff` 1.5 and `kl_backoffs` 4.
- `holdout_nll_rise` 0.05, `holdout_patience` 2.

Screen (`config.finetune.json` `screen`): dev seeds 0–199, the calibration pool, at most 3 candidates and `max_delta` 0.

The rate stays under the league actor's 3e-4, and the seat bars are unchanged.

## A later dump

`python3 -m tank.v10.official_fetch` is a manual one-shot. It is not the 08:00 HKT daily collector. Point a later directory at the same trainer:

```bash
python3 -m tank.v10.official_fetch --out docs/tank/traces/<window>
DATA=docs/tank/traces/<window> OUT=runs/finetune_official_<window> sbatch tank/v10/finetune.sbatch
```

The fetch keeps only the code hash in `config.finetune.json`. A new live official version is a change to `code_hash` and `weights_sha256` in that config, after the new entry is verified. The trainer does not need a rewrite. A later dump should also move `screen.first`, so its screen does not reuse the dev seeds an earlier fly chose on.

If a fine-tuned actor ever goes live, its own traces are the next train set, and it becomes the KL base (`weights`, `weights_sha256`). Do not fine-tune a different actor on these version-12 traces: the logged decisions, and so the ratio r, would then belong to another actor. Self-play from the league actor is assessed, and not built, in `docs/tank/V10_SELFPLAY_FEASIBILITY.md`.
