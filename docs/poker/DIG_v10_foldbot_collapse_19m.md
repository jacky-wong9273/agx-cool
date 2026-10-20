# DIG — poker-v10 foldbot collapse @ ~19.2M (Jacky RTX 4080 full run)

**When dig finished:** 2026-10-19 ~22:30 HKT (Asia/Hong_Kong)  
**Scope:** Read-only dig + draft. **Do not tip. Do not push. MAIN v9 held.**  
**Run:** Jacky RTX 4080 full train ~19.2M table-hands (target 20M). Observed collapse from HEALTHY early (~74k) to late fold-heavy policy.  
**Prior related:** mid-abort TEST tip ~12M (`799ebfe6` / net1_h11985000) showed QQ fold vs open / AK open-folds / blind-bleed chips — weaker policy, **different manifestation** than this late dist≈0.95 foldbot.

## Code / DESIGN sources (located)

| Source | Path / ref |
| --- | --- |
| Local train tree | `/workspace/agx-cool-pr63/poker/v10/` (`train.py`, `gae.py`, `reward_xform.py`, `spots.py`, `escalators.py`, `tables.py`, `league.py`) |
| GitHub branch | `jacky-wong9273/agx-cool` · `cursor/poker-v10-league-ppo-a761` @ `06c2c989…` (cuts landed via merged PR **#63** `cursor/poker-v10-cuts-92bb` @ `742f6c23`) |
| Expert DESIGN | `docs/poker/DESIGN_v10_anti_allin_war.md` (also `/workspace/learn_draft/DESIGN_v10_anti_allin_war.md`) |
| Trainer DESIGN | `poker/v10/DESIGN.md` — explicit: **“The heat bias does not anneal.”** |
| Prior re-smoke | `/workspace/learn_draft/RESMOKE_PR63_poker_v10_cuts.md` RISK flag #2: heat does not anneal |
| Mid-abort softwatch | `/workspace/learn_draft/SOFTWATCH_TESTv3_799ebfe6_fold.md`, `DIG_QQ_fold_ce35b1b7_799ebfe6.md` |

Line cites below refer to the local pr63 tree (matches league-ppo + PR #63 cuts).

---

## 1. Symptom timeline

| Phase | Hands (table) | Dist [f,c,r,a] | Explore | Premium / cuts | Notes |
| --- | ---: | --- | --- | --- | --- |
| **HEALTHY early** | ~74k | ≈0.61–0.69 / 0.11–0.17 / 0.11–0.14 / 0.07–0.11 | T≈1.30 eps≈0.149 ent_c≈0.0199 | premium_allin≈0.20 premium_raise≈0.15; heat_spots rolling; illegal=0 | Matches schedule at frac≈0.0037 |
| **Mid-abort TEST tip** | ~12M | Live VPIP~20% but premium pathologies | T≈1.12 eps≈0.066 ent≈0.009 | QQ fold vs open; AK open-folds; EV ~−200 mbb | Softwatch: not fold-every-hand; TRAIN quality weak |
| **LATE COLLAPSE** | ~19.2288M–19.229M | **≈0.94–0.98 / 0.01–0.04 / ~0 / ~0** | **T=1.01 eps=0.015 ent_c=0.0027** | premium_allin=0.03 premium_raise=0.02; checkback=0.91; call_facing_bet=0.03 | raise_potx often **nan**; post_potfrac_p50=**n/a** (no raises) |
| League | throughout | — | — | pfsp best3 stuck: `net0_h125000_mbb+5`, `net2_h145000_mbb+5`, `net4_h130000_mbb+5` | Live nets drift; frozen “best” stay early |
| Cuts counters (late) | — | — | — | train_cap_hit≈**1.36M**; heat_spots≈**716k** | illegal=0; roll_mbb all **−1…−4** |

Schedule check (defaults `temp0=1.3→1.0`, `eps0=0.15→0.01`, `ent0=0.02→0.002`, target 20M) reproduces late numbers exactly:

| h | frac | T | eps | ent_c |
| ---: | ---: | ---: | ---: | ---: |
| 74k | 0.0037 | 1.299 | 0.1495 | 0.0199 |
| 19.2288M | 0.9614 | 1.012 | 0.0154 | 0.0027 |

Cite: `train.py` anneal loop `frac = st["hands"] / target` then `lin(temp0,temp1)`, `lin(eps0,eps1)`, `lin(ent0,ent1)` (`train.py:577–579`, `346–348`, defaults `91–96`).

---

## 2. Mechanisms that bias toward fold (trace)

### 2.1 `heat_fold_loss` / `heat_fold_bias` — **does NOT anneal**

- **Gate:** `facing_heat` = preflop ∧ `pf_raise_n >= 2` (`spots.py:76–85`). First 3bet (`pf_raise_n==1`) is **not** heat.
- **Apply:** heat flag on traj = facing_heat ∧ ¬premium (`tables.py:161`); AA/KK/QQ exempt.
- **Loss:** batch-mean `(logsumexp(raise/allin) − logsumexp(fold/call)) * bias` (`gae.py:115–139`). Default `--heat-fold-bias 0.15` nats (`train.py:101`).
- **Update:** added every PPO step at **full bias** — not passed through `aux_coef` (`train.py:383–384` vs anneal only for size/checkback/calldown at `341–343`, `580–581`).
- **DESIGN:** `poker/v10/DESIGN.md` Train-only cuts / Aux: *“The heat bias does not anneal.”* RESMOKE RISK #2 same.

**Fires when:** learnable non-premium decision facing PF 4bet+ (two raises already in). Counter `heat_spots≈716k` over the run ≈ continuous pressure, not a rare aux.

### 2.2 `reward_xform` winsorize / clamp / premium skip

- GAE-only: ±80bb (`--reward-cap-bb`); deep all-in SPR>6 → ±40bb (`reward_xform.py:50–79`).
- AA/KK/QQ **skip** clamp (`premium=True` → raw).
- PFSP / roll_mbb / greedy stay **raw** (`train.py:599–600`, DESIGN).
- Counter `train_cap_hit≈1.36M`: many non-premium war hands had their GAE target shrunk → **anti-war gradient** (DESIGN cut #1 intent) but also **reduces upside of continuing/raising** in big pots for everyone except QQ+.

### 2.3 Entropy / T / eps anneal → near-zero exploration late

| Knobs | Start → end | Late @19.2M |
| --- | --- | --- |
| `ent_c` | 0.02 → 0.002 | 0.0027 |
| `temp` T | 1.3 → 1.0 | 1.01 |
| `eps` | 0.15 → 0.01 | 0.015 |

Behavior: `(1−ε) softmax(logits/T) + ε uniform(legal)` (`poker/v10/DESIGN.md` Continuous raise head; `gae.py:38–49`, `actors.py`). Once policy mass sits on fold and ε≈0.01 / ent_c≈0.002, **escape from fold mode is vanishingly hard**.

### 2.4 Escalator PFSP (esp. esc5 jam-else-fold)

| Id | Mix (non-QQ+) | Cite |
| --- | --- | --- |
| esc3 | 28% 3bet / 18% call / else fold | `escalators.py:33–35,148–168` |
| esc4 | 8% jam + 10% size + 4% call / else fold | `39–41,173–198` |
| esc5 | 30% 3bet opens; facing 4bet **45% jam else fold; never calls** | `45–46,203–228` |
| Postflop | check or fold to bet | `_postflop` `126–133` |

PFSP: unseen escalators at floor 0.40; later clamped `[0.40, 1.50]` (`adjust_escalator_weights`, `escalators.py:49–62`; `train.py:108–109,585–586`). Intent: teach escape vs re-raise→jam. Side effect: **fold-heavy frozen seats** + jam-or-fold geometry teaches learners that continue lines are rare / punished unless QQ+.

### 2.5 Aux that rewards passive / punishes raise (mild, annealed)

| Aux | Effect | Anneal? |
| --- | --- | --- |
| `heat_fold_loss` | pushes fold/call vs raise/allin on heat | **NO** |
| `size_shortfall_loss` | push μ up on small postflop raises | yes → 1/5 |
| `checkback_bonus` | +GAE for IP multiway high-SPR weak-made check | yes → 1/5 |
| `calldown_bonus` | +GAE for call facing bet with pair+ | yes → 1/5 |

Late `checkback_rate=0.91` + `call_facing_bet_rate=0.03` = checkback aux “worked”; calldown did **not** save aggression. No aux **directly rewards fold frequency**, but heat_fold_loss **explicitly** increases fold/call mass vs raise/allin.

### 2.6 `feat_bump` / train_cap

- `--feat-bump` must be 0; resume refuses mismatch (`train.py:110,136–139`; `league.py` `checkpoint_feat_mismatch`). **Not a cause** of foldbot (schema lock held).
- `train_cap_hit` is a **symptom counter** of how often anti-war clamp fired — corroborates cut #1 pressure, not a separate bug.

### 2.7 Pick gate / best3 frozen early while live nets drift

- Snapshots only enter best3 if they beat the net’s kept set and pass spike gate (`consider` `train.py:475–494`; `spike_reason` `league.py:119–131`: need ≥50k hands; block mbb>80 before 200k).
- Observed best3 stuck at **~125k–145k / +5 mbb**. After collapse, greedy self-play scores are **negative** (blind bleed / fold), so **no later snapshot displaces early +5**.
- Frozen pool keeps seating those early healthy nets; **learnable live nets** keep updating into fold mode → PFSP “best” no longer represent live policy. Tip from `latest.pt` / end nets = foldbot; tip from best3 early = different story.

---

## 3. WHY late collapse (not just mid-abort)

Mid-abort (~12M): exploration still mid-schedule (T≈1.12, eps≈0.07, ent≈0.009). Live tip showed **voluntary play** (VPIP~20%) with **premium overfolds** — undertrained / weak, not dist-f≈0.95.

Late (~19.2M): three locks close together:

1. **Exploration floor hit** — T→1, eps→0.01, ent_c→0.002 (code schedule). Policy cannot resample raise/allin enough to escape.
2. **Non-annealing heat** — still +0.15 nats every heat row after 716k heat spots; aux anneals away, heat does not (`DESIGN.md`).
3. **Anti-war reward + fold-heavy curriculum** — clamp shrinks war EV for non-premium; esc5/postflop scripts teach jam-or-fold / check-or-fold; checkback bonus pays passive.

**Fold local optimum:** folding rarely produces huge negative GAE (blinds only); raising into escalators / multiway can hit ±80bb clamp after a lost war; with entropy≈0 the PPO surrogate reinforces the already-dominant fold class. Premiums are exempt from heat/clamp but share the trunk — late `premium_allin_rate 0.20→0.03` shows **even QQ+ aggression collapsed**, proving this is not “heat-only on KQs.”

**best3 frozen early:** pick gate correctly kept early +5; live nets then drifted. Exporting **latest** (or mid-abort without fold gates) ships the drift.

---

## 4. Ranked root causes (evidence)

| Rank | Cause | Evidence | Role |
| ---: | --- | --- | --- |
| **1** | **Entropy / eps / T anneal → near-zero late** with no floor | Defaults `ent1=0.002`, `eps1=0.01`, `temp1=1.0` (`train.py:91–96`); late logs match schedule; dist f→0.94–0.98, raise≈0, raise_potx nan | **Primary lock-in** — without this, heat/clamp alone less likely to freeze foldbot |
| **2** | **`heat_fold_bias` never anneals** while aux does | `gae.py:115–139`; `train.py:383–384` vs `aux_coef`; DESIGN.md “heat bias does not anneal”; `heat_spots≈716k` | **Continuous fold nudge** on 4bet+; RESMOKE flagged |
| **3** | **Anti-war GAE winsorize + escalator fold/jam curriculum** | `reward_xform.py`; `train_cap_hit≈1.36M`; esc5 jam-else-fold (`escalators.py:203–218`); checkback_rate=0.91 | **Shapes EV** so passive/fold looks safer than war/raise |
| **4** | **Pick gate / tip-from-latest mismatch** | best3 stuck h≈125–145k mbb+5; live roll_mbb −1…−4; mid-abort tip pathologies | **Shipping failure** — does not cause train collapse but selects bad tip if latest tipped |
| **5** | Mild annealed aux (checkback) | late checkback 0.91 | **Amplifier**, not root |
| **—** | feat-bump | held at 0 | **Not implicated** |

---

## 5. What AD tip gates would catch

Add / harden **pre-tip / softwatch gates** (train log + tip smoke), independent of MAIN:

| Gate | Fail if | Catches |
| --- | --- | --- |
| **Fold-dist** | rolling `dist[f] > 0.85` (or rising >+0.15 from early baseline) for N eval windows | Late collapse |
| **Aggression floor** | `dist[r]+dist[a] < 0.05` or `raise_potx` nan / `post_potfrac_p50=n/a` for N windows | No-raise mode |
| **Premium floor** | `premium_allin_rate < 0.08` **or** `premium_raise_rate < 0.08` (vs early ~0.15–0.20) | QQ+ folded into passive (observed 0.03/0.02) |
| **Call-down floor** | `call_facing_bet_rate < 0.05` with `checkback_rate > 0.8` | Passive-only pathology |
| **Explore floor** | `ent_c < 0.005` **and** `eps < 0.03` **and** fold-dist high | Coupled collapse |
| **Roll mbb** | all 6 nets `roll_mbb < 0` for M consecutive evals | Blind-bleed foldbot |
| **best3 freshness** | max best3 `hands` ≪ run `hands` by >5M while live dist collapsed | Frozen early / tip-latest mismatch |
| **Tip pick** | refuse tip from `latest.pt` / `export_net0` if any fold gate fails; require best3 (or early healthy) snapshot that passes gates | Prevent mid/late tip of foldbot |
| **Legal** | illegal≠0 abort (already) | held (0) — not the failure mode |

Mid-abort TEST tip (`799ebfe6`) would have **failed premium / EV gates** even if fold-dist gate passed (VPIP ok, QQ/AK folds bad).

---

## 6. Fix hypotheses (concrete; train-only; tip held)

1. **Anneal heat:** `heat_fold_bias(t) = lin(0.15, 0.0 or 0.03, frac)` same schedule as aux — or shut off after N heat_spots / after fold-dist recovers. DESIGN currently forbids anneal → **change DESIGN + code**.
2. **Entropy / eps floor:** e.g. `ent1≥0.008`, `eps1≥0.05`, or hold anneal after frac=0.5; optional entropy **bonus** when `dist[f]>0.75`.
3. **Early-stop / rollback on fold-dist:** if `dist[f]>0.85` for K windows, stop update or restore last healthy snapshot into live nets.
4. **Tip pick = best early net that passes gates**, never latest: prefer `net*_h125000_mbb+5` family (or last pre-collapse ckpt), not `latest.pt` @ 19.2M, not mid-abort without gates.
5. **Tip-side premium floor:** export/smoke: on QQ+ facing open / unopened BTN-CO, argmax must not be fold (or rate gate on synthetic spots).
6. **Curriculum:** soften esc5 (add call band; reduce jam-else-fold); lower escalator floor/cap late; or phase escalators out after mid-run.
7. **Clamp:** consider softer winsorize late, or skip clamp when SPR high but hand is **value** (beyond QQ+); watch `train_cap_hit` rate.
8. **Retrain cuts package:** heat anneal + ent/eps floor + fold-dist abort + tip-from-best3-with-gates; keep feat-bump=0; MAIN v9 untouched.

---

## 7. Recommended next actions for Jacky

| Action | Recommendation |
| --- | --- |
| **Tip now?** | **No.** Do not tip latest @19.2M. Do not promote mid-abort `799ebfe6` to MAIN. **MAIN v9 held.** |
| **Keep which `.pt`?** | **Keep early best3:** `net0_h125000_mbb+5`, `net2_h145000_mbb+5`, `net4_h130000_mbb+5` (and any other pre-collapse snapshots that still show healthy dist / premium rates). Treat `latest.pt` @ ~19.2M as **foldbot artifact** for dig only. Mid-abort `net1_h11985000` = known weak/premium-fold — archive, do not tip without gates. |
| **Retrain?** | **Yes**, with cuts from §6 (minimum: anneal heat + entropy/eps floor + fold-dist early-stop). Re-smoke PR #63 RISK #2 as a **blocking** item next time. |
| **AD** | Wire §5 gates into tip checklist before any TEST tip. |
| **This dig** | Draft only under `/workspace/learn_draft/`. No push. No tip. |

---

## 8. Bottom line

Late foldbot is the **scheduled exploration collapse** locking in a policy that **non-annealing heat** + **anti-war clamp** + **fold/jam escalators** made attractive. Mid-abort was a **weaker** cousin (premium folds, still voluntary). best3 early nets are the only salvage candidates from this run; **latest is not tippable**.

*Dig only. MAIN v9 held. No tip / no push from this file.*
