# LEARN — H1-v7 tip v7 (8 matches, 2026-10-15)

**Source:** agx version 7 · code `f8cb1d2` / hash `72dbc29446d3` (full `72dbc29446d32fcdffcca97c4c1db96dc636a9c6a6901914c202ec81a213457f`) · tip-record commit `dff989f` · PR #34 branch `cursor/poker-h1v7-live-tip-079f` · traces `docs/poker/traces/2026-10-15_h1v7_*` · 8 jobs · 1,920 hands · 1,958 decisions. Gates: same bars as H1-v6 (`docs/poker/REPORT.md` H1-v7 section). Prior learn: `LEARN_H1v6_8matches.md` / `docs/poker/LEARN_H1v6_3ae5c6f3b970.md`.

Jobs: `cbb76a79`, `c8445cbf`, `77c41b1e`, `3eb00e2c`, `957586a2`, `81255275`, `7b2b907e`, `5b4ac1bd` (full UUIDs below).

Submission: `docs/poker/traces/2026-10-15_h1v7_72dbc29446d3_submission.json` · `version_id` `29912f81-e049-433c-aa0b-6b9315c0c7af` · `request_id` `d26d3f46-4488-52f3-a478-3fa194935a76`.

## Per-match table (from REPORT; Expert verified)

| UTC | Job | Seat | Place | mbb/hand |
| --- | --- | ---: | ---: | ---: |
| 02:00 | `cbb76a79-6680-4897-9c3b-e7c4447b7d1a` | 1 | 6/6 | −230.0 |
| 02:10 | `c8445cbf-772a-4e2e-a21d-b2ec53b8409b` | 5 | 1/6 | +807.5 |
| 02:20 | `77c41b1e-68d7-4093-b868-1c46221cbabd` | 4 | 4/6 | −118.75 |
| 02:30 | `3eb00e2c-be86-4e63-978d-bee81e3f9b8d` | 2 | 4/6 | −21.5 |
| 02:40 | `957586a2-1aad-4ac4-9850-82eb9151f555` | 5 | 4/6 | −50.0 |
| 02:50 | `81255275-a0b4-41f6-b54a-a0843db633c6` | 2 | 1/6 | +777.0 |
| 03:00 | `7b2b907e-f82b-464b-8b66-38a54ba3dd9b` | 5 | 6/6 | −864.583 |
| 03:10 | `5b4ac1bd-8a90-4570-bedc-931945719298` | 1 | 4/6 | −206.25 |

Place counts 2 / 0 / 0 / 4 / 0 / 2 → median **4**. mbb sorted middle pair (−118.75, −50) → median **−84.375**. Mean **+11.7**.

## Gate scorecard (Expert re-score — matches REPORT)

| Gate | Bar | Result | Call |
| --- | --- | --- | --- |
| Faults | 0 | **0/1958** | PASS |
| Fold-to-open | ≤ 95% | **690/728 (94.8%)** | PASS |
| HJ faces | ≤ 95% (v7 intent) | **182/194 (93.8%)** | under bar (v6 was 98.5%) |
| UTG faces | ≤ 95% (v7 intent) | **223/229 (97.4%)** | still above (v6 was 98.6%) |
| VPIP | ≥ 6.5% | **8.07%** (151/1870) | PASS |
| BB fold vs sized SB open | ≤ 90% | **25/31 (80.6%)** | PASS |
| 3-bet uncontested | ≥ 45% | **13/19 (68.4%)** | PASS |
| 4-bet vs our 3-bet | ≤ 20% (kill >25%) | **0/19 (0%)** | PASS — keep `LATE_3BET` |
| mbb median | ≥ −60 | **−84.375** | **MISS** |
| Place median | ≤ 4 | **4** | PASS |
| Above T30 (−363.542) | ≥ 80% | **7/8** | PASS |

vs H1-v6 eight: fold-to-open 96.1→94.8; HJ 98.5→93.8; UTG 98.6→97.4; VPIP 8.91→8.07; BB-vs-SB 80.6→80.6; 3bet fold-through 75→68.4; 4bet 0/16→0/19; mbb median −1.8→−84.375; place 3→4; T30 8/8→7/8.

**Call: GATE MISS (median mbb). Keep tip v7 live. Keep `LATE_3BET`. No `main`.**

## Our action mix (Expert recount)

| Scope | fold | check | raise | allin | call |
| --- | ---: | ---: | ---: | ---: | ---: |
| All decisions (1958) | 1735 | 59 | 116 | 48 | 0 |
| Preflop | 1718 | 17 | 106 | 45 | **0** |

Still **zero preflop calls**. Continue line remains raise-or-fold.

First-in (agg=0): UTG fold 309 / raise 2 (AQo, JJ) / allin 9 (QQ+/AK); HJ raise 16 allin 6; CO raise 11 allin 5; BTN raise 18 allin 3 fold 125; SB raise 40 allin 2 fold 55 (**steal 42/97 = 43.3%**).

### Sized 3-bets (19) — position, hand, opener, size, outcome

| Job | Hand | Pos | Hand | Opener | Open→ | Our to | Outcome |
| --- | ---: | --- | --- | --- | ---: | ---: | --- |
| cbb76a79 | 19 | SB | 99 | HJ | 220 | 660 | uncontested |
| cbb76a79 | 91 | BB | 33 | SB | 220 | 660 | uncontested |
| cbb76a79 | 192 | BB | 55 | SB | 220 | 660 | **called** → fold flop Kd4dAd |
| cbb76a79 | 234 | BB | KQs | SB | 300 | 900 | uncontested |
| c8445cbf | 86 | BB | 88 | BTN | 250 | 750 | uncontested |
| c8445cbf | 93 | SB | 88 | BTN | 220 | 660 | uncontested |
| c8445cbf | 160 | BB | 88 | CO | 220 | 660 | **called** |
| 77c41b1e | 140 | SB | 99 | HJ | 300 | 900 | uncontested |
| 957586a2 | 191 | BB | A3s | SB | 250 | 750 | uncontested |
| 957586a2 | 192 | SB | JJ | BTN | 200 | 600 | uncontested |
| 957586a2 | 197 | BB | AQo | HJ | 300 | 900 | uncontested |
| 957586a2 | 213 | BTN | JJ | CO | 250 | 750 | uncontested |
| 81255275 | 54 | SB | AQs | HJ | 220 | 660 | **called** (won small pot later) |
| 7b2b907e | 21 | BB | A3s | SB | 300 | 900 | uncontested |
| 7b2b907e | 69 | BB | TT | CO | 250 | 750 | uncontested |
| 7b2b907e | 161 | SB | TT | HJ | 250 | 750 | uncontested |
| 5b4ac1bd | 19 | BB | 88 | CO | 200 | 600 | **called** |
| 5b4ac1bd | 61 | BB | QTs | SB | 200 | 600 | **called** → fold flop |
| 5b4ac1bd | 122 | BTN | A4s | UTG | 200 | 600 | **called** → fold flop (blocker mix) |

Five sized 3-bets vs **HJ** open (medium band) — four uncontested, one called. Sizes 600–900. **No HJ medium vs sized UTG open in sample** (HJ vs UTG: 49 folds + 1 AKo allin; zero medium deals). UTG-medium faces that did appear were SB/BB/CO and correctly folded per chart (only HJ 3-bets that band vs UTG).

## Opponent-read (this 8-match pool)

- Field still opens early/mid a lot. Faces we saw (raise opens only in this sample): UTG 229, HJ 194, CO 174, BTN 100, SB 31. Modal open sizes **200 / 220 / 250 / 300** (min–3bb). **No allin opens** in the fold-to-open denominator.
- Our opens: **84 uncontested / 12** saw flop (≈87.5% fold-through on first-in raises) — field still overfolds a single open; 3× LATE_3BET is the right shape.
- Our 3-bets: fold-through **68.4%**, **zero 4-bets** (n=19). Table is not punishing the line. Keep `LATE_3BET`.
- SB is still the softest seat to attack (BB fold vs sized SB open 80.6%).
- Catastrophe table `7b2b907e` (03:00Z): opponents meadowlark / Qfwfq / 歐陽一心 / **PigTester001** (winner, +924 mbb) / DLLM / us. PigTester001 ran over the table; our premium showdowns went cold.
- Win tables doubled through AA/KK (e.g. `c8445cbf` AA vs KQ full-over-full; `81255275` AA vs KK). Same jam purity, opposite runout — that is the mean/median gap.

## Pitfalls / bleed (why median mbb missed; why mean ≠ median)

1. **Median is a loss-cluster statistic; mean is two doubles.** Sorted mbb: −864.6, −230, −206, −118.8, −50, −21.5, +777, +807.5. Middle average −84.4. Mean +11.7 only because of `c8445cbf` (+807.5) and `81255275` (+777). Remove either win and mean is deeply negative. **High variance, not a silent fold leak alone.**

2. **One match is the floor:** `7b2b907e` −864.583 (place 6, net −20750) is the only T30 miss. Expert showdown losses there:
   - Hand 44: UTG **AKo** jam → lost to **AQo** (board J-J-Q; two pair).
   - Hand 234: BB **83s** checked down then **allin turn** on trips sixes → lost to **A9o** better kicker on `Js6c6d6sQd`.
   Biggest wins on that table were ~600-chip uncontested 3-bets — no premium double-up to offset.

3. **Death by 300s (open → fold to jam/3bet).** Across losing matches, repeated pattern: open to 300 (ATs, A3s, JJ, 77, steals A6o/K9o/76s), face 600–9700, fold. Small absolute chips but steady negative drift that keeps place-4 matches at −50 to −230 instead of scratching −60.

4. **3bet then give up flop** when called: BB 55 (cbb76a79/192), BB QTs (5b4ac1bd/61), BTN A4s blocker vs UTG (5b4ac1bd/122). Line wins uncontested often; when called, postflop still check/fold-heavy.

5. **UTG face still 97.4%.** v7’s HJ-vs-UTG medium 3bet **never fired** (no medium deal). BB/CO/SB folded the medium band to UTG by design. UTG first-in of ours is correctly tight (only JJ/AQo sized + QQ+/AK jam) — the fold-to-open miss is **response**, not open.

6. **Still zero preflop calls.** Overnight #1 gap only half-fixed via 3bets; single-raise continue volume still missing.

7. **CO fold-to-open crept to 95.4%** (v6 was 93.6%). Pool still clears 95% on HJ/BTN/SB and overall; watch late-seat regression next batch.

## Next cut — ranked (keep `LATE_3BET`; no `main`)

1. **Fix UTG faces without waiting forever for HJ deals.** Ranked options (pick one for H1-v8):
   - (A) Let **BB and/or SB** 3bet the same medium band vs a sized UTG min-open (same 3× / no-caller / stack-cap guards). Those seats *did* see medium vs UTG and folded.
   - (B) Keep HJ-only vs UTG but **widen UTG-facing medium slightly** only from HJ (already charted) and score ≥8 more matches for the missing deal — slower.
   Prefer **(A)** if the goal is clearing UTG ≤95% on the next tip.

2. **Do not turn off `LATE_3BET`.** 4-bet 0/19, fold-through 68%. HJ extension did what it was asked (93.8%).

3. **Trim SB steal trash that only folds to a 3bet** (weak offsuit that opened then folded for 300 in this sample: A6o, K9o, 76s-class). Keep the 43% steal rate band but drop the lowest EV first-in that never continues.

4. **Hold flat-call for H1-v8.x** until postflop can take one bet with overpairs / top pair (PLAN_v5 Q5). Calling into check/fold still loses when called — see 3bet-call-then-fold flops above.

5. **Watch c-bet / postflop after LATE_3BET** over the next ≥8 matches before changing size. Do not retune jam purity (QQ+/AK) on one cooler match.

6. **No `main`.** Tip v7 stays live. Preferred bar (not cellar / aiming #1) not cleared — place median 4, mbb median miss, rating 1878.75→1847.82, board rank 26.

## Traceability

- REPORT: `docs/poker/REPORT.md` (H1-v7 section on PR #34 / `dff989f`).
- Traces: `docs/poker/traces/2026-10-15_h1v7_<jobId>_{training.jsonl,job.json}`.
- Receipt: `docs/poker/traces/2026-10-15_h1v7_72dbc29446d3_submission.json`.
- Code tip bytes: `f8cb1d2099521ca3164639eab5e4fba05af89ee9` (17,947 bytes) — unchanged from PR #31 re-smoke.
- Local Expert recount artifacts: `/workspace/agx-research/h1v7/expert_recount.json`, training copies under `/workspace/agx-research/h1v7/`.
- Prior: `LEARN_H1v6_8matches.md`, `REVIEW_H1v7_f8cb1d2.md`, `PLAN_v6.md`.
