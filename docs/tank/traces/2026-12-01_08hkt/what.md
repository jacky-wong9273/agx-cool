# What is on this branch

Bodies came from the attached jobs and training archive of `/workspace/tank-v10-official-traces/2026-12-01_08hkt`. This checkout did not call the official API. No row was invented.

- `jobs/` and `training/`: 231 version-12 matches. These are the files the trainer reads.
- `excluded/v11/jobs/` and `excluded/v11/training/`: 41 version-11 matches. Not trained.
- `jobs_index.json`: the 272 `mine=true` list rows inside the window.
- `manifest.json`: `fetch_status` is `complete`. Per-job sha256, the 16 missing slots, and the label pass are in it.
- `manifest.md`: the collection note.

Every `training.jsonl` sha256 matches the inventory (272/272). Every job-json sha256 matches the collection manifest (272/272). There were no missing jobs and no extra jobs. Replay sha256 values are recorded and the replay files are not in git.

Label pass of the 231 version-12 files, zero weight blob, 4 workers, place weights 1.0 / 0.35 / 0.05 / 0.0:

- labelled 231, failed 0
- decision rows 109,650
- unsayable 0
- positive-weight rows 89,494
- zero-weight rows 20,156 (the place-4 rows; place 4 has weight 0)
- rows by place 26,036 / 32,943 / 30,515 / 20,156
- newest fifth held out: 46 matches, from `2026-11-30T19:55:06Z` through `2026-11-30T23:40:17Z` (03:55–07:40 HKT 1 Dec). 185 matches stay in the update.

Sixteen of 288 five-minute slots have no `mine=true` job. The list is in `manifest.json` under `gaps`, including 14:20–14:35 HKT 30 Nov.

The sbatch default data is this directory. The first fly wrote `runs/finetune_official_2026-12-01` and the warm fly `runs/finetune_official_2026-12-01_warm`. The default output is now the third fly, `runs/finetune_official_2026-12-01_adv` (`docs/tank/V10_FINETUNE_REVIEW.md`). That fly rebuilds the league reward from the `board` of these files (`docs/tank/traces/2026-12-02_finetune_warm/advantage_signal.json`). It no longer stops for a blocked manifest. It still refuses a missing or wrong `runs/main1/weights/latest.bin`, and it does not write that league directory.
