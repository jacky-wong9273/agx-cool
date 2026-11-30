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

`2026-11-18_caiduo_hbc_bb_offset/why.md` is the measurement design for `caiduo-hbc-line-v3`: a trainable big-blind offset size head, with the size loss stopped before the shared trunk, in `$HOME/caiduo-hbc/runs/size-bb-offset-stopgrad`. The bars are unchanged. v2 job 141271 stayed at inner exact 1341/3877. That note does not claim a G2 pass.

`2026-11-20_training_paradigm/` records the result of that measurement. Job 141877 missed: best epoch 14, inner exact 1600/3877, type 2979/3877, postflop 299/1694, both-raise 21/1400, train exact 6017/13658, legality 0, G1 false, G2 false, G3 null. `TRAINING_PARADIGM.md` is the forward plan. It locks no trainer. It does not start a GPU job, does not open the holdout, does not retip GUI-MOCK-1, and does not tip.

`2026-11-23_menu_engine_reads/` is the two CPU reads that plan left open, run on the sealed train split. The menu was declared before the count: 1,087 of 6,198 train raises hit it and 5,111 missed, so the size-menu clone path is closed for this menu. The local engine replays the chips of all 13,658 train decisions and still disagrees on the action word for 3,349 unopened streets (`bet` in the engine, `raise` in the observation) and on `canRaise` for 83 empty intervals. A distilled `act()` fits the recorded 4 MiB and 0.2 s budget. CFR was not run. The verdict of that read is neither path. No trainer, no sbatch, no tip. The bars are unchanged.

`2026-11-23_engine_label_correction/` corrects those two labels and remeasures the same train split. `legal` says `raise` on an unopened street. `canRaise` is true on a short shove with chips above the call. The 3,349 and 83 faults go to 0, and the chip fields stay matched. The action log still records a postflop open as `bet`, which already matched, and still names the all-in class `allin`, which the sealed log does not. The menu is not recounted. CFR was not run. No trainer, no sbatch, no tip. The bars are unchanged.

`2026-11-23_cfr_blueprint/` locks `cfr-blueprint-v1`. The engine log now records an aggressive all-in as `bet` or `raise`, and the request stays `allin`. The trainer is external-sampling Monte Carlo CFR on the local 6-max engine, distilled into one `act(view)`, with `poker/cfr_blueprint/train.sbatch` left unsubmitted. The sealed train split was remeasured: 13,658 of 13,658 replay, 63,316 legal abstract decodes, and the five one-chip chops match the engine. Holdout was not parsed. No Nash claim, no clone claim, no tip. The bars are unchanged.

`2026-11-30_cfr_blueprint_cli/` records the first farm submit of that sbatch. The dependency check passed and the process exited 2 on `unrecognized arguments: train`. The sbatch line stays `python -m poker.cfr_blueprint train --run-dir "$RUN"`. The module accepts `train`, and `--probe` stays the CPU check. The header, the 2,000 cycles, and the 6.5 hour wall are unchanged. No GPU job was started from this revision. No tip. The bars are unchanged.
