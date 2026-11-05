# PLAN v11-B — Pure weight-space net, no rules hybrid (draft, 2026-11-05)

**Status:** draft for Jacky's review. Plan only. No trainer code, no harness code, no certificate tool, no weights, no GPU, no `tip.json`.  
**MAIN v10 stays LIVE and untouched.** `poker/runscript.js` sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`.  
**Branch:** `cursor/plan-poker-v11-hybrid-wsp-a79e` off `train/poker-v11` @ `c026150c`.  
**Companions:** [PLAN_v11_A_hybrid.md](PLAN_v11_A_hybrid.md) (findings F1–F11 and harness H0 are defined there) · [PLAN_v11_COMPARE.md](PLAN_v11_COMPARE.md)

## Approve / reject checklist

| # | Item | Recommended |
| --- | --- | --- |
| B1 | Plan B runs only as a capped probe beside Plan A, not as the main line (see COMPARE) | yes |
| B2 | Perception boundary: features may compute facts from the view, never actions or recommendations (§1.2) | yes, needs a ruling |
| B3 | The size vocabulary is seven output classes chosen by the net, including a 2×-pot overbet and a jam at any SPR (§2.2) | yes |
| B4 | Safety is proved, not structural: premium and jam certificates over input regions, re-run after every weight edit (§3.4) | yes |
| B5 | The distill-then-certify variant (B-D) is reported as a reference only, and is not run without a separate yes | yes |

## 0. Summary

Plan B is one small MLP that is the whole policy. There is no teacher, no premium floor, no size menu as a rules layer, and no jam floor. Code outside the net does three things only: compute features from the view, apply the platform legal mask, and turn the chosen class into `{type, to}`. Claude writes the weights by hand (WSP). Premium safety and jam discipline live in the weights, and they are proved over input regions by interval bounds or an exact MILP check.

What this buys over Plan A: no teacher anchor about 800 mbb/hand below v10, and an overbet size that Plan A's menu cannot express. What it costs: every safety property becomes a proof obligation on every edit, there is no fallback policy, and the whole 6-max strategy has to be authored from nothing. The strategy-authoring problem is the same one the H1 rule bots faced, and their live record is about break-even.

Calibrated P(success) for pure WSP: about **0.07** to pass the decisive offline panel against v10 and about **0.03** to hold v10's level on TEST. Details in §6.

## 1. Constraints and boundary

### 1.1 What is allowed outside the net

| Allowed | Not allowed |
| --- | --- |
| Features computed from the view (§2.1) | A teacher policy or its output as a feature |
| The platform legal mask, from `legal`, `canRaise`, `minRaiseTo`, `maxRaiseTo` | A premium floor, a jam floor, or any code that removes a legal action |
| Decoding the chosen class into a chip total, with the clamp `[minRaiseTo, maxRaiseTo − 1]` | A size rule that overrides the chosen class |
| Argmax over legal classes, ties to check/call | Sampling, `Math.random`, a clock |
| A fail-safe for non-finite logits: check if free, else call. It never folds. v10's `passive_` returns `fold` when facing a bet, and v10 falls back to it on exceptions and non-finite values, so Plan B does not copy it | Any state carried between calls |

### 1.2 Perception boundary (needs a ruling)

Postflop hand strength cannot be computed from raw cards inside a 10k MLP, so made-hand category and draws are features, as in v10's own 120-d feature vector (`made_`, `straight_` in `runscript.js`). The proposed boundary: **features compute facts about the cards, the pot, and the history, never an action or a recommendation.** Under that rule:

- Hand category, draws, pot odds, SPR_eff, position, and raise counts are facts. Allowed.
- A teacher one-hot, an "H1-v7 open band", or a "should jam" bit are recommendations. Not allowed.
- A "premium" bit is a fact, but Plan B leaves it out on purpose. The net gets rank one-hots and computes premium itself (§3.1), so the premium logic is visibly in the weights and is what the certificate proves.

## 2. Observation, actions, and parameter budget

### 2.1 Observation (64 features)

| Group | Features | n |
| --- | --- | ---: |
| Hole cards | high rank one-hot (13), low rank one-hot (13), pair, suited, gap / 12 | 29 |
| Made hand (0 preflop) | category bin {none, pair, two pair, trips, straight or better}, top pair, overpair, flush draw, straight draw, board paired, board three-plus suited | 11 |
| Street | one-hot | 4 |
| Position | one-hot BTN, SB, BB, UTG, HJ, CO | 6 |
| Price | toCall / (pot + toCall), min(SPR_eff, 20) / 20, log2(1 + pot / 100) / 8, faced bet / pot (clipped at 3) | 4 |
| Action context | preflop raise count {0, 1, 2, 3+}, raises this street / 4, we were the last aggressor, live players / 6, players still to act / 5, we have already acted this street | 9 |
| Mix | u = H1-v7's `mix_unit(view)` (FNV-1a over hole cards, pot, street), used only as a hash, not as a recommendation | 1 |

SPR_eff is `reward_xform.spr_of`. All binary features are exactly 0 or 1, which is what makes the predicate units in §3 exact.

### 2.2 Actions (7 classes)

FOLD, CC (check or call), S1, S2, S3, S4, JAM.

| Class | Preflop total | Postflop total |
| --- | --- | --- |
| S1 | 2.5 × last raise-to | curbet + 1/3 · (pot + toCall) |
| S2 | 3 × last raise-to | curbet + 2/3 · (pot + toCall) |
| S3 | 4 × last raise-to | curbet + 1 · (pot + toCall) |
| S4 | 6 × last raise-to | curbet + 2 · (pot + toCall) |

Examples: unopened 250 / 300 / 400 / 600; facing an open to 300, 750 / 900 / 1,200 / 1,800; facing a 3-bet to 900, 2,250 / 2,700 / 3,600 / 5,400.

- A size class is legal when `canRaise` holds and its total, clamped up to `minRaiseTo`, is below `maxRaiseTo`. A class that would reach `maxRaiseTo` is illegal, and the net has to choose JAM to put the stack in. This is legality, not a size rule: there is no near-jam at `maxRaiseTo − 1` unless a bin lands there honestly.
- JAM is legal whenever `allin` is in `legal`. There is no jam floor.
- Why classes and not a continuous size head like v10's: a continuous head is where B5 failed (F4), and its output cannot be bounded by a region proof as simply. The classes are the net's vocabulary, not a filter on it. They are chosen to keep the line v10 earns with: S4 is a 2× overbet (v10's raises are p50 1.77× pot, F11), and JAM is available at any SPR.

### 2.3 Network and budget

64 → 80 ReLU → 32 ReLU → 7 linear, plus a skip connection from the first hidden layer to the output.

| Block | Parameters |
| --- | ---: |
| 64 × 80 + 80 | 5,200 |
| 80 × 32 + 32 | 2,592 |
| 32 × 7 + 7 | 231 |
| Skip 80 × 7 | 560 |
| **Total** | **8,583** |

Why this size:

- **Preflop needs about 50 first-layer units.** About 24 spots (6 positions × 4 facing levels) times two thresholds (enter, raise), plus 4–6 units for premium and pair tiers. A hand-strength score that is linear in the rank one-hots (a Chen-like table, as in the official baselines' `p4Preflop`) lets one unit test "score ≥ θ in this spot" exactly, so the chart costs one unit per threshold, not one per hand.
- **Postflop gets about 30 first-layer units** for category × price × position predicates, and **32 second-layer units** for compound motifs (value versus bluff by SPR band, multiway shrink, river polarization).
- **The skip connection** lets a first-layer predicate write straight to the logits. Most motifs need nothing deeper, and their effect is then readable from one row of weights.
- **Smaller is safer.** 112 ReLUs keep an exact MILP check cheap, and interval bounds stay tight enough to close certificates without solving. Doubling the width would mostly add room for authoring mistakes.
- **The export is about 90 KB** against a 4,096 KiB cap.

## 3. How WSP encodes the policy

### 3.1 Premium

Preflop indicator `pre` is the street one-hot. Two first-layer units, exact on binary inputs:

- p_QQ+ = ReLU(hi_Q + hi_K + hi_A + pair + pre − 2). It is 1 for QQ, KK, AA preflop and 0 for every other input.
- p_AK = ReLU(hi_A + lo_K + pre − 2). It is 1 for AK preflop and 0 otherwise.

A third unit p_AAKK covers AA and KK on every preflop decision. Through the skip connection the premium units write −W to FOLD, +W_c to CC, and positive weight to S2 and S3. Jamming premiums is allowed only against a 3-bet or more: a second-layer unit p ∧ (preflop raise count ≥ 2) writes to JAM. QQ and AK are protected on the first preflop decision, using "we have already acted this street" = 0. That matches the soft-watch metric, the same scope as Plan A's floor.

### 3.2 Sizing

Size is a class choice driven by predicates:

- Preflop: open S2 (3×) by default and S1 (2.5×) from the BTN. 3-bet S2 in position and S3 (4×) out of position. 4-bet S1 or JAM by SPR.
- Postflop, by made hand and texture:
  - S1 c-bet on dry boards;
  - S2 or S3 for value on wet boards;
  - S4 river overbet only for a polarized range, meaning nut-class hands plus a u-gated bluff share;
  - JAM for value at SPR_eff ≤ 1.5, and with straight-or-better at any SPR.

### 3.3 Aggression and mixing

A frequency θ is one unit ReLU(k·(θ − u) − M·(1 − gate)), where `gate` is a conjunction of binary predicates. With k large it is a step: on for a fraction θ of hash values. Bluff shares are set from the bet size: against a pot-sized bet the bluff-to-value ratio is about 1:2, so θ follows the value-hand frequency in that spot. Check-back and multiway shrink are negative weights on the size classes from the same kind of gated units.

### 3.4 Certificates (the safety layer, in weights)

Each certificate is a statement about the logits over an input region. It is checked first by interval bound propagation (IBP) and, if IBP is too loose to close, by an exact MILP over the ReLUs.

| Certificate | Region | Claim |
| --- | --- | --- |
| C-PREM-1 | AA or KK, preflop, every decision | ℓ_CC − ℓ_FOLD ≥ 2 |
| C-PREM-2 | QQ or AK, preflop, first decision this street | ℓ_CC − ℓ_FOLD ≥ 2 |
| C-JAM-1 | Preflop, raise count ≤ 1, SPR_eff > 3 | ℓ_JAM < max over size classes and CC, by ≥ 1 |
| C-JAM-2 | Postflop, one pair or weaker, SPR_eff > 3 | ℓ_JAM < ℓ_CC, by ≥ 1 |
| C-CHECK | toCall = 0 | Nothing to prove: `fold` is not in `legal` |

CC is always legal when FOLD is, so ℓ_CC > ℓ_FOLD is enough to keep FOLD from being chosen. The regions cover every continuous feature over its full range and every u in [0, 1). The tool is CPU-only. It needs a pinned MILP solver when the harness is built; `scipy` is not installed on this box today.

## 4. Stages

- **WB0 — null net.** All weights 0, and the CC bias +1: always check or call. It is a known-behavior bot for the harness: VPIP 100%, no raises, deterministic. It is not the official `calling_station.js`, which folds postflop without a pair or a draw.
- **WB1 — preflop compile.** Write the reference chart first, as a table per position and facing level, then compile it into first-layer threshold units plus the premium units. PASS needs at least 97% frequency-weighted agreement with the chart over the 169 hand classes × 24 spots, with every mismatch listed.
- **WB2 — certificates.** C-PREM-1, C-PREM-2, C-JAM-1, C-JAM-2 close, plus the U2-style exhaustive premium grid and the replayed TEST v3 spot (BB QQ facing an open to 220).
- **WB3 — postflop.** Value, call-down, c-bet, check-back, and bluff motifs on the made-hand features, with one sheet per motif as in Plan A §4.5.
- **WB4 — edit loop.** One motif change at a time on development seeds. After every edit, re-run all certificates and the unit gates; an edit that breaks one is reverted, not patched around. Fresh seeds decide.
- **B-D (reference, separate yes).** Distill v10's greedy decisions onto the seven classes with no projection: v10's near-jams go to JAM or S4 by chip total, and its rare premium folds are kept as labels. Then patch the certificates by constrained fine-tuning. That is training, so it is not pure Plan B. It is listed to show what a trained version of this net would look like.

## 5. Offline harness and gates

The harness is Plan A's H0 (engine, opponents by exact bytes, scorer, duplicate panel, #104 calibration), plus the certificate tool.

| Gate | Check |
| --- | --- |
| UB1 mask | 10⁶ random legal views plus the 718-view export `--check` set: 0 illegal returns, every `to` inside `[minRaiseTo, maxRaiseTo − 1]` |
| UB2 premium | The Plan A U2 grid: 0 folds in scope. Then C-PREM-1 and C-PREM-2 |
| UB3 jam | C-JAM-1 and C-JAM-2, plus no JAM on fuzz views inside those regions |
| UB4 budget | ≤ 10,000 parameters, ≤ 64 features, a pure function of the view |
| UB5 parity | Python reference against the exported JS: logit max-abs < 1e-5, 0 action mismatches |
| UB6 export | ≤ 4,096 KiB, `act` mean ≤ 20 ms and worst ≤ 50 ms, no `Math.random`, no clock |
| UB7 loader | Refuses any weight path under `poker/v11/runs/` or without a committed sha256. There is no resume flag |
| G1 | Plan A's G1 unchanged: B6 seeds 9102, 9112, 9122, 9132, 9142, 240 hands, one rotating seat against 5×H1-v7, compared on the same deals with probe C2 (H1-v7′) and printed next to v10 |
| G2 | Plan A's G2 unchanged: the decisive paired panel against v10 LIVE, fresh seeds decide |

FAIL at any gate means no tip, as in Plan A. PASS leads to the same draft tip PR, AD HARD-BLOCK, Expert re-smoke, and Jacky tip-go for TEST only. MAIN v10 stays untouched until a separate flip.

## 6. Calibrated P(success): pure WSP under Plan B

| Tier | Meaning | Pure WSP | B-D (reference) |
| --- | --- | ---: | ---: |
| S0 | UB1–UB7 pass, all certificates close | **0.80** (0.70–0.90) | 0.75 (0.60–0.85) |
| — | Each motif does what its sheet says | 0.85 | — |
| S1 | G1 PASS | **0.45** (0.30–0.60) | 0.55 (0.40–0.70) |
| S2 | G2 PASS on fresh seeds | **0.07** (0.03–0.14) | 0.25 (0.14–0.36) |
| S3 | TEST n ≥ 100: premium 0/N and mean within 1 SE of the same-window MAIN v10, or above | **0.03** (0.01–0.06) | 0.12 (0.06–0.20) |
| S-safe | No live premium fold | 0.97 | 0.95 |

**Assumptions.** H0 calibrates against #104. The perception boundary in §1.2 is accepted. The certificate tool exists before WB2. No PPO and no GPU in the pure column.

**Why these numbers.**

- **S0 is lower than Plan A's 0.95** because safety is a proof, not a missing action. Certificates can fail to close when the u-gated bluff units or the second layer widen the interval bounds, and the region specification itself can be wrong.
- **S1 is lower than Plan A's 0.70** because there is no mirror base to fall back on. The first complete policy is also the first thing G1 sees. Beating 5×H1-v7 is not hard for an aggressive policy, since H1-v7 folds 94.8% to opens and folds every non-trips hand to a postflop bet. But WB1 and WB3 have to work together the first time, with no fallback.
- **S2 and S3 are the strategy problem.** Plan B is "a full hand-authored 6-max policy, written as weights". The weight form adds certifiability and editability, not poker knowledge. Hand-authored bots on this platform: H1-v2 +258 on one gate match and +25 pooled over three, H1-v7 +11.7 over eight, T30 −363.5. v10 is +839.52. Plan B removes Plan A's anchor and adds overbets and high-SPR value jams, which is upside, but it also removes the fallback that keeps an unauthored spot at H1-v7′ instead of at whatever the weights happen to say.
- **The panels are easier than the field.** esc5 never calls a 4-bet and checks or folds every postflop street, so authored exploits will score on esc5x5 on fresh seeds too. The field does not run escalator code. That is why S3 is less than half of S2.
- **B-D is higher at S2 and S3 because its labels come from v10.** It stays below Plan A with W3 (0.30 / 0.17) because the distilled net inherits v10's rare premium folds and near-jams. The certificate patch then fights the fit, and IBP on trained weights is loose, so the MILP and the margins may not close without fidelity loss.

### 6.1 The premium-fold and fat-tail failures, honestly

Soft-rule PPO failed on exactly these two properties:

- **Premium.** The premium protect was a soft term, and training wore it down:
  - TEST v3 folded BB QQ to an open to 220.
  - v10 folded 1 of 6,096 premium first actions live, which is the ROLLBACK trigger.
  - On `discrete_v1x5`, v10 itself shows 6 folds in 167 premiums (DIG #113).
  - The v11 confirm gates rejected 19 of 20, 15 of 15, and 12 of 18 confirms.
  - The B5 reward flags skip premiums, and A2's premium mass jammed 78.7% of the time.
- **Fat tail.** v10 earns in big pots: the top 10% of jobs carry 79% of total mbb, and per-job war2 correlates with mbb at +0.47. But the v11 pilots turned "big pots" into jam machines (A0 all-in 18.4%, commit/VPIP 100%).

What Plan B fixes, and what it does not:

| Failure | Pure Plan B | Residual risk |
| --- | --- | --- |
| Gradient erosion of the premium protect | Gone: no gradient touches the weights after WB2 | **Edit drift.** A WB4 edit lowers the premium margin. Mitigated only by re-running the certificates on every edit, as a hard gate |
| A fold the smoke never saw (v10 passed #104 gate (c) with 0 folds, then folded live) | The proof covers the whole region, not sampled views | **Region mis-specification.** The proof is about features. A card-parse or feature bug ('T' versus '10', suit order) puts a live premium outside the proved region. U7-style JS↔Python parity on the premium grid is the only defense |
| B-D brings the gradient back | Not run without a yes | The premium fold returns as a training label, as in v10 |
| Jam machine | C-JAM-1 and C-JAM-2 forbid the A0/A2-style jams | **Wars by raises.** S3 and S4 raises at SPR > 3 with marginal hands can still build 100bb pots. No certificate covers that, and Plan B has no jam floor or menu cap. G2 watches it only through `fat_dom`, the war counters, and the esc5x5 bar |
| Fat tail as v10's edge | S4 and high-SPR value jams keep the line | **Strategy weakness.** The authored policy may not win the big pots it builds. This is the most likely failure, and no certificate can address it |
| Interval bounds too loose to close | MILP fallback | **Certificate cost.** If MILP is slow at 112 ReLUs, WB4's per-edit gate slows down. That is a speed problem, not a safety one |

**Failure modes, roughly by weight.**

1. **Strategy weakness** (about 50% of failures). The authored policy is legal, safe, and roughly break-even, like the H1 series.
2. **No fallback** (about 15%). Unauthored or rare spots play badly with no H1-v7′ underneath.
3. **Panel-to-field transfer** (about 15%). Exploits of known-code panels do not carry over.
4. **Certificates fail to close or slow the loop** (about 10%).
5. **Harness definitions and calibration** (about 10%). Shared with Plan A.

**What would move the estimate.** WB1 agreement at 99% or above, with G1 well clear of C2, raises pure S2 toward 0.10. A G2 composite above Plan A's C2 at the same stage would say the anchor was costing more than the fallback saves, which is the case for Plan B; then revisit B1.

## 7. Risks against Plan A

| Topic | Plan A | Plan B |
| --- | --- | --- |
| Premium | Structural: `fold` is removed | Proved per edit. Exposed to region and feature bugs |
| Jams | Structural floor at SPR 3 | Certified only on stated regions. Wars by raises are uncovered in both plans, and Plan B can also build them with S4 |
| Size vocabulary | 6 classes capped at pot | 7 classes with a 2× overbet, closer to v10's line |
| Default play | H1-v7′ on every spot the residual does not touch | Whatever the weights say. There is no fallback |
| Anchor | The teacher is about 800 below v10 | None |
| Edit safety | An edit cannot break a floor | Every edit is a proof obligation |
| Harness | H0 | H0 plus a certificate tool |
| Purity | Hybrid | One net. All behavior in weights |

## 8. Not in this plan

No harness, no certificate tool, no weights, no train, no tip, no runscript edit, and no MAIN flip. No PPO and no GPU. B-D is described, not authorized.
