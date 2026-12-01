# Fly the official-MAIN fine-tune

This job fine-tunes the finished tank-v10.0 league actor on our own official MAIN version-12 traces from 08:00 HKT 30 Nov 2026 through 08:00 HKT 1 Dec 2026. It does not tip, does not post, and does not write `tank/runscript.js`. It does not start the league and it does not overwrite `runs/main1`.

The train directory is `docs/tank/traces/2026-12-01_08hkt/`. The output directory is `runs/finetune_official_2026-12-01/`. The 30 Nov one-shot under `docs/tank/traces/2026-11-30_oneshot_official_main/` stays on the branch and is not the default.

Live official MAIN, verified from `GET /api/v1/me/competitions` and `GET /api/v1/me/competitions/{tank}/versions/12` on 30 Nov 2026:

- version **12**
- code hash `0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe`
- source 487860 bytes, loadout boost, mode argmax
- created `2026-11-30T03:22:33.382754+00:00` (11:22:33 HKT)

The version GET does not re-serve `request_id` or `effective`. The confirm that created this `created_at` and this code hash is request `07641e74-cd08-59fa-a730-f0e4c13abcd9`, effective `next_round`, target round `2026-11-30T03:25:00Z` (11:25 HKT).

## Train set status

The daily directory on this branch does not yet hold the bodies. A re-fetch on 1 Dec 2026 stopped at `GET /api/v1/me/competitions` HTTP 401 `invalid_api_key` (`x-request-id` `efd6a38e771d4ea5aaec7dba2b1669e4`) for `agx_cool_api_key`. The inventory file was not on this VM. `sbatch tank/v10/finetune.sbatch` exits on `manifest.json` `fetch_status: blocked` before it trains.

The collection report, not re-checked here, is 272 triples, 231 version-12 matches, 109,650 rows, places 50 / 64 / 66 / 51, and 41 version-11 matches kept out of the update. Fill the directory, then fly:

```bash
python3 -m tank.v10.official_fetch \
  --out docs/tank/traces/2026-12-01_08hkt \
  --since 2026-11-30T00:00:00+00:00 \
  --until 2026-12-01T00:00:00+00:00 \
  --window-name 2026-12-01_08hkt \
  --no-replay \
  --save-excluded \
  --inventory /path/to/2026-12-01_08hkt_train_inventory.json
```

Version 12 training files go in `training/`. Version 11 goes in `excluded/v11/`. Do not commit replay.json. After a successful fetch, `manifest.json` no longer says `blocked`, and the sbatch proceeds. The trainer then labels the v12 files and records unsayable, positive-weight, and zero-weight counts in `finetune.json`.

The one-shot label pass (77 matches, 0 unsayable, 31,534 positive-weight rows) still describes only `2026-11-30_oneshot_official_main`. It is not the daily label pass.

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
git fetch origin cursor/tank-v10-official-finetune-8544
git checkout cursor/tank-v10-official-finetune-8544
sha256sum runs/main1/weights/latest.bin
```

The checksum must be `a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4`. Leave that file where it is. The job writes `runs/finetune_official_2026-12-01/` and does not resume into `runs/main1`.

## Launch

Same node class as the v10 league job: HKU `gpu2gate1`, partition `batch`, one GPU, RTX 4080 SUPER, `--cpus-per-task=4`. `rollout.workers` is 4. That count is the label processes. No `bench.json` in this tree names a different winner inside the 4-CPU farm cap, so the fine-tune does not call `apply-workers`. The league config's 12 is the pre-bench initial and is not used here.

```bash
cd ~/tank
mkdir -p runs/slurm
sbatch tank/v10/finetune.sbatch
```

Slurm opens `runs/slurm/` relative to the directory you submit from, before the script `cd`s. Submit from `~/tank`.

The script asks for 4 hours. Inside the trainer, `max_hours` is 2. `EVAL=1` (the default) then runs `export` into the fine-tune directory with `--loadout boost --mode argmax`. The export keeps the documented seat bars at 5.0s / 50.0 ms / 1.0s. The 1200-seed validation evaluate is not in this job. To export by hand later:

```bash
python3 -m tank.v10.evaluate \
  --candidate v10:runs/finetune_official_2026-12-01/weights/latest.bin:boost:argmax \
  --reference js:tank/scripted/candidates/sc45.js \
  --split validation --allow-validation --seeds 1200 \
  --pool calibration --workers 4 \
  --out runs/finetune_official_2026-12-01/val_boost.json
```

`EVAL=0 sbatch tank/v10/finetune.sbatch` trains and skips the export.

## Watch

```bash
squeue -u "$USER"
tail -f runs/slurm/tank-v10-finetune-<jobid>.out
```

The log starts with `VERSION tank-v10.0 official finetune`. One JSON line per epoch has `train_nll`, `holdout_nll`, and `minibatch_kl`. The run directory then holds `weights/latest.bin`, `run.json`, `finetune.json`, and `log.jsonl`. When `EVAL=1`, it also holds `tank_v10_finetune_export.js` and `tank_v10_finetune_export.js.check.json`. `gates_passed` is the export check. Nothing in that directory is submitted.

Stop reasons in `finetune.json`:

- `null` — the configured epochs finished and the holdout weighted NLL stayed within 5% of the value before the update
- `holdout_nll` — an epoch raised the holdout weighted NLL by more than 5%, and the weights from before that epoch were restored
- `kl` — a minibatch moved the actor more than 1.5 times `kl_target` (0.003) from the frozen league actor, and that step was undone
- `max_hours` — the 2-hour cap inside the trainer

## What the update is

Own official MAIN `training.jsonl` only, source hash `0330b221…`. Place weights are 1.0 / 0.35 / 0.05 / 0.0 for places 1–4. Place 4 does not pull. Rows the v10 option list cannot say are dropped. A KL term keeps the actor near the frozen league weights. The newest fifth of the matches, by `created_at`, is held out of the update. Opponent names stay in the manifest. Opponent actions are not labels.

## A later dump

`python3 -m tank.v10.official_fetch` is a manual one-shot. It is not the 08:00 HKT daily collector. Point a later directory at the same trainer:

```bash
python3 -m tank.v10.official_fetch --out docs/tank/traces/<window>
DATA=docs/tank/traces/<window> OUT=runs/finetune_official_<window> sbatch tank/v10/finetune.sbatch
```

The fetch keeps only the code hash in `config.finetune.json`. A new live official version is a change to `code_hash` and `weights_sha256` in that config, after the new entry is verified. The trainer does not need a rewrite.
