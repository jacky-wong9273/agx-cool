# Why the two open reads close both paths

The 2026-11-20 plan left two CPU reads unrun. This checkout runs both on the sealed train split only. The menu was written in `menu.json` before any train `to` was counted. Inner and holdout files were hashed and line-counted and were not parsed. No gradient was taken. No hand was dealt for CFR. The bars stay exact `0.70`, type `0.85`, postflop `0.45`, both-raise `0.50`, and G3 `0.90`.

The result is **neither**. A pre-declared size menu is not a serious clone path for this seat, and the local engine is not yet a host for a Monte Carlo CFR blueprint. The counts below are the ones in `measurement.json`. If a sentence here and a field there disagree, the JSON is the count.

## Read 1 — the menu

The denominator is the 6,198 train rows whose requested type is `raise`. The train split requests `bet` on 0 rows. The other 7,460 rows are fold 4,294, call 2,559, check 207, and all-in 400, which is 13,658.

A row is on-menu when its requested integer equals at least one declared entry. One chip off is off-menu. Pot fractions and the GUI literals are not clamped onto `[minRaiseTo, maxRaiseTo)` before the comparison. `min_raise` is the endpoint `to == minRaiseTo`. The close rule, written before the count, is that Open A closes when off-menu rows outnumber on-menu rows.

| Entry | Hits |
|---|---:|
| `min_raise` | 841 |
| `half_pot` | 104 |
| `gui_open_250` | 98 |
| `gui_open_300` | 45 |
| `one_pot` | 36 |
| `gui_threebet_1000` | 18 |
| `gui_threebet_850` | 4 |
| `gui_threebet_1020` | 2 |
| `gui_075` | 0 |

The nine columns sum to 1,148 because 61 rows equal two entries: min-raise and half-pot on 54, half-pot and the 850 snap on 3, half-pot and the 300 snap on 2, one-pot and the 1000 snap on 1, one-pot and the 1020 snap on 1. The union is **1,087 on-menu and 5,111 off-menu**. Off-menu is the larger set, so Open A is closed for this menu.

By street, on-menu / bet-or-raise:

| Street | On-menu | Raises |
|---|---:|---:|
| preflop | 852 | 2,359 |
| flop | 200 | 2,008 |
| turn | 31 | 1,201 |
| river | 4 | 630 |

Postflop coverage is 235 of 3,839. The 0.75-pot GUI snap, which is the snap `guiDesiredTo` uses when a postflop spot is not facing a bet, matches 0 raises. The same function's own spot-conditional integer, including its clamp onto the legal interval, matches 102 of 6,198. Those 102 are 92 of 1,326 opens and 10 of 993 three-bet-or-squeeze spots. The spots that use 0.75 pot match 0 of 1,271 initiative-first raises, 0 of 943 checked-to raises, and 0 of 883 donk-first raises. Facing a bet or a raise matches 0 of 573 and 0 of 169.

Distance from each requested integer to the nearest menu integer that lies inside `[minRaiseTo, maxRaiseTo)`:

| Chips away | Rows |
|---|---:|
| 0 | 1,087 |
| 1 | 110 |
| 2–10 | 812 |
| 11–50 | 1,643 |
| 51–200 | 1,820 |
| more than 200 | 726 |

The residual is not a rounding fringe. One hundred ten rows are a single chip off a legal menu integer. The other 5,001 misses are farther.

If every non-raise row were typed correctly and every on-menu raise were sized correctly, train exact would be 8,547 of 13,658. The sealed train bar is 9,561 of 13,658. The ceiling is 1,014 rows short of the bar. That ceiling is a report, not a new bar, and it is not the close rule. The close rule already fired on 5,111 against 1,087.

The GUI formulas were checked against `guiDesiredTo` in `poker/gui_mock1/bot.js` at commit `917d0d6dbd0ae3f1743185b025c0e50614de484d` (open PR #211, branch `cursor/gui-mock1-tables-54f8`) before the coverage numbers were kept. `gui_formula_identity_failures` is 0 on all 13,658 train observations. `node test_policy.js` from that commit passed. That source is not on this tip and is not vendored here. `rare_open_to.HJ = 325` is a frequency note in `tables.js` and is not in the menu, because `guiDesiredTo` does not read it.

## Read 2 — the engine and the act budget

`poker/v8/poker.py`, `poker/v9/poker.py`, and `poker/v10/poker.py` are the same file, sha256 `3b7be0aadcec7909ad6e3e4a7ab906caa2576a35aa5d9d7103f580b8b1b5dde4`. Replaying every recorded action from a 10,000-chip reset reproduced the observation's chips on all 13,658 train decisions: `replay_reason` is `ok` on 13,658, and `chip_field_replay_faults` is empty. That covers pot, `toCall`, `minRaiseTo`, `maxRaiseTo`, the actor, and the player state.

What agrees:

- Blinds are `(50, 100)` on 13,658 of 13,658 decisions. `startingStack` is 10,000 on 13,658. `handsPerRotation` is 40 on 13,658.
- `stack + invested` is 10,000 for every player on every train decision. The exception count is 0.
- Every requested bet or raise `to` lies in `[minRaiseTo, maxRaiseTo)`. The outside count is 0. Applied type and applied `to` match the request on all 6,198 of those rows.
- Each of the 29 train outcome nets sums to 0, and each match records 240 hands. No match-level rake is visible.
- The engine's pot is the sum of invested chips, including the current street.

What closes Open B, under the rule written before the diff:

- On **3,349** decisions the street is unopened (`toCall == 0` and `curbet == 0`), the observation's legal list contains `raise`, and the engine's legal list contains `bet`. The token `bet` occurs in 0 of 13,658 observation legal lists and in 0 requested actions. The split is flop 1,591, turn 1,085, river 673, every one with `canRaise` true on both sides. Chips, including `minRaiseTo`, agree. `poker/v8/README.md` already recorded that live unopened checks use `raise`. A blueprint that emits `{type:'bet'}` is not on the platform's legal list.
- On **83** decisions `minRaiseTo == maxRaiseTo`, so the sized interval is empty. The platform sets `canRaise` true and lists `raise`. The engine sets `canRaise` false and lists fold, call, and all-in. The streets are turn 42, flop 29, river 12, every one with `toCall > 0`. The requested types on these 83 rows are all-in 37, fold 33, and call 13. None of them requested `raise`. All-in stays legal on both sides. The flag still disagrees.

Those two sets partition the legal-list replay faults: 3,349 + 83 = 3,432, and `unclassified_legal_or_canraise_mismatches` is 0. The close does not depend on a chip disagreement. It depends on the action word the engine would emit, which is what an `act(view)` has to return.

Recorded and not, by itself, a close: every train observation says `rsi-poker-4.0` (13,658 of 13,658) and every train metadata line says `rsi-poker-4.1` (29 of 29). The chip replay matched the engine. The string pair did not move blinds, stacks, pot, or the raise interval.

Not tested, and not counted as agreement: side-pot payout. A decision row stops at this seat's turn. `recent[].winners` has seat, player, and amount, and it does not carry the rest of the hand through showdown.

The act envelope, from `poker/v8/README.md`, is 0.2 s per act, 20 s of CPU per seat, source at most 4 MiB (4,194,304 bytes, the same cap `export_js.py` enforces), an action at most 64 KiB, and a 128 MiB JavaScript heap. Search stays out of `act`. What is already in the tree:

| Artifact | Bytes |
|---|---:|
| `poker/runscript.js` | 1,184,992 |
| `poker/v10/export/smoke_gaussian_net0.js` | 1,005,120 |
| `poker/v8/export/smoke_net0.js` | absent on this tip |

Both files that exist are under 4 MiB. The README's MLP smoke is 0.173 ms per act. At the README's own ceiling of 519 decisions in a hand, that is 0.090 s, under the 20 s seat budget. A sample action object is 28 bytes. A local empty Python return, 100,000 calls, is a floor for a table lookup and is far under 0.2 s. It is not a CFR net. The JavaScript heap was not measured in a browser. A source under 4 MiB does not require the memory Pluribus used for live search (two CPUs and up to 128 GB, as the README cites).

`cfr_iterations_run` is 0. `hands_dealt_for_training` is 0. There is no Nash claim for six players. The sealed traces were the scorecard for this diff. They were not a CFR training set.

Open B stays closed until a later change makes the engine emit `raise` on an unopened street and reconciles the 83 empty intervals. This checkout does not edit `poker.py`. The budget does not reopen the path while those two label mismatches stand. Chip agreement is real, and it is the reason a later correction is a label change rather than a new betting model.

## What this does not do

No trainer is locked. No sbatch is added. The first-fit, size-bb-v2, and v3 measurements are not rerun. The 2026-11-20 traces are not overwritten. A new size grid is not proposed from the off-menu mass. The off-menu integers are summarized by distance, not published as a histogram to design the next menu.
