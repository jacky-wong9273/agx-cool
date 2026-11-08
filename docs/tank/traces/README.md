# tank traces

`main` does not store match dumps. Training and match data live on the revision’s train branch, inside that version’s folder.

Daily consolidate previously used `data/tank/` on `dev`. That path is retired for new runs.

`2026-11-06_sc1_ea180f6d482e_tip.json` is the MAIN sc1 tip record: why this file was posted, the hashes, and the pre-registered keep-or-rollback rule. It is not a match dump.

`2026-11-06_20hkt_sc1_first50_keep.json` is the 20:32 HKT gate: KEEP, because the sc1 block’s `live.py rate` point rating is 3200 and the v7 block’s is 2120. The match rows, the jobs passed to `rate`, and the board snapshot sit beside that file. `2026-11-06_20hkt_weak/` holds the four last-place training exports cited by `2026-11-06_20hkt_weak_rounds.md`. The other gate exports were hashed into the match rows and are not stored here.

`2026-11-07_12hkt_keep.json` is the 12:40 HKT cycle: KEEP again. It records the live version hashes, the 283-match hash check, and the `live.py rate` windows. The match rows, the 399 jobs passed to `rate`, and the frozen board sit beside that file. `2026-11-07_12hkt_weak_rounds.md` is a candidate note. Those exports were hashed into the match rows and are not stored here.

`2026-11-07_16hkt_keep.json` is the 16:24 HKT cycle: KEEP again. The fresh 54-match window after the 12:40 scale cutoff rates 2360 against v7’s 2130, and the rollback bound on (v7 − fresh) stays below zero. Ordinals 284–328 are the new match rows. The 453 jobs passed to `rate` and the frozen board sit beside that file. `2026-11-07_16hkt_weak_rounds.md` is a candidate note. Those exports were hashed into the match rows and are not stored here.

`2026-11-07_20hkt_keep.json` is the 20:31 HKT cycle: KEEP again. The fresh 48-match window after the 16:24 cutoff rates 2280 against v7’s 2130, and the rollback bound on (v7 − fresh) stays below zero. Ordinals 329–376 are inside the rate. Ordinals 377–378 were hashed after the rate list was frozen. The 501 jobs passed to `rate` and the frozen board sit beside that file. `2026-11-07_20hkt_weak_rounds.md` is a candidate note. Those exports were hashed into the match rows and are not stored here.

`2026-11-07_22hkt_v9_why.md` is the measurement for the v9 plan (`docs/tank/plans/PLAN_v9.md`). It is not a keep and not a tip. `2026-11-07_22hkt_v9/sc1_matches.jsonl` is the 399 hashed sc1 matches through `734d10bb`. `early_naked.jsonl` is the 95 early naked center deaths. `raw/` holds the 15 training exports the plan cites. The other exports are hashed on the match rows.

`sc2_2026-11-08/` is the offline DESIGN #1 dig (`docs/tank/DIG_sc2.md`). `paired.json` is sc2 versus sc1 on stream `65_000_000`. `gate_v7.json` is sc2 versus frozen v7 on stream `63_000_000`. `verdict.json` is the PASS/FAIL table. The dig failed the early-naked half bar. It is not a tip.

`sc3_2026-11-08/` is the offline DESIGN #2 dig (`docs/tank/DIG_sc3.md`). `paired.json` is sc3 versus sc1 on stream `65_000_000`. `gate_v7.json` is sc3 versus frozen v7 on stream `63_000_000`. `verdict.json` is the PASS/FAIL table. Early naked is 115/800 against sc1 120/800, and 115/115 of those sc3 deaths had already issued a skill command. Cast stacking stops. It is not a tip.

`2026-11-08_08hkt_keep.json` is the 08:18 HKT cycle: KEEP again. The fresh 137-match window after `79f16768` rates 2110 on the refit, the same as refit v7, and the rollback bound on (v7 − fresh) stays below zero. At the frozen scale s = 1000 the same window rates 2090 against v7’s 2130, and that bound stays below zero too. Ordinals 379–515 are the new match rows. The 640 jobs passed to `rate` and the frozen board sit beside that file. `2026-11-08_08hkt_weak_rounds.md` is a candidate note. Those exports were hashed into the match rows and are not stored here.
