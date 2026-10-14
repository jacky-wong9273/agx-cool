# Multiplayer Texas Hold'em — model

Competition: `poker-4-cash` · id `b70f410e-2e0b-5136-8883-2e81f340cb7e` · rules `rsi-poker-4.1`  
Shipping runscript: `poker/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model (dev)

- **Status:** **H1-v5.1** on branch `cursor/tank-v6-poker-v5-plans-9b76` (PR #19 into `dev`), built on `dev` `418d984` (H1-v5 after the PR #17 no-caller hotfix). Not posted to agx.cool. Git `main` is still T30. The live tip is still agx version **5** (H1-v4, `4003acc`): −157.500 (`eb595415`) and −52.083 (`41bc50b3`) mbb/hand, places 6 and 5. Plan, review answers, and AD checks: `docs/poker/PLAN_v5.md`. Expert learn on `eb595415`: `docs/poker/LEARN_H1v4_eb595415.md` — **HOLD main**, tip v5 stays (clears T30, and the H1-v3 bleed is fixed) but the preferred bar / #1 is not met.
- **Why:** 27 replays with all hole cards visible (13 of our jobs, 14 top-10 tables). SB opens to 251–300 take the blinds 79.6% (n = 108, 0% jammed). Heads-up flop c-bets take the pot 59.5% (n = 383), and H1 never makes one. Min-raise 3-bets get through 14.6% (n = 82); 3-bets above 2.5× get through 51.9% (n = 1,153). All-fold after an open outside the SB is 34–57%, so the LEARN's "~87% fold" is a per-player rate, not a steal rate. The H1-v5 base answers that LEARN (`LEARN_H1v4_eb595415.md`: overfold ~87% to our opens, steal 13/18, blocker mix ice-cold with 1× KQo 3bet, 6 raise + 3 allin / 252 acts).
- **What (H1-v5 lines unchanged):** premium **QQ+/AK jam**; medium open `to=clamp(300)` (77–JJ, AQ, AJs+, KQs); **UTG** and unlabeled drop 77–88; CO/BTN unopened add ATs–A2s, KQo, KJs, QJs, ATo; facing a raise, jam/call premium else the blocker line else fold; postflop H1 (trips+ or short-SPR top pair jam, call only trips+, else check/fold).
- **H1-v5.1 increments (each behind a constant):**
  - `SB_STEAL`: SB first-in (every voluntary preflop action before us is a fold) opens 608 combos to `clamp(300)`: any pair; suited A/K any, Q4s+, J6s+, T6s+, 96s+, 85s+, 75s+, 64s+, 54s; offsuit A2o+, K5o+, Q8o+, J8o+, T8o+, 98o. Off = exactly `418d984`.
  - `CBET` / `CBET_POT = 1/3`: flop, `toCall === 0`, our action was the last preflop raise in the `street: 'preflop'` entries, two players in at the end of preflop, nobody has bet the flop → `clamp(me.bet + pot/3)`, sent as `raise` (the engine's unbet-street legal list is `check/raise/allin`) or `bet` if that is the legal type.
  - `BLOCKER_X = 3` / `STACK_FOLD = 0.8`: blocker 3-bet gate is `singleUncalledMinOpen` (exactly one preflop raise, zero preflop calls, `toCall ≤ 3 × level.bb`), seats CO/BTN/SB, ATs–A2s or KQo, `mixUnit < 0.21`; target `clamp(3 × openTo)` (`openTo` = the single raise's `to`, else `minRaiseTo`); at 80%+ of our chips or at `maxRaiseTo` it folds. Never an allin.
- **Locks:** always `{type}`; `to` only on `bet`/`raise`; allin only where `418d984` jams (fuzz: 0 new); O(1); no cross-rotation memory. Blind posts in `view.actions` are not voluntary actions.
- **Not on main.** HOLD (`LEARN_H1v4_eb595415.md`) until the Expert preferred bar (not cellar / aiming #1). Tip v5 stays live in the meantime. `tank/` untouched by the poker commits.
- **Entrypoint:** `act(view)` in `poker/runscript.js`

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| H1-v5.1 | PR #19 branch (on `418d984`) | SB first-in steal; heads-up flop c-bet ⅓ pot; blocker 3-bet at 3× the open | Not posted. Plan approved by Poker Expert + AD (`PLAN_v5.md`). Smoke: legal fuzz 40,000 views incl. blind posts, 0 invalid, 0 new jams vs `418d984`; blocker 2333/11280 on a single uncalled min-open, 0 with a caller; SB 608 opens + 34 jams; c-bet only as heads-up PFR. What-if: our jobs 39 SB steals / 7 c-bets / 2 blockers in 13 matches; top-10 tables 262 / 531 / 17 in 14 matches; 0 illegal. |
| H1-v5 | `dev` | Warmer CO/BTN/SB blocker ~21%; wider CO/BTN opens | Not posted. Learn `docs/poker/LEARN_H1v4_eb595415.md` from job `eb595415` (−157.500, rank 6/6, legal 0/252, Δ T30 +206.042, Δ H1-v3 +532.5). Local smoke: UTG 77/88 fold; CO/BTN open ATs/A5s/A2s/KQo/KJs/QJs/ATo to 300; those extras fold from UTG/HJ/SB (BB checks when `toCall` is 0); CO/BTN/SB blocker vs min-open **2333/11280 (20.68%)**; UTG/HJ/BB, unlabeled, and fatter opens 0. QQ+/AK still jam. Git `main` stays T30 until Expert preferred bar / #1. Tip v5 stays. |
| H1-v4 | `dev` `4003acc` (live tip v5) | UTG drops 77–88; blocker 3bet ~9% only BTN/SB vs a min-open | Feedback tip agx version **5** (`4a0008f6fca3`, `request_id` `198244db-b249-5d67-a306-10691a80a546`). Job `eb595415` **−157.500** mbb/hand, seat 0, legal 0/252, rank 6/6. Δ vs T30 **+206.042**; Δ vs H1-v3 **+532.5**. Second match `41bc50b3` **−52.083**, 5th. **HOLD main** — tip v5 stays; preferred bar / #1 not met. Learn `docs/poker/LEARN_H1v3_191812ca.md` from job `191812ca` (the cut: −690.000 vs T30 −363.542, Δ −326.458, legal 0/246) and `docs/poker/LEARN_H1v4_eb595415.md` (this match). Local smoke: UTG 77/88 fold; BTN/SB blocker vs min-open **994/11280 (8.81%)**; other seats and fatter opens 0. Superseded on `dev` by H1-v5. Tip v5 stays live until a later submit. Git `main` stays T30. |
| H1-v3 | `dev` `429ffab` (superseded) | Sized blocker 3bet ~12% vs a single open | Feedback tip agx version **4** (`b20e3f7faa12`, `request_id` `59801a38-724c-53d6-ac5c-9b41769b523d`). First match `191812ca` **−690** mbb/hand, seat 4, legal 0/246. Blocker mix 0/4. Cite `docs/poker/LEARN_H1v2_v3traces.md`, `docs/poker/LEARN_H1v3_191812ca.md`, and `docs/poker/REPORT.md`. Git `main` stays T30. |
| H1-v2 | `dev` (superseded) | T30 learn: premium jam + medium open | Was the tip v3 code. Cite `docs/poker/LEARN_T30.md`. Not the `dev` tip after H1-v3. |
| H1 | `dev` | Deterministic TAG shell | Connectors `rLo>=2`. Superseded on `dev` by H1-v2. Not posted. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
