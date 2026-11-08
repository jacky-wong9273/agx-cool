# tank traces

`main` does not store match dumps. Training and match data live on the revision’s train branch, inside that version’s folder.

Daily consolidate previously used `data/tank/` on `dev`. That path is retired for new runs.

`2026-11-06_sc1_ea180f6d482e_tip.json` is the MAIN sc1 tip record: why this file was posted, the hashes, and the pre-registered keep-or-rollback rule. It is not a match dump.

`2026-11-06_20hkt_sc1_first50_keep.json` is the 20:32 HKT gate: KEEP, because the sc1 block’s `live.py rate` point rating is 3200 and the v7 block’s is 2120. The match rows, the jobs passed to `rate`, and the board snapshot sit beside that file. `2026-11-06_20hkt_weak/` holds the four last-place training exports cited by `2026-11-06_20hkt_weak_rounds.md`. The other gate exports were hashed into the match rows and are not stored here.

`2026-11-07_12hkt_keep.json` is the 12:40 HKT cycle: KEEP again. It records the live version hashes, the 283-match hash check, and the `live.py rate` windows. The match rows, the 399 jobs passed to `rate`, and the frozen board sit beside that file. `2026-11-07_12hkt_weak_rounds.md` is a candidate note. Those exports were hashed into the match rows and are not stored here.

`2026-11-07_16hkt_keep.json` is the 16:24 HKT cycle: KEEP again. The fresh 54-match window after the 12:40 scale cutoff rates 2360 against v7’s 2130, and the rollback bound on (v7 − fresh) stays below zero. Ordinals 284–328 are the new match rows. The 453 jobs passed to `rate` and the frozen board sit beside that file. `2026-11-07_16hkt_weak_rounds.md` is a candidate note. Those exports were hashed into the match rows and are not stored here.

`2026-11-07_20hkt_keep.json` is the 20:31 HKT cycle: KEEP again. The fresh 48-match window after the 16:24 cutoff rates 2280 against v7’s 2130, and the rollback bound on (v7 − fresh) stays below zero. Ordinals 329–376 are inside the rate. Ordinals 377–378 were hashed after the rate list was frozen. The 501 jobs passed to `rate` and the frozen board sit beside that file. `2026-11-07_20hkt_weak_rounds.md` is a candidate note. Those exports were hashed into the match rows and are not stored here.

`2026-11-08_08hkt_keep.json` is the 08:18 HKT cycle: KEEP again. The fresh 137-match window after `79f16768` rates 2110 on the refit, the same as refit v7, and the rollback bound on (v7 − fresh) stays below zero. At the frozen scale s = 1000 the same window rates 2090 against v7’s 2130, and that bound stays below zero too. Ordinals 379–515 are the new match rows. The 640 jobs passed to `rate` and the frozen board sit beside that file. `2026-11-08_08hkt_weak_rounds.md` is a candidate note. Those exports were hashed into the match rows and are not stored here.

`2026-11-08_12hkt_keep.json` is the 12:22 HKT cycle: KEEP again. The fresh 46-match window after `e0c0f964` rates 2220 on the refit, against refit v7 at 2110, and the rollback bound on (v7 − fresh) stays below zero. The window is short of 50 jobs. At fixed s = 1000 the same window rates 2210 against this board's v7 of 2120, and that bound stays below zero too. Ordinals 516–561 are inside the rate. Ordinals 562–563 were hashed after the rate list was frozen. The 686 jobs passed to `rate` and the frozen board sit beside that file. `2026-11-08_12hkt_weak_rounds.md` is a candidate note. Those exports were hashed into the match rows and are not stored here.

`2026-11-08_16hkt_keep.json` is the 16:12 HKT cycle: KEEP again. The fresh 43-match window after `3c8fd3d5` rates 2290 on the refit, against refit v7 at 2100, and the rollback bound on (v7 − fresh) stays below zero. The window is short of 50 jobs. At fixed s = 1000 the same window rates 2290 against this board's v7 of 2120, and that bound stays below zero too. Ordinals 564–606 are inside the rate. Ordinals 607–610 were hashed after the rate list was frozen. The 731 jobs passed to `rate` and the frozen board sit beside that file. `2026-11-08_16hkt_weak_rounds.md` is a candidate note. Those exports were hashed into the match rows and are not stored here.
