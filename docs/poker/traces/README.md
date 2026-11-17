# poker traces

`main` does not store match dumps. Training and match data live on the revision’s train branch, inside that version’s folder.

`2026-11-06_20hkt_readonly.json` is the 20:32 HKT read-only health snapshot for MAIN v10 and the TEST fold/check tip. It is not a match dump.

`2026-11-07_12hkt_readonly.json` is the 12:40 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump.

`2026-11-07_16hkt_readonly.json` is the 16:24 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump.

`2026-11-07_20hkt_readonly.json` is the 20:31 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-08_08hkt_readonly.json` is the 08:18 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-08_12hkt_readonly.json` is the 12:22 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-08_16hkt_readonly.json` is the 16:12 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-08_20hkt_readonly.json` is the 20:36 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-09_04hkt_readonly.json` is the 04:47 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-09_08hkt_readonly.json` is the 08:46 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-09_12hkt_readonly.json` is the 12:43 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-09_16hkt_readonly.json` is the 16:45 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

Daily consolidate previously used `data/poker/` on `dev`. That path is retired for new runs.

`2026-11-10_08hkt_readonly.json` is the 08:46 HKT read-only snapshot for MAIN v10. It hash-checks one completed export and does not recompute the mbb window. It is not a match dump.

`2026-11-14_caiduo_hbc_line.md` seals a behavior-cloning paradigm for poker rank-2 財多身子弱 (`1793c2a2-0309-4ada-b684-63f7b36033f2`). It cites unmerged PR 216 and does not fit a model, add a tip, or change `poker/runscript.js`. When that note was written, the 54 training files were not in git.

`2026-11-14_caiduo_hbc_impl.md` is the trainer for that paradigm. It does not change the sealed split, does not start a GPU job, and does not tip.

`2026-11-15_caiduo_hbc_deps.md` records the conda-base CUDA torch install inside that same sbatch. It does not start a GPU job and does not tip.

`2026-11-15_caiduo_hbc_sealed.md` vendors those 54 sealed projections into `poker/caiduo_hbc/data` so the locked sbatch can run with `agx_cool_api_key` unset. It does not start a GPU job and does not tip.

`2026-11-17_caiduo_hbc_size.md` records the v1 first fit (best inner exact 1583/3877) and locks `caiduo-hbc-line-v2`: the same bars and the same net, with the size loss measured in big blinds. It does not start a GPU job, does not open the holdout, and does not tip.

`2026-11-17_caiduo_hbc_size_bb_v2/why.md` is the job 141271 diagnosis. Best inner exact is 1341/3877 at epoch 8. The log1p term fell from 1.118 to 0.675 while both-raise exact stayed at or below 6/1000, and inner type stalled near 2400 against the v1 climb past 3000. `diagnosis.json` is the epoch table, the checkpoint forwards, and the trunk-gradient ratios. There is no locked next recipe, no new run directory, and no GPU job.
