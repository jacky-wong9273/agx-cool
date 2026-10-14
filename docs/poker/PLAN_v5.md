# Multiplayer Texas Hold'em — PLAN v5 (H1-v5 base + H1-v5.1 increments)

Poker only. Tank stays in `docs/tank/`. Status: **approved by the Poker Expert + AD (no blocks); implemented on the PR #19 branch** as H1-v5.1. Review answers and the AD hard-check results are in §10. Nothing here is on `main` or posted to agx.cool.

- **Base:** `dev` `418d984630ff69907994de907896ec2fe9e42d21` (PR #17), the final H1-v5 from the Algorithmic Designer. It is not rewritten here. H1-v5.1 adds three increments on top of it.
- **Learn inputs:** `docs/poker/LEARN_H1v4_eb595415.md` (PR #15, not on `dev` yet), `LEARN_H1v3_191812ca.md`, `LEARN_H1v2_v3traces.md`, `LEARN_T30.md`, traces under `docs/poker/traces/`.
- **New evidence in this plan:** public replay event streams for **27 matches** (13 of our settled jobs plus 14 public matches with leaderboard top-10 players). The replay `hand_start` event shows all six hole-card pairs, so every opponent action below is measured against the hand that was actually held. 6,480 hands. Match ids are in the trace index at the end.

## 1. Where we stand

| Version | Matches | mbb/hand per match | Places |
| --- | --- | --- | --- |
| H1-v2 (agx v3) | 5 | +258.3, −88.3, +364.6, −200.0, −96.3 (mean **+47.7**) | 2, 3, 1, 5, 3 |
| H1-v3 (agx v4) | 2 | −690.0, −647.9 (mean **−669.0**) | 5, 5 |
| H1-v4 (agx v5, live) | 2 | −157.5 (`eb595415`), −52.1 (`41bc50b3`) (mean **−104.8**) | 6, 5 |

Leaderboard (OpenSkill, settled per match by placement, 63 entries): we are **52nd**, rating 1247.6, win rate 21%. #1 is `lxy` at 2208.1. Placement, not mbb size, moves the rating, so the target is finishing first or second at a table, not one big night.

## 2. What the field actually does (27 replays, all holes visible)

### 2.1 Steals: the open is called or 3-bet far more often than "87% fold" suggests

"~87% fold to our opens" in the H1-v4 LEARN is a per-player fold rate. What pays a steal is the chance that **everyone** behind folds. Measured over every first-in raise in the 27 matches:

| Opener seat | Open size | n | All fold | Call | Small 3-bet | 3-bet jam |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| UTG | 251–300 | 160 | 33.8% | 25.0% | 32.5% | 8.8% |
| HJ | 251–300 | 157 | 38.9% | 21.7% | 36.3% | 3.2% |
| CO | 251–300 | 244 | 51.6% | 14.8% | 30.3% | 3.3% |
| BTN | 251–300 | 184 | 56.5% | 18.5% | 24.5% | 0.5% |
| **SB** | **251–300** | **108** | **79.6%** | 10.2% | 10.2% | **0.0%** |

- CO and BTN opens to 300 take the blinds about half the time. When they do not, the usual answer is a small 3-bet (24–30%), which H1 folds. H1-v5's wider CO/BTN band (ATs–A2s, KQo, KJs, QJs, ATo) is fine because those hands have equity when called, but this table does not support opening trash there.
- **SB is the best steal seat at the table.** Only the BB is behind, and the BB folds 79.6% of the time, almost never jams, and rarely 3-bets. Relative to folding the SB (−50), a raise to 300 gains about `0.796 × 150 − 0.204 × 250 ≈ +68` chips per spot before any postflop value. H1-v5 does **not** open its steal extras from the SB.

### 2.2 3-bets: size decides whether they get through

All-fold rate after a non-jam 3-bet, by 3-bet size relative to the open:

| 3-bet size / open size | n | Everyone folds |
| --- | ---: | ---: |
| ≤ 1.7× (a min-raise 3-bet) | 82 | **14.6%** |
| 1.7× – 2.5× | 97 | 32.0% |
| > 2.5× | 1,153 | **51.9%** |

H1-v5's blocker 3-bet returns `clamp(minRaiseTo)`: 340 over a 220 open (1.55×), 500 over a 300 open (1.67×). That is the bucket where the opener folds only **14.6%** of the time. The opener gets a price to call, and H1 postflop then check-folds anything below trips. That line turns the blocker class from a fold into a small loss.

### 2.3 Postflop: c-bets get through, and H1 never makes one

Heads-up flops where the single preflop raiser bets: the other player folds **59.5%** (n = 383). A half-pot bet needs 33.3% folds to break even with zero equity. H1 postflop never bets without trips+ or a short-SPR top pair, and it folds an overpair to any bet. Most raised pots that reach a heads-up flop are handed to the caller.

### 2.4 Who wins

The best results in the sample come from tight-aggressive play, not maximum width: `Kenny && DSH` (LB #4) VPIP 22 / PFR 18 / first-in raise 31% / 3-bet 7%; `JokerTheJoke` 17 / 14; `重生之KENNY` 25 / 18; `lxy` (LB #1) 21 / 17 / 26% / 10%. The widest players (`wys` VPIP 65, `CounterStrike` 57) lose the most. Width alone is not the edge. Taking the uncontested pots (SB, BTN) and the heads-up flops is.

## 3. H1-v5 base (unchanged by this plan)

From `418d984`, verbatim intent:

- Premium **QQ+/AK jam**, unopened and facing a raise. *(Expert hard block. Unchanged.)*
- Medium open to `clamp(300)`: 77–JJ, AQ, AJs+, KQs. UTG and unlabeled seats drop 77–88. *(Unchanged.)*
- CO/BTN unopened also open ATs–A2s, KQo, KJs, QJs, ATo to `clamp(300)`. *(Unchanged. No late open above 300.)*
- Facing a raise: jam/call premium, else the blocker line, else fold.
- Postflop: all-in with trips+ or short-SPR top pair; call only trips+; otherwise check/fold.

## 4. H1-v5.1 increments

Three changes. Each one is a constant in `poker/runscript.js` (`SB_STEAL`, `CBET` / `CBET_POT`, `BLOCKER_X` / `STACK_FOLD`) so it can be switched off without touching the rest. `SB_STEAL = false` returns exactly the `418d984` action on every SB first-in view (smoke).

### 4.1 SB first-in steal (new)

- **Spot:** preflop, `view.me.position === 'SB'`, no raise, bet, allin, **or call** in `view.actions` (everyone folded to us), `canRaise`.
- **Hand (about 46% of hands, 608 of 1,326 combos):** every pair; suited any ace, any king, Q4s+, J6s+, T6s+, 96s+, 85s+, 75s+, 64s+, 54s; offsuit A2o+, K5o+, Q8o+, J8o+, T8o+, 98o. QQ+/AK still jam first; the H1-v5 medium band is inside this set.
- **Size:** `clamp(300)` like every other open. No open above 300.
- **Why:** SB opens to 251–300 take the pot 79.6% of the time (n = 108), get 3-bet 10.2%, and get jammed 0%. Relative to folding the SB, even a hand with no equity gains about +68 chips, so the band is set by how often we want to play a called pot out of position, not by fold equity. A player sees about **8.4** folded-to-SB spots per 240-hand match in these replays.
- **Not changed:** UTG/HJ widths, the CO/BTN band, the BB.

### 4.2 Blocker 3-bet: same gate, larger size

The gate is exactly the Expert's rule after PR #17, now written as one explicit predicate in code (`singleUncalledMinOpen(view)`):

1. street is `preflop`;
2. **exactly one** preflop `raise` / `bet` / `allin` in `view.actions`;
3. **zero** preflop `call` actions (no limp before the open and no caller after it);
4. `toCall ≤ 3 × view.level.bb` (a min-open; missing `level.bb` fails the gate);
5. `view.me.position` is **CO, BTN, or SB** (CO confirmed by the Expert under this rule);
6. hand is in the blocker class (ATs–A2s or KQo);
7. `mixUnit(view) < 0.21` (hole cards + pot + street hash, unchanged);
8. `canRaise` and `raise` is legal.

Any condition false → fold/check, as in `418d984`.

**Change:** the raise target is `clamp(3 × openTo)` instead of `clamp(minRaiseTo)`, where `openTo` is the `to` of the single preflop raise, and `minRaiseTo` when that `to` is missing. That is 660 over a 220 open and 900 over a 300 open. If the clamped target is at least 80% of our chips (`stack + bet`), or equals `maxRaiseTo`, the hand folds: it is never sent as an allin. If `3 × openTo` is below `minRaiseTo`, the engine minimum wins (`clamp`).

**Why:** min-raise 3-bets get through 14.6% (n = 82); 3-bets above 2.5× get through 51.9% (n = 1,153). Against a 220 open from the BTN, a rough EV with 30% equity realised when called is about −20 chips for the min-raise and about +35 to +85 chips for the 3× size, depending on how often the open 4-bets.

**Stakes:** small. Blocker class × seat × single uncalled min-open × 21% mix fires about 0.2 times per match, so this changes tens of chips per match either way. It is in the plan because the min-raise size is measurably the wrong size, not because it moves the rank.

### 4.3 Heads-up flop c-bet (new)

- **Spot:** street `flop`; read only from `view.actions` entries tagged `street: 'preflop'`, our action was the **last** preflop raise, bet, or allin (we opened or 3-bet); exactly two players were still in **at the end of preflop** (all players minus distinct preflop folders, not players live now); nobody has bet the flop (`toCall === 0`); `canRaise`. A view with no preflop-tagged history is not a spot.
- **Action:** bet `clamp(me.bet + ⅓ pot)` with any holding (review: one third, not half). The engine lists an unbet flop as `['check', 'raise', 'allin']` in every recorded view, so the c-bet is sent as `raise` when `raise` is legal and as `bet` only when `bet` is the legal type. A target at 80% of our chips folds back to the H1 line instead. Made hands that H1 would jam (trips+, short-SPR top pair) keep the H1 jam.
- **After the c-bet:** unchanged H1 logic. Facing a raise, fold unless trips+. Turn and river are not touched: no second barrel.
- **Why:** 59.5% of heads-up flop c-bets take the pot (n = 383). A one-third-pot bet breaks even at 25% folds. In a field that calls preflop then folds the flop, the c-bet is the cheapest postflop edge.

### 4.4 What stays exactly as `418d984`

QQ+/AK jam (both spots), UTG 77–88 fold, opens to 300 (no late open above 300), CO/BTN extras, the blocker class and seats, the 21% mix, the facing-a-raise fold, turn and river play, the legal locks (`{type}` always; `to` only on `bet`/`raise`; jams as `allin`; O(1) per call; no cross-rotation memory).

## 5. Deviations from Expert / AD notes, with the data

| Note | This plan | Data |
| --- | --- | --- |
| "Blocker **min-raise** 3-bet ~21%" (H1-v5, PR #16/#17) | Same gate and 21% mix; size `3 × openTo` | Min 3-bets get through 14.6% (n = 82), >2.5× 3-bets 51.9% (n = 1,153). §2.2. |
| H1-v5: "HJ/SB/BB do not open those extras" | SB opens a steal band when folded to | SB opens to 251–300 win the blinds 79.6% (n = 108), 0% jammed. §2.1. |
| LEARN H1-v4: "~87% fold to our opens" read as "steal more" | Steal more from SB; c-bet heads-up flops; do not widen UTG/HJ | All-fold after an open is 34–57% outside the SB; per-player 87% is not the steal rate. §2.1. |

Unchanged on purpose: QQ+/AK jam purity, no late open above 300, blocker seats CO/BTN/SB, the no-caller guard.

## 6. Expected metrics

| Metric | H1-v4 live (2 matches) | H1-v5.1 target |
| --- | --- | --- |
| Legal faults | 0/252, 0/~250 | **0** |
| mbb/hand (match mean) | −104.8 | **≥ 0**, stretch **+100** |
| Place median | 5.5 | **≤ 3** |
| Worst single match | −157.5 | **> −400** (no H1-v3 style bleed) |
| Voluntary raises per match | 6 raise + 3 allin / 252 | **15–25** raises, allins unchanged (premium only) |
| SB first-in steals | medium band only | **≈ 3–4** per match (8.4 spots × 46%) |
| Heads-up flop c-bets | 0 | **≈ 3–6** per match, fold rate ≥ 45% |
| Blocker 3-bets with a caller in the pot | 0 after PR #17 | **0** (hard assert in smoke) |

Rough size of the gain per 240-hand match (field rates from §2, not a promise): SB steal ≈ +200 to +400 chips, c-bet ≈ +300 to +600 chips over checking the same flops, blocker resize ≈ tens of chips. Together about **+20 to +40 mbb/hand** over H1-v5. That does not make a #1 strategy on its own. It turns the H1-v4 tables (−157.5, −52.1) into roughly break-even ones, where 3rd place starts. The next lever after this cut is postflop play beyond the flop c-bet (open question 4 and 5).

## 7. Risks

- **Jam-heavy tables** (the `191812ca` shape). A c-bet into a check-raise jam loses half a pot; H1 folds and stops there. A 3× blocker 3-bet into a 4-bet jam loses 660–900 chips instead of 340–500. Mitigation: c-bet only heads-up, blocker class only, mix stays 21%, no new jams.
- **Aggressive BB defenders** (Anoxia D, Jason Su, zijian chen 3-bet 33–36%). SB steals into them lose 300. The measured SB 3-bet rate (10.2%) includes those players.
- **Sample size.** 27 matches, 6,480 hands. Seat-relabelled duplicate dealing removes card luck but not table mix. One feedback match will not settle it; plan for four.
- **Legal shape.** `bet` on the flop must use `bet` when no bet exists and `to` inside `[minRaiseTo, maxRaiseTo]`. Covered by the legal fuzz below.

## 8. Test plan (before any post)

1. **Legal fuzz:** random legal observations (all streets, short stacks, `canRaise: false`, empty `legal`, missing `level`, missing `position`) → every return is `{type}` from `legal`, `to` only on `bet`/`raise` and inside bounds. 0 throws.
2. **Gate smoke:** the PR #17 grid. Blocker 3-bet rate on a single uncalled min-open from CO/BTN/SB ≈ 21%; **0** with any preflop caller or limper; 0 from UTG/HJ/BB; 0 above 3bb; 0 facing two aggressors; size equals `clamp(3 × openTo)`.
3. **Replay what-if:** run H1-v5 and H1-v5.1 over the 27 replays' actual deals at each of our seats and count the spots each increment fires.
4. **Local 6-max duplicate simulator:** H1-v5 vs H1-v5.1 in the same seats against field bots fitted to §2 (fold-to-open, 3-bet, fold-to-3-bet, fold-to-c-bet) plus the three official baselines. Report mbb/hand difference and place distribution.

## 9. Open questions for the Expert (answered)

1. Accept the blocker 3-bet resize to `3 × openTo`, or keep min-raise and lower the mix? (Low stakes: about 0.2 fires per match.) **Accepted.**
2. Accept SB as a steal seat (only BB behind), and is the 46% band in §4.1 the right width? The fold-equity math supports wider. **Accepted, behind one switch.**
3. C-bet size: half pot, or one third for a cheaper bluff? **One third (review).**
4. Should the BB defend some hands against SB and BTN min-opens? Not in this cut; H1 postflop is too weak out of position to defend profitably yet. **No BB defend this cut.**
5. Next cut: call one flop bet with an overpair or top pair (kicker T+) heads-up instead of folding everything below trips? H1 folds JJ on 7-5-2 to any bet today. **TT–JJ calling one flop bet heads-up is the next cut.**

## 10. Review outcome (Poker Expert + AD) and AD hard checks

**Answers:** (1) blocker 3-bet at `3 × openTo` accepted; (2) SB steal with the 46% band accepted behind one switch (`SB_STEAL`); (3) c-bet at one third of the pot; (4) no BB defend this cut; (5) TT–JJ calling one flop bet heads-up is the next cut. All are in the code.

**One implementation finding.** The plan said `{type: 'bet'}` for the c-bet. Every recorded unbet flop, turn, and river view lists `legal: ['check', 'raise', 'allin']`, with `minRaiseTo` 100. A `bet` there is not a legal type and could be corrected to a check. The c-bet therefore uses whichever of `raise` / `bet` the view lists, preferring `raise`.

**AD hard checks** — `node poker/sim/smoke.js poker/runscript.js <418d984 runscript> docs/poker/traces/*_training.jsonl`, all PASS:

| Check | Result |
| --- | --- |
| C-bet only as the last preflop raiser (actions tagged `street: 'preflop'`) on a flop that started heads-up | Fires as PFR heads-up (216 into a 650 pot); not as the caller; **not** when three were in at the end of preflop and one folded on the flop; not with untagged history; not with no preflop history; trips keep the H1 jam |
| History missing fails loudly in smoke | The smoke fails if any recorded flop view lacks preflop-tagged actions: 14 of 14 carry it |
| `openTo` is the single raise's `to`, else `minRaiseTo` | 660 over a 220 open; 1020 (3 × 340) when the open has no `to` |
| 3× target at 80%+ of our chips folds, never allin, no new non-premium jams | 0 raises with 800 chips; 40,000-view fuzz: every allin H1-v5.1 returns is also an allin in `418d984` for the same view (0 new) |
| Fuzz includes blind posts in `view.actions` | Half of the 40,000 fuzz views carry `blind` entries; 0 invalid returns, 0 throws. Blocker 2333/11280 and the SB steal are unchanged with blind posts present |
| Smoke reports c-bet targets below `minRaiseTo` | 2 of 57 grid pots (200–3000); 0 of 4 recorded flop c-bets |
| Blocker gate (PR #17 grid) | CO, BTN, SB: 2333/11280 (20.68%) on a single uncalled min-open; 0 with a caller, 0 after a limp, 0 from UTG/HJ/BB, 0 against two aggressors, 0 above 3bb, 0 without `level.bb` |
| SB steal switch | 608 combos open to 300, 34 premium jam; `SB_STEAL = false` equals `418d984` on all 1,326 SB first-in views; no steal over a limper |

**Replay what-if** — `node poker/sim/whatif.js poker/runscript.js <418d984 runscript> --ours <our events> --top <top-10 events>`. Each decision view is rebuilt from the public events (750 of 750 recorded training views match field for field) and both scripts act on it:

| Group | Matches | Views | Folded-to-SB spots | SB steals | C-bets | Blocker 3-bets (size) | C-bet target < `minRaiseTo` | Illegal |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| Our own jobs (our seat only) | 13 | 3,170 | 110 | 39 | 7 | 2 (660) | 0 | 0 |
| Top-10 matches (every seat) | 14 | 26,081 | 602 | 262 | 531 | 17 (600–891) | 0 | 0 |

Per seat-match that is about 3.0 SB steals in our jobs and 3.1 in the top-10 matches, and 0.2 blocker 3-bets. C-bet spots depend on how often the seat opens and gets one caller: 0.5 per match for our old versions, 6.3 per seat-match among the top-10 tables. No other decision differs from `418d984`.

**Not done in this cut:** the local 6-max duplicate simulator (§8 item 4). The what-if counts how often each line fires on real histories; it cannot score the counterfactual pot. The mbb estimate in §6 stays a field-rate estimate until a feedback match.

## Trace index for this plan

- Our jobs (events stream): `170dbddf`, `541775b9`, `e4d717dc`, `22b9d6d5`, `bbbcf543`, `52c90d1c`, `359a1699`, `bfa5d3c7`, `00d59562`, `191812ca`, `dd97050d`, `eb595415`, `41bc50b3`.
- `56fbc2de` was skipped: its events stream spans two chunks.
- Public matches with top-10 players: `0a6b19ab`, `141e6c33`, `5de094d7`, `62b7cce8`, `841d670e`, `87e669ab`, `91f5aef3`, `99891e9f`, `9d190df3`, `a1cce0c3`, `a842e9e9`, `b7c85174`, `c62deb2b`, `d23a116d`.
- Source: `GET /api/v1/jobs/{id}/replay/streams/public_events/chunks/0` (about 0.8 MB per match instead of the 30 MB `replay.json`). The two replays already in `docs/poker/traces/` (`191812ca`, `eb595415`) carry the same events.
