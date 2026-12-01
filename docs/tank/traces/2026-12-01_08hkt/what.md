# What is here, and how to fill it

On the branch right now: this note, `why.md`, and `manifest.json` with `fetch_status` `blocked`. There are no `training.jsonl` bodies. `tank/v10/finetune.py` and `finetune.sbatch` exit on that status before they train.

When a valid official MAIN key is available:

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

That uses `GET /api/v1/jobs?mine=true`, then `GET /api/v1/jobs/{id}` and `GET /api/v1/jobs/{id}/training.jsonl`. It checks each training sha256 against the inventory. Version 12 files that pass the boost and fault rules land in `jobs/` and `training/` with `included_in_corpus` true. Version 11 files land in `excluded/v11/`. Replay is not downloaded. A mismatch exits after the manifest records `inventory_check`.

A flat copy of the box `training.jsonl` files into `training/` is also readable: the loader drops hash `f597fd34…` and anything under a directory named `excluded`. Do not commit the 1.1 GB replay tree.

The 30 Nov one-shot at `docs/tank/traces/2026-11-30_oneshot_official_main/` stays on the branch. It is a subset of this window and is not the sbatch default.
