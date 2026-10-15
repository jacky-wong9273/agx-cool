# Poker H1-v6 — late-open 3-bet, BB vs SB defense, wider BTN first-in

Branch `cursor/overnight-v7-v6-runscripts-3993` (PR #26 into `dev`). Base: H1-v5.1 (`a8f39f5`, PR #19: SB steal, 1/3-pot heads-up c-bet, 3× blocker 3-bet; AD and Expert passed in `PLAN_v5.md`). Not posted to agx.cool. Not for `main`.

## Why (overnight evidence, `OVERNIGHT_2026-10-15.md`, 79 H1-v4 matches, 18,960 hands)

- Live H1-v4: median **−83.3** mbb/hand, place median **4**, wins 14/79, VPIP = PFR = **4.87%**.
- Facing exactly one raise we **fold 6,385 / 6,559 (97.3%)**, jam 165, raise 9, **call 0**.
- When we are BB and the SB opens to a size, we fold **226 / 231 (97.8%)**.
- The field, in the 2,817 hands we are BB: SB opens **83.6%** of unopened pots, BTN **52.3%**, CO **35.4%**. Seats that face a single open fold **78–81%**. The modal small 3-bet is **3.0×** the open (142 / 350).
- `PLAN_v5.md` replays (27 with all holes): 3-bets above 2.5× get through **51.9%** (n = 1,153); heads-up flop c-bets take the pot 59.5% (n = 383).
- Our sized BTN opens are uncontested **28 / 47 (60%)**, the best seat. We open BTN only with the medium band plus the CO/BTN extras.

H1-v5.1 fixes SB first-in, the flop, and the blocker size. It still folds 77–JJ, AQ, AJs+, and KQs to a min-open from a seat that opens 35–84% of its hands. Folding hands that far ahead of the opener's range is the largest leak this sample shows. Our engine is raise-or-fold preflop with a check/fold postflop outside made hands, so the safe way to continue is a 3-bet, not a flat call. A 3-bet makes us the last preflop raiser, so the H1-v5.1 heads-up c-bet already covers the flop.

## What (two increments, each behind a constant)

- **`LATE_3BET`.** Gate: the H1-v5.1 `singleUncalledMinOpen` (exactly one preflop raise, zero preflop calls, `toCall ≤ 3 × level.bb`). The opener's position (looked up from `view.players` by the raise's `player`, else `seat`) is CO, BTN, or SB. We are BTN, SB, or BB, and not the opener. The hand is in the medium band (77–JJ, AQ, AJs+, KQs). Then 3-bet to `clamp(3 × openTo)`. **BB facing the SB open** also 3-bets the CO/BTN extras (ATs–A2s, KJs, QJs, KQo, ATo) and the `BTN_WIDE` set below. The guard is the same as the blocker: a target at 80%+ of our chips, or at `maxRaiseTo`, folds. Never an allin. QQ+/AK still jam first. Facing a 4-bet, the non-premium hand folds (unchanged).
- **`BTN_WIDE`.** BTN first-in (every voluntary preflop action before us is a fold) also opens 22–66, KTs, QTs, JTs, KJo, A9o to `clamp(300)`. No change over a limper.

Unchanged: premium jam, medium opens, UTG 77–88 fold, CO/BTN extras, SB steal, the 1/3-pot c-bet, the 21% blocker mix, all postflop lines, and every lock (always `{type}`; `to` only on `bet`/`raise`; no new allin; O(1); no cross-rotation memory; `try/catch` → safe legal).

## Local results (replay, not a live claim)

- Smoke (`node poker/sim/smoke.js poker/runscript.js <418d984> docs/poker/traces/2026-10-15_overnight_*_training.jsonl`): **SMOKE PASSED**, 36 PASS, 0 FAIL. That includes the 40,000-view legal fuzz with 0 invalid and 0 new jams against `418d984`, the blocker gates (2,333 / 11,280 at 20.68%, 0 with a caller), SB_STEAL off = `418d984`, and the c-bet cases.
- Diff replay on every recorded overnight decision (`node poker/sim/diff.js poker/runscript.js <a8f39f5> docs/poker/traces/2026-10-15_overnight_*_training.jsonl`): 20,173 views, **illegal 0, thrown 0**, p99 0.028 ms per call. H1-v6 differs from H1-v5.1 on **146** decisions, all `fold → raise`:

| Spot | n |
| --- | ---: |
| BTN first-in (`BTN_WIDE`) | 48 |
| BB vs SB open | 34 |
| BTN vs CO open | 16 |
| BB vs CO open | 15 |
| SB vs CO open | 14 |
| SB vs BTN open | 11 |
| BB vs BTN open | 8 |

That is 98 new 3-bets and 48 new opens over 79 matches, about 1.9 voluntary pots a match on top of H1-v5.1. Against H1-v4 (live) the cumulative difference is 516 decisions.

## Expected gain

- Medium-band 3-bets against a 35–84% opener: fold-through at about 52% wins the 1.5 bb blinds plus the open (≈ 4 bb) without a showdown. When called, 77–JJ/AQ/AJs+/KQs are well ahead of those ranges. Rough value is +2 to +4 bb per spot over a fold. The 64 non-BB-vs-SB spots are 0.8 a match.
- BB vs SB 3-bet with the wider band: risk 8 bb to win 4 bb, needing about 67% fold-through on its own. At 52% fold-through it is carried by equity against an 84% open range and by the c-bet. Close to break-even for the weakest combos, positive for the medium band. 34 spots, 0.4 a match.
- BTN_WIDE: 60% live uncontested on BTN, plus the c-bet. Small positive, 0.6 a match.
- Sum: about +2 to +4 bb a match over H1-v5.1, about **+10 to +20 mbb/hand** at 240 hands. That is on top of whatever H1-v5.1's SB steal and c-bet are worth, which this export cannot price. It is a bounded step, not the full fix for a 97% fold rate. These are expectations, not measurements.

## Risks

- A 4-bet folds everything but QQ+/AK. If the field 4-bets light against our 3-bets, the new spots lose 9 bb each. The live 4-bet rate against our 3-bets is the gate.
- Postflop after a called 3-bet is still check/fold outside made hands, after one c-bet.

## Live gates (judge after ≥ 8 live matches, against H1-v4's 79)

- Faults 0 (hard).
- Fold-to-open ≤ 95% (H1-v4: 97.3%). VPIP ≥ 6.5% (H1-v4: 4.87%).
- BB vs sized SB open: fold ≤ 90% (H1-v4: 226 / 231 = 97.8%).
- Our 3-bets: fold-through ≥ 45%, and 4-bet against us ≤ 20%. If the 4-bet rate goes above 25%, set `LATE_3BET = false` (restores H1-v5.1 exactly).
- mbb median ≥ −60 (H1-v4: −83.3) and place median ≤ 4, no worse than H1-v4. T30 floor (−363.5) on ≥ 80% of matches (H1-v4: 65 / 79).
