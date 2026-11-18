# Sealed 財多身子弱 training projections

These 54 files are the public `training.jsonl` bodies sealed for paradigm `caiduo-hbc-line-v1`. `caiduo-hbc-line-v2` and `caiduo-hbc-line-v3` read the same bytes. The name of each file is `{job_id}_seat{seat}.jsonl`. The sha256, byte size, and row count are the sealed values in `docs/poker/traces/2026-11-14_caiduo_hbc_line.json`. The file list for this checkout is `docs/poker/traces/2026-11-15_caiduo_hbc_sealed.json`.

The original four holdout jobs are four of these files (`in_original_holdout4` in the manifest). There is no second corpus.

`train.sbatch` copies matching files to `$HOME/caiduo-hbc/data` and trains from that copy. The job writes `fetch_log.json` and `replays/` beside the copy, outside this directory. A missing file or a sha256 mismatch fails the job. The locked sbatch does not download replacements.
