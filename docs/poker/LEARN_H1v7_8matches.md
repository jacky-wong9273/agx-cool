# LEARN — H1-v7 tip v7 (8 matches, 2026-10-15)

**Source:** agx version 7 · SHA `f8cb1d2` · code_hash `72dbc29446d32fcdffcca97c4c1db96dc636a9c6a6901914c202ec81a213457f` · PR #34 traces `docs/poker/traces/2026-10-15_h1v7_*` · 8 jobs · 1,920 hands · 1,958 decisions. Prior: `LEARN_H1v6_8matches.md` / PR #29; re-smoke `REVIEW_H1v7_f8cb1d2.md` / PR #32; code PR #31.

Jobs: `cbb76a79`, `c8445cbf`, `77c41b1e`, `3eb00e2c`, `957586a2`, `81255275`, `7b2b907e`, `5b4ac1bd`.

## Gate scorecard (Expert re-score)

| Gate | Bar | Result | Call |
| --- | --- | --- | --- |
| Faults | 0 | **0/1958** | PASS |
| Fold-to-open | ≤ 95% | **690/728 (94.8%)** | PASS (v6 was 96.1% MISS) |
| HJ faces | ≤ 95% intent | **182/194 (93.8%)** | PASS (v6 98.5%) |
| UTG faces | ≤ 95% intent | **223/229 (97.4%)** | MISS (v6 98.6%; barely moved) |
| VPIP | ≥ 6.5% | **8.07%** | PASS |
| BB fold vs sized SB | ≤ 90% | **25/31 (80.6%)** | PASS |
| 3-bet uncontested | ≥ 45% | **13/19 (68.4%)** | PASS |
| 4-bet vs our 3-bet | ≤ 20% | **0/19 (0%)** | PASS — keep `LATE_3BET` |
| mbb median | ≥ −60 | **−84.375** | **MISS** |
| Place median | ≤ 4 | **4** | PASS |
| Above T30 | ≥ 80% | **7/8** | PASS |

Mean mbb **+11.7** (two wins +807.5 / +777.0; disaster `7b2b907e` −864.583). Rating 1878.75 → 1847.82; board rank 26.

**Call: HOLD `main`. Keep tip v7 live. `LATE_3BET` stays on. Next cut H1-v8 after bleed dig — do not kill the HJ extend.**

## Pitfalls

1. **HJ thesis worked; UTG face miss is mostly chart + sample luck.** Five sized 3-bets vs HJ opens (SB 99×2, TT, AQs; BB AQo) to 660–900: 4 uncontested, 1 called. Fold-to-open cleared because HJ faces dropped 98.5%→93.8%. UTG faces stayed 97.4%: only HJ is allowed to 3-bet the medium band vs UTG; HJ was never dealt that band vs a sized UTG open (49 fold / 1 all-in). BB/CO/SB folding medium to UTG is correct by chart.

2. **Median mbb regressed −1.8 → −84 while mean stayed positive.** Same high-variance shape as overnight H1-v4 (median −83, mean +318). The gate miss is the middle pair (−118.75 / −50.0), not a legal/fault failure. Do not read this 8-batch as proof the HJ 3-bet line is −EV — those five spots were mostly free pots.

3. **VPIP dipped 8.91%→8.07%.** UTG tighten (drop 77–TT / AJs / KQs) removes early volume; expected. Not the primary mbb story.

4. **CO faces 166/174 (95.4%)** sits just over 95%. Watch next batch; not a retune trigger alone.

5. **Still zero preflop calls.** Continue-in-single-raise remains half-addressed (raise-or-fold only). Hold flat-call until postflop can take one bet.

## Opponent-read (this 8-match pool)

- Field still opens UTG/HJ heavily (229 + 194 faces). Attacking HJ opens with medium 3× is free so far (4-bet 0/19 overall; fold-through 68%).
- SB remains the softest seat to attack (BB-vs-SB fold 80.6%, unchanged).
- Table is not punishing `LATE_3BET` — keep it. Zero 4-bets across v6+v7 sized 3-bet samples (0/16 + 0/19).
- Disaster match `7b2b907e` (−864.6, place 6) dominates the cellar; two big wins (`c8445cbf`, `81255275`) carry the mean. Opponent seat mix / jam frequency in that disaster needs the next trace dig before blaming chart.
- One BTN medium fold vs HJ was a shove to 10k (stack-cap correctly folds) — guard working live.

## Next cut — H1-v8 (ranked)

1. **Keep tip v7 + `LATE_3BET`.** No off-switch. No `main`.
2. **Bleed dig first** on `7b2b907e` (+ the −230 / −206 cellar matches) before changing opens: jam purity, postflop, and whether sized 3-bets that got called lost big. Prefer evidence over widening.
3. **Only if UTG faces stay ≥97% after another ≥8 matches:** extend medium `LATE_3BET` responders vs UTG to CO/BTN (same guards). Do not widen UTG first-in yet — tighten was intentional.
4. **Hold flat-call** for H1-v8.0.
5. **Watch CO faces + c-bet** over the next batch; no size retune on n=19 3-bets.

## Traceability

- Traces: `docs/poker/traces/2026-10-15_h1v7_<jobId>_training.jsonl` + `_job.json` (PR #34, docs commit `dff989f`).
- Submission: `docs/poker/traces/2026-10-15_h1v7_72dbc29446d3_submission.json`.
- Code: PR #31 `f8cb1d2`. Re-smoke: PR #32 `REVIEW_H1v7_f8cb1d2.md`.
- Numbers cross-checked against `docs/poker/REPORT.md` H1-v7 section (PA gate dump).
