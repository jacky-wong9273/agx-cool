# Fly the official-MAIN fine-tune

This job fine-tunes the finished tank-v10.0 league actor on our own official MAIN version-12 traces from 08:00 HKT 30 Nov 2026 through 08:00 HKT 1 Dec 2026. It does not tip, does not post, and does not write `tank/runscript.js`. It does not start the league and it does not overwrite `runs/main1`.

The train directory is `docs/tank/traces/2026-12-01_08hkt/`. The 30 Nov one-shot under `docs/tank/traces/2026-11-30_oneshot_official_main/` stays on the branch and is not the default.

There are two flies:

- **First fly (done):** constant 3e-5 for 4 epochs, written to `runs/finetune_official_2026-12-01/`. Output weights sha256 `446804c9981e4ed6be6fe525ae1690c6608b17a78abf7ebf9921b62262a3ff89`. It stays where it is as the conservative baseline. Its figures are in `docs/tank/traces/2026-12-01_finetune_first/`.
- **Second fly (not started):** warmup to a peak of 1e-4, then a cosine down to 1e-5, at most 8 epochs. The best-holdout epoch is kept, and a KL overshoot backs off the rate. Output goes to `runs/finetune_official_2026-12-01_warm/`. The reasons are in `docs/tank/V10_FINETUNE_REVIEW.md`.

`finetune.sbatch` and `config.finetune.json` now default to the second fly. Both refuse an output directory that already holds `weights/latest.bin` or `finetune.json`.

Live official MAIN, verified from `GET /api/v1/me/competitions` and `GET /api/v1/me/competitions/{tank}/versions/12` on 30 Nov 2026:

- version **12**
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

Label pass of the 231 version-12 files (zero weights, 4 processes): 231/231, 0 unsayable rows, 89,494 positive-weight rows, 20,156 place-4 rows at weight 0. The newest fifth, 46 matches from `2026-11-30T19:55:06Z` through `2026-11-30T23:40:17Z`, is the holdout. 185 matches are the update. The one-shot label pass still describes only `2026-11-30_oneshot_official_main`.

Official TEST was still the iteration-1100 observe export, code hash `26869856d763549bfe6ea1bb8dc88bab213441c35bca3a1a475a36b1eb26ea9a`. Those traces are not in this directory.

The finished weights are not in git. On the GPU host they are the Stage 2 file from job 144362:

```text
$HOME/tank/runs/main1/weights/latest.bin
sha256 a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4
```

`trained_decisions` on that run was 2000107094 at iteration 7340. The bin does not store the count. If the file is missing or the hash differs, the job exits before training.

## Checkout

On the GPU host, from the tank tree (`~/tank` is the repo root):

```bash
cd ~/tank
git fetch origin cursor/tank-v10-finetune-warm-selfplay-037f
git checkout cursor/tank-v10-finetune-warm-selfplay-037f
sha256sum runs/main1/weights/latest.bin
sha256sum runs/finetune_official_2026-12-01/weights/latest.bin
```

The first checksum must be `a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4`. The second is the first fly, `446804c9981e4ed6be6fe525ae1690c6608b17a78abf7ebf9921b62262a3ff89`. Leave both files where they are. The job writes `runs/finetune_official_2026-12-01_warm/`. It does not resume into `runs/main1` and does not touch the first fly.

Optional provenance check, on CPU. It rebuilds the boost/argmax export of the league weights and should print `487860 0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe`, the live MAIN version-12 size and code hash. A match confirms that the training labels are this actor's own argmax play. A mismatch means this checkout's `agent.js` or `export.py`, or the league `run.json`, differs from the one that built version 12.

```bash
python3 -c 'import hashlib,json,numpy as np; from tank.v10.export import build; w=np.fromfile("runs/main1/weights/latest.bin","<f4"); t=json.load(open("runs/main1/run.json"))["trained_decisions"]; s=build(w,{"mode":"argmax","loadout":"boost"},"trained on %d decisions (run.json)." % t).encode(); print(len(s), hashlib.sha256(s).hexdigest())'
```

## Launch

Same node class as the v10 league job: HKU `gpu2gate1`, partition `batch`, one GPU, RTX 4080 SUPER, `--cpus-per-task=4`. `rollout.workers` is 4. That count is the label processes. No `bench.json` in this tree names a different winner inside the 4-CPU farm cap, so the fine-tune does not call `apply-workers`. The league config's 12 is the pre-bench initial and is not used here.

```bash
cd ~/tank
mkdir -p runs/slurm
sbatch tank/v10/finetune.sbatch
```

Slurm opens `runs/slurm/` relative to the directory you submit from, before the script `cd`s. Submit from `~/tank`.

The script asks for 4 hours. Inside the trainer, `max_hours` is 2. `EVAL=1` (the default) then runs `export` into the fine-tune directory with `--loadout boost --mode argmax`. The export keeps the documented seat bars at 5.0s / 50.0 ms / 1.0s.

The 1200-seed validation evaluate is not in this job. Run it afterwards. The first comparison is the one that decides: the fine-tune against the league weights it started from. The labels are that actor's own play, so beating sc45 alone shows nothing new.

```bash
python3 -m tank.v10.evaluate \
  --candidate v10:runs/finetune_official_2026-12-01_warm/weights/latest.bin:boost:argmax \
  --reference v10:runs/main1/weights/latest.bin:boost:argmax \
  --split validation --allow-validation --seeds 1200 \
  --pool calibration --workers 4 \
  --out runs/finetune_official_2026-12-01_warm/val_vs_league.json

python3 -m tank.v10.evaluate \
  --candidate v10:runs/finetune_official_2026-12-01_warm/weights/latest.bin:boost:argmax \
  --reference js:tank/scripted/candidates/sc45.js \
  --split validation --allow-validation --seeds 1200 \
  --pool calibration --workers 4 \
  --out runs/finetune_official_2026-12-01_warm/val_boost.json
```

In each file, `delta` is candidate minus reference mean place, so negative is better, and `ub` is its one-sided 95% upper bound. Read the fine-tune as no better than the league weights unless `ub` in `val_vs_league.json` is below 0. The first fly can be compared the same way by pointing `--candidate` at `runs/finetune_official_2026-12-01/weights/latest.bin`.

Other overrides:

- `EVAL=0 sbatch tank/v10/finetune.sbatch` trains and skips the export.
- `OUT=<new dir>` writes elsewhere.
- `CONFIG=<file>` picks another schedule. `finetune.py` still refuses an `lr` of 3e-4 or more, a `kl_coef` of 0 or less, and an output directory that already holds a fine-tune.

## Watch

```bash
squeue -u "$USER"
tail -f runs/slurm/tank-v10-finetune-<jobid>.out
```

The log starts with `VERSION tank-v10.0 official finetune`. Each epoch then prints one JSON line with these fields:

| Field | Meaning |
|---|---|
| `steps` | steps attempted in the epoch |
| `undone` | steps undone for KL in the epoch |
| `lr` | the last rate used |
| `lr_scale` | 1.0 until the first KL backoff |
| `train_nll`, `holdout_nll` | weighted NLL on the train and holdout rows |
| `holdout_agree` | share of held-out decisions whose argmax is inside the label |
| `holdout_kl` | mean KL to the league actor on the holdout |
| `minibatch_kl` | KL after the epoch's last step |
| `kl_mean`, `kl_max` | over the epoch's kept steps |
| `seconds` | elapsed time |

The run directory then holds `weights/latest.bin`, `run.json`, `finetune.json`, and `log.jsonl`. `finetune.json` adds these run-level fields:

- `best_epoch`, `kl_undone`, `lr_scale`;
- `schedule`, which includes `steps_per_epoch` 69 and `dropped_tail_rows` 394;
- `holdout_agree_before` / `holdout_agree_after` and `train_agree_before` / `train_agree_after`;
- `holdout_kl_after`;
- `label_seconds` and `train_seconds`.

When `EVAL=1`, the directory also holds `tank_v10_finetune_export.js` and `tank_v10_finetune_export.js.check.json`. `gates_passed` is the export check. Nothing in that directory is submitted.

Reading it:

- **Agreement before should be close to 1.** `holdout_agree_before` should be close to 1, because the labels are the league actor's own argmax play. If it is not, stop and find out why before reading the rest.
- **The agreement change is how much play changed.** The fall from `holdout_agree_before` to `holdout_agree_after` is about the share of held-out decisions whose deployed choice changed. A lower holdout NLL with unchanged agreement is sharpening only, and the argmax export then plays like MAIN version 12.
- **`best_epoch` 0 means no change.** The run kept the league weights, because no epoch beat them on the holdout.

Stop reasons in `finetune.json`. The saved weights are always those of `best_epoch`, the epoch with the lowest holdout weighted NLL. Epoch 0, the league weights, counts as a candidate.

- `null` — all configured epochs ran.
- `holdout_plateau` — `holdout_patience` (2) epochs in a row did not improve on the best holdout NLL.
- `holdout_nll` — an epoch raised the holdout weighted NLL by more than 5% over the league weights.
- `kl` — a minibatch moved the actor more than 1.5 × `kl_target` (0.003) from the frozen league actor after `kl_backoffs` (4) earlier overshoots. Each overshoot undoes its step, restoring both the weights and the Adam state, and divides the rest of the schedule by 1.5. The overshoot after the fourth cut ends the run.
- `max_hours` — the 2-hour cap inside the trainer.

The holdout is checked after every epoch, including a partial epoch cut short by `kl` or `max_hours`.

## What the update is

Own official MAIN `training.jsonl` only, source hash `0330b221…`. Place weights are 1.0 / 0.35 / 0.05 / 0.0 for places 1–4. Place 4 does not pull. Rows the v10 option list cannot say are dropped. A KL term keeps the actor near the frozen league weights. The newest fifth of the matches, by `created_at`, is held out of the update. Opponent names stay in the manifest. Opponent actions are not labels.

Version 12 is the boost/argmax export of these league weights, so each label is what this actor played. The update is place-weighted self-imitation:

- It mostly sharpens choices the actor already makes, more on rows from matches that placed well.
- It changes argmax play only where it tips a near-tie.

`docs/tank/V10_FINETUNE_REVIEW.md` has the first-fly evidence and the second-fly schedule.

Second-fly schedule (`config.finetune.json` `update`):

- 1024-row minibatches, full batches only: 69 per epoch.
- A linear warmup over epoch 1 from 1.45e-6 to 1e-4, then a cosine to 1e-5 by the end of epoch 8.
- `kl_coef` 0.8, `kl_target` 0.003, `kl_stop` 1.5, `kl_backoff` 1.5, `kl_backoffs` 4.
- `holdout_nll_rise` 0.05, `holdout_patience` 2.

The rate stays under the league actor's 3e-4, and the seat bars are unchanged.

## A later dump

`python3 -m tank.v10.official_fetch` is a manual one-shot. It is not the 08:00 HKT daily collector. Point a later directory at the same trainer:

```bash
python3 -m tank.v10.official_fetch --out docs/tank/traces/<window>
DATA=docs/tank/traces/<window> OUT=runs/finetune_official_<window> sbatch tank/v10/finetune.sbatch
```

The fetch keeps only the code hash in `config.finetune.json`. A new live official version is a change to `code_hash` and `weights_sha256` in that config, after the new entry is verified. The trainer does not need a rewrite.

If a fine-tuned actor ever goes live, its own traces are the next train set, and it becomes the KL base (`weights`, `weights_sha256`). Do not fine-tune a different actor on these version-12 traces: the labels would then be another actor's decisions. Self-play from the league actor is assessed, and not built, in `docs/tank/V10_SELFPLAY_FEASIBILITY.md`.
