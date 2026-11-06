# PLAN v11-A — Expert hybrid: rules plus a ≤10k residual net (draft, 2026-11-05)

**Status:** draft for Jacky's review. Plan only. No trainer code, no harness code, no dig run, no GPU, no `tip.json`.  
**Implementation (2026-11-06, approved by Jacky):** see [IMPL_v11_A_planA.md](IMPL_v11_A_planA.md) and `poker/v11a/`. Only the untrained W0 and W1 draft exist. W2 and W3 are not run, and nothing is a tip. The plan text below is unchanged.  
**MAIN v10 stays LIVE and untouched.** `poker/runscript.js` sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, platform version 10, `net3_h505000_mbb+96`. Soft-watch n=1021 recommends ROLLBACK; that is a separate Jacky decision and this plan does not touch it.  
**Branch:** `cursor/plan-poker-v11-hybrid-wsp-a79e` off `train/poker-v11` @ `c026150c` (seed `140f1aea` plus the PR #120 trace drop).  
**Companions:** [PLAN_v11_B_weightspace.md](PLAN_v11_B_weightspace.md) · [PLAN_v11_COMPARE.md](PLAN_v11_COMPARE.md) · summary JSON [traces/plan_v11_why_what.json](traces/plan_v11_why_what.json)

Terms used below:

- **Teacher**: the H1-v7 rule bot (`poker/v10/h1v7.py`, port of agx version 7, `f8cb1d2`, code hash `72dbc29446d3`).
- **Residual**: the ≤10k-parameter net that adds Δ to the teacher's logits.
- **WSP** (weight-space programming): Claude writes or edits the residual's weights and init by hand. No PPO.
- **Platform mbb/hand**: chip delta × 10 (bb = 100). This is the unit the soft-watch and agx.cool use.

## Approve / reject checklist

| # | Item | Recommended |
| --- | --- | --- |
| A1 | Plan A is the main v11 line | yes |
| A2 | Premium floor: QQ/AK on by default, and AA/KK on every preflop decision (§3.2) | yes |
| A3 | Preflop menu sizes in multiples of the last raise-to; postflop pot fractions; still 6 classes (§3.3) | yes |
| A4 | Teacher is H1-v7′, which is H1-v7 projected onto the menu and the jam floor, and it is scored on its own (§3.4) | yes |
| A5 | The teacher is a prior and a fallback, not the strategy owner: margin κ = 2 nats, residual \|Δ\| ≤ 4 nats, and the net may widen ranges (§3.5) | yes |
| A6 | Mixed frequencies come from a deterministic hash input (H1-v7's `mix_unit`), not from sampling (§3.6) | yes |
| A7 | Offline PASS keeps the 5-seed B6 smoke and adds a decisive paired panel against the v10 LIVE bytes (§3.8, §5) | yes |
| A8 | Probes C0–C3 run before any residual weight is written (§5.2) | yes |
| A9 | Optional W3: short supervised fit of the residual to v10's greedy decisions (CPU, no PPO) | separate yes, because it is training |
| A10 | Amendment B map as in §6 | yes |

## 0. Summary

Plan A puts every hard property outside the net: legality, pot math, the premium floor, the size menu, the jam floor, and a fail-safe. The residual can only re-rank the actions those rules allow. With Δ ≡ 0 the hybrid is exactly the teacher, so the floor of this plan is "a legal, premium-safe H1-v7′".

The review keeps the Expert's architecture and changes four things. The premium floor is too narrow as written. The preflop menu cannot express H1-v7's own sizes. The jam floor forbids H1-v7's premium jams, so the teacher has to be redefined. And H1-v7 is about 800 mbb/hand below v10 in the field, so "teacher owns the default, net owns micro-Δ" cannot produce a successor to v10. The net has to own range width too.

Calibrated P(success) for WSP of the residual: about **0.15** to pass a decisive offline panel against v10, and about **0.07** to hold v10's level on TEST. A short supervised fit to v10 (no PPO) roughly doubles both, to **0.30** and **0.17**. Details in §7.

## 1. Sources

Read for this plan. Nothing was run except arithmetic on committed JSON and the v10 weight count.

| Source | Where | Used for |
| --- | --- | --- |
| Seed and findings | `docs/SEED_v8_v11_hybrid.md`, `docs/poker/FINDINGS_v11_superseded.md` | Fork rules, Amendment B leave-offs |
| MAIN v10 soft-watch | `docs/poker/SOFTWATCH_MAINv10_net3_h505000_mbb96.md`, `traces/softwatch_n1021_summary.json` | Premium FAIL, war counters. Figures marked *(computed here)* come from `per_job` in that JSON |
| LIVE v10 bytes | `poker/runscript.js` (read only) | 113,286 parameters, GRU restarts at h = 0 every call, raise map to `maxRaiseTo − 1` |
| Teacher and opponents | `poker/v10/h1v7.py`, `poker/v10/escalators.py`, `poker/v10/poker.py`, `poker/v10/spots.py`, `poker/v10/reward_xform.py`, `poker/baselines/*.js` | Teacher behavior, `spr_of`, engine contract |
| v11 pilot readouts | DIG [#113](https://github.com/jacky-wong9273/agx-cool/pull/113) @ `d38db85f`, REVIEW [#115](https://github.com/jacky-wong9273/agx-cool/pull/115) @ `741f082a`, INTENT §5b [#114](https://github.com/jacky-wong9273/agx-cool/pull/114), RESMOKE [#117](https://github.com/jacky-wong9273/agx-cool/pull/117) | Panels, gate ≠ field, B1–B7 |
| v10 tip artifact | [PR #104](https://github.com/jacky-wong9273/agx-cool/pull/104) body, gates (a)–(d) | Gate (d) on seed 9102, raise sizes |
| Premium root | `docs/poker/CORR_SOFTWATCH_TESTv3_799ebfe6_qqfold.md` | BB QQ fold vs open to 220 |
| H1-v7 live record | `docs/poker/REPORT.md` on `cursor/poker-h1v7-live-tip-079f` @ `dff989f` ([PR #34](https://github.com/jacky-wong9273/agx-cool/pull/34)) | Teacher in the field |
| Retired tip `2cd1a6a3` | `poker/v11/panel_eval.py`, one constant only | `mixed5` pool. No run, checkpoint, or frozen file was read |

## 2. Findings that bind the design

| # | Finding | Number | Source | What it forces |
| --- | --- | --- | --- | --- |
| F1 | Early-best, late-flat | v10 pick stuck at net3 @ 505k in a 19.2M run. v11 A2 gate-clean LCB +578 @ 500k → +585 @ 2M, a move of +7 against SE ≈ 95 | `DIG_v10_foldbot_collapse_19m.md`; DIG #113 §4 | No long train. WSP, plus at most a short supervised fit. "More hands" is not a lever |
| F2 | A premium fold is the ROLLBACK root | 1/6096 QQ+/AK first-action folds at n=1021 (job `04fb40ca`, seat 5; the hand is not identified). TEST v3: BB QQ fold vs open to 220 (`ce35b1b7` hand 111). The v10 JS has no inference-time protect (`runscript.js` has no premium branch; #104 gate (c) was a smoke with 0 folds), although the CORR note asked for one on 2026-10-19 | soft-watch JSON; CORR; `runscript.js` | The floor is code outside the net, and QQ/AK cannot be optional (§3.2) |
| F3 | Fat tail and war are WARN, and they are where v10 earns | huge10/job 16.3, war2/job 28.7, `fat_dom` false. Core (abs10k < 15) mean +139.5 (n=564) against headline +839.5. The top 10% of jobs carry 79% of total mbb. Per-job correlation with mbb: war2 +0.47, abs10k +0.48 *(computed here)* | soft-watch JSON | Report and guard the war counters. Do not minimize them. A rule that shrinks big pots can delete v10's edge |
| F4 | B5 soft size is unsafe on the v10/v11 flags | `--reward-cap-bb` and `--spr-jam-cap-bb` skip premiums. `size_shortfall_loss` hinges only taken postflop raises. A2 explored premium all-in 0.787, sized raise 0.047 | REVIEW #115 lock 3; FINDINGS §3 | No soft size anywhere. Size is a discrete menu in code |
| F5 | B4 scale cut rejected | Scale 200 puts `v10_live` at weight 2.75, uncapped. The floor edit moves escalator draw share 25.8% → 25.1% | REVIEW #115 lock 3 | No PFSP curriculum (Plan A has no PPO). A panel that seats by PFSP weight keeps scale 10,000, power 1 |
| F6 | Gate ≠ field | The v10 tip on gate (d), one rotating seat vs 5×H1-v7, seed 9102: chips −28,866, **−1,202.75** platform mbb/hand. Live it runs **+839.52**. On v11 confirm deals v10 reads h1v7x5 −700, v8x5 −1,555, mixed5 +1,539, esc5x5 +2,713. Adding esc5x5 to the composite moves A2's best LCB from +669.6 to −18.2 without changing the net | #104; DIG #113 §2; REVIEW #115 lock 2 | The 5×H1-v7 smoke is a sanity readout. The decisive offline bar is a paired panel against v10 that includes esc5x5 and mixed5, and the live bar is TEST soft-watch |
| F7 | No committed (d)+war scorer | #117 searched `train/poker-v11` and `main` and found none. huge10 and war2 exist only in soft-watch markdown | RESMOKE #117 | The harness is deliverable 1, and it must reproduce the #104 seed-9102 number before any gate result counts |
| F8 | RESUME into the pilots must refuse | B7 refuses a different `--hands`. #117 WARN: the same `--hands` is not refused and can rewrite `best:`. The pilot runs were removed by the reset | INTENT §5b B7; #117; FINDINGS | Plan A has no resume path. Weights load only from in-tree files named by sha256, and any path under `poker/v11/runs/` is refused |
| F9 | Escalator-PFSP training produced unhealthy jams | On h1v7 deals A2's saved nets take the all-in class on about 8–10% of hands, against v10's 0.0%. A0's saved net is a jam machine: all-in 18.4%, commit/VPIP 100% | DIG #113 §3 | A jam floor in code (SPR ≤ 3) |
| F10 | The teacher is far below v10 in the field | H1-v7 live (agx version 7, 8 matches, 2026-10-15): mean +11.7, median −84.375, VPIP 8.07%, zero preflop calls, fold-to-open 94.8%. v10 live: +839.52 (n=1021, 2026-10-26 to 11-02). Different windows, so this is a rough gap, not a paired one | H1-v7 REPORT @ `dff989f`; soft-watch | The teacher cannot own the strategy (§3.5) |
| F11 | v10's raises are overbets | #104 smoke: 63 raises, `to` 271 to 9,927, pot fraction p50 1.77, mean 5.66, max 40.4. All-in class is about 0% because the raise map reaches `maxRaiseTo − 1` | #104 gate (d); `runscript.js` `raiseTo_`; DIG #113 §3 | A menu capped at pot plus a jam floor removes v10's main raise line. Measure that (probe C1) before authoring anything |

## 3. Review of the Expert locks

The Expert locks are the five items in Jacky's brief. They are split below into the claims they make, so each can be kept or changed on its own.

| Lock (as given) | Call | Deciding number |
| --- | --- | --- |
| L1 Rules own legal mask, pot, SPR, showdown | **Keep** | — |
| L2 Premium floor: never fold AA/KK (+QQ/AK config) preflop vs ≤ open | **Keep, widen** | The failing live metric counts QQ+/AK. The TEST v3 root was QQ. "vs ≤ open" lets AA fold to a 3-bet |
| L3 Menu only {fold, check/call, 1/3, 1/2, pot, jam} ∩ legal; B5 out forever | **Keep menu and B5 out; fix preflop units; probe the pot cap** | Preflop 1/3 clamps to the 200 min-raise. H1-v7's 300 and 3× are not on the menu. v10's raises are p50 1.77× pot |
| L4 Jam floor at SPR ≤ ~3 | **Keep; resolve the teacher conflict** | H1-v7 jams every premium preflop (SPR ≈ 66) and every trips+ postflop |
| L5 Teacher H1-v7 is the default policy | **Change its role** to prior plus fallback | H1-v7 live median −84.375 (n=8), VPIP 8.07%; v10 +839.52 |
| L6 Net is a residual Δ / mix over teacher-legal acts only | **Keep, under one reading** | "Teacher-legal" has to mean legal ∩ menu ∩ floors |
| L7 Net owns bluff / thin-value / check-back mix, raise bucket, seat and multiway micro-Δ | **Keep; add range width; add a mix input** | An argmax cannot produce a frequency |
| L8 Net must not invent illegal acts or continuous sizes, override the floor, or rewrite pot math | **Keep** | All four are structural in §4 |
| L9 ≤ ~10k params, ≤ 32–64 features, no RNN trunk | **Keep** | v10 is 113,286 params, and its GRU restarts at h = 0 on every call |
| L10 Claude may edit weights and init; only a short supervised or light residual train, if any | **Keep; name the supervised target** | — |
| L11 Offline PASS: units, then 240h × rotating seat vs 5×H1-v7 on seeds 9102, 9112, 9122, 9132, 9142 | **Keep as necessary; not sufficient** | v10 reads −1,202.75 there and +839.52 live |
| L12 Amendment B map | **Keep** | §6 |

### 3.1 L1 — keep

- **SPR has one definition.** The jam floor uses `reward_xform.spr_of`: min(hero stack, largest live opponent stack) / pot, where pot includes chips already bet on this street. The trainer, the harness, and the runscript must share that function.
- **Showdown and side pots are the engine's** (`poker/v10/poker.py`). The hybrid never computes a payout.
- **Folding when a check is free is already impossible.** The platform's `legal` holds `fold` only when `toCall > 0` (see `decisionSeq_` in `runscript.js`). No extra rule is needed.

### 3.2 L2 — keep the floor, widen its scope

- **QQ and AK must be on by default.** The soft-watch gate that failed counts QQ+/AK first-action folds (1/6096). The single fold at n=1021 (job `04fb40ca`, seat 5) has not been matched to a hand, so it may be QQ or AK. The TEST v3 catch that started the premium story was QQ in the BB facing an open to 220. An AA/KK-only floor does not provably fix the metric that triggered ROLLBACK.
- **AA and KK on every preflop decision, not only "vs ≤ open".** As written, the lock lets AA fold to a 3-bet or a 4-bet. Stacks reset to 10,000 every hand, so effective depth never exceeds 100bb, and at 100bb there is no spot where folding AA preflop is right. KK folds only against exactly AA, which nobody can know.
- **QQ and AK: never fold the first preflop decision, at any facing level.** That is exactly the soft-watch metric. On a later preflop decision (we opened, were 3-bet, and now face a 4-bet) the net may fold within the menu. The 100bb cap bounds the downside of not folding, and against esc5's 45% jam range a call is clearly right, so the net should rarely fold there anyway. That is a strategy choice, not a floor.
- **No postflop floor.** Agree with the Expert.
- **The floor removes `fold`. It does not force `allin`.** Under the jam floor an unopened premium (SPR ≈ 66) gets a sized raise.
- **Cost.** Premium spots are 0.025 per hand on v10 live *(computed here)*, and v10 folded one of 6,096. Probe C0 measures the floor's EV on v10 itself and should read about zero.

### 3.3 L3 — keep the menu, fix the preflop units, probe the pot cap

- **Keep the discrete menu, and keep B5 out.** With no gradient on a size head, B5 has nothing to act on. "Forever" is fine for B5 as defined, which is a soft size penalty in training.
- **Preflop units are broken as written.** With v10's pot-fraction formula (`to = curbet + f·(pot + toCall)`), unopened UTG gets 1/3 → 183, clamped up to the min-raise 200; 1/2 → 225; pot → 350. Facing a 300 open: 550, 675, 1,050. H1-v7 opens to 300 and 3-bets to 3× (900). Neither is on the menu, so the teacher cannot even be represented.
- **Amendment.** Preflop buckets R_S, R_M, R_L are 2.5×, 3×, and the pot-raise of the last raise-to (unopened: 250, 300, 350; facing an open to 300: 750, 900, 1,050). Postflop buckets stay 1/3, 1/2, and pot. Still six classes.
- **Legality and dedupe.** A bucket is legal when `canRaise` holds and its total, after clamping up to `minRaiseTo`, is below `maxRaiseTo`. A bucket that would reach `maxRaiseTo` is illegal, not converted to a jam. Buckets that clamp to the same total collapse into one.
- **What the cap removes.** With the largest bucket at pot, a non-jam raise gets near the stack only once the pot is already large relative to the stacks. The menu therefore cannot reproduce v10's "raise to `maxRaiseTo − 1`" line at high SPR (F11: p50 1.77× pot, mean 5.66×, max 40.4×). F3 says the big pots are where v10 earns. How much of that is this line is unknown.
- **Probe before authoring.** C1 is v10 LIVE with every raise snapped to the nearest menu bucket and the jam floor applied. If C1 is worse than v10 by more than 1 SE on esc5x5 or mixed5, add a 2×-pot bucket (seven classes) by an INTENT line and re-run as C1′. If C1′ still loses, the menu lock is costing real money, and Jacky should see that number before Plan A goes further.

### 3.4 L4 — keep the jam floor, resolve the conflict with the teacher

- **Keep.** `allin` is in the allowed set only when SPR_eff ≤ 3.0. This is the code answer to F9.
- **Conflict.** H1-v7 returns `allin` for every premium preflop, unopened or facing a raise, because `allin` is legal whenever chips remain. It also jams every trips-or-better hand postflop at any SPR (`h1v7.py`, `jam_ok`). Live, UTG first-in included 9 jams, all QQ+/AK (`LEARN_H1v7_8matches.md` on `cursor/poker-h1v7-learn-d739`). Under the jam floor those actions are not allowed, so the teacher cannot be H1-v7 verbatim.
- **Amendment.** Define H1-v7′ = H1-v7 with the projection in §4.3. H1-v7′ is a different bot from the one that played version 7. It has to be scored on its own (probe C2), not assumed to inherit H1-v7's record.
- **Threshold.** 3.0, as locked. H1-v7's own `short_spr` uses 2.5. C1 reports how often v10 raises big between SPR 2.5 and 3.
- **Wars remain possible by design.** Pot-sized raises still get 100bb in: 3-bet and 4-bet pots fall under SPR 3 within a raise or two. The floor stops high-SPR jams. It does not stop wars, and per F3 it should not.

### 3.5 L5 — change the teacher's role

- **The teacher's record.** H1-v7 live: mean +11.7, median −84.375, VPIP 8.07%, zero preflop calls, fold-to-open 94.8% (8 matches). In code it folds any hand weaker than trips to any postflop bet (`h1v7.py`, the `toCall > 0` branch after `jam_ok`), and it c-bets only heads-up as the preflop raiser, at 1/3 pot. v10 live: +839.52 at VPIP/PFR 24.7/24.3. The windows differ, but the gap is on the order of 800 mbb/hand.
- **What the lock would produce.** If the teacher owns the default and the net owns only micro-Δ, Plan A plays H1-v7′: about break-even in the field and about 800 below v10. That is not a successor.
- **Amendment.** The teacher is the prior and the fallback. Its chosen class gets a logit margin κ = 2 nats. The residual adds Δ_a, clipped to \|Δ_a\| ≤ 4 nats per class. The net can therefore override the teacher in any spot outside the floors, including opening a hand the teacher folds, but only with a confident signal. Δ ≡ 0 still returns H1-v7′ exactly.
- **Range width becomes net-owned.** This is the largest change in the review and the main source of risk in §7.

### 3.6 L6 and L7 — the reading of "teacher-legal", and a mix input

- **"Teacher-legal acts" means (platform legal) ∩ menu ∩ floors.** If it meant "actions the teacher itself would take in this spot", the net could never touch a 92% preflop fold rate and Plan A would collapse to H1-v7′. Reject that reading.
- **Mixing needs a source of randomness.** Plan A acts by argmax, which cannot produce a frequency. Add u = H1-v7's `mix_unit` (FNV-1a over hole cards, pot, and street) as an input feature. It is deterministic and already parity-tested between JS and Python (`test_h1v7.py`). A bluff at frequency θ is one unit, ReLU(k·(θ − u)), feeding a raise class. Replays and JS↔Python parity stay exact. No `Math.random`; the sandbox's support for it is unverified and it is not needed.
- **Seat and multiway micro-Δ:** keep as locked.

### 3.7 L8–L10 — keep, with precisions

- **L8 is structural.** Illegal classes are removed before the argmax. The net has no size output. `fold` is not in the allowed set inside the floor's scope. Features are computed from the view and the net cannot write to them.
- **L9.** 49 features → 64 → 64 → 6, ReLU: **7,750 parameters**. No RNN: v10's GRU restarts from h = 0 on every call and replays only this hand's decisions (`forwardSeq_`), so there is no cross-hand memory to lose. The in-hand history is carried by features (preflop raise count, raises this street, last aggressor). The export is about 80 KB of inline weights against a 4,096 KiB cap.
- **L10.** The one supervised target worth naming is v10 LIVE's greedy decisions, projected onto the allowed set (§4.5, W3). It is a cross-entropy fit on CPU, not PPO. It needs its own yes because it is training.

### 3.8 L11 — necessary, not sufficient

- **Keep the B6 smoke.** 240 hands, the candidate in one seat rotating through all six positions, against 5×H1-v7, on seeds 9102, 9112, 9122, 9132, 9142. Report platform mbb/hand, war counters, PF-fold, VPIP/PFR, and premium folds.
- **It cannot rank candidates.** Five matches are 1,200 hands. The mean per-hand chip SD inside a v10 live job is 2,936 chips *(computed here, `chip_delta_stdev`)*, about 29,400 platform mbb. Over 1,200 hands the unpaired SE is about 850 mbb/hand.
- **It flatters the teacher.** At Δ ≡ 0 the hybrid nearly mirrors its five opponents, so it reads about 0. v10 reads −1,202.75 on seed 9102 (#104) and −700 on v11's h1v7x5. A hybrid can "beat v10" here just by being H1-v7′.
- **Add the decisive bar G2** (§5.4): a paired duplicate panel against the v10 LIVE bytes, at least 3,000 deals per panel, with esc5x5 and mixed5 inside. Then TEST soft-watch before any MAIN discussion.

## 4. Design (locks as amended in §3)

### 4.1 Layers

```
view ─▶ R0  facts from the engine view: legal, pot, toCall, SPR_eff (spr_of), position, history
     ─▶ R1  menu: 6 classes → street totals (§3.3), legality, dedupe
     ─▶ R2  premium floor: drop FOLD (§3.2)
     ─▶ R3  jam floor: drop JAM when SPR_eff > 3.0
     ─▶ allowed set A(view)                         (never empty: check or call is always legal)
     ─▶ R4  teacher H1-v7′ → class k_T ∈ A;  ℓ_T = κ · onehot(k_T),  κ = 2
     ─▶ residual  Δ = clip(net(φ(view)), −4, +4)
     ─▶ a = argmax over A of ℓ_T + Δ               (ties go to k_T)
     ─▶ R5  encode {type, to};  R6 fail-safe: non-finite Δ → k_T;  teacher throws → check if free,
            else call inside the premium scope and fold outside it
```

R6 does not reuse v10's `passive_`. That function returns `fold` whenever a bet is faced, and v10's `act` falls back to it on an empty decision sequence, a non-finite forward, logit, or raise total, and any exception. Each of those is a second premium-fold path in v10.

### 4.2 Who owns what

| Decision | Owner | Can the net change it? |
| --- | --- | --- |
| Which actions are legal, `to` bounds, pot, SPR, payouts | R0 (engine and platform contract) | No |
| Which raise totals exist | R1 menu | No. It picks among them |
| Folding a premium inside the floor's scope | R2 | No |
| Jamming above SPR 3 | R3 | No |
| Default action and fallback | R4 teacher H1-v7′ | Yes, by Δ, within ±4 nats against a 2-nat margin |
| Range width, bucket choice, bluff and thin-value frequency, check-back, call-down, multiway adjustments | Residual | Yes |

### 4.3 Teacher H1-v7′

H1-v7′ runs `h1v7.act` unchanged and maps its output onto A(view):

| H1-v7 output | Spot | H1-v7′ class |
| --- | --- | --- |
| `allin` | SPR_eff ≤ 3 | JAM |
| `allin` | preflop premium unopened, SPR_eff > 3 | R_M (300, H1-v7's own non-jam premium size) |
| `allin` | preflop premium facing a raise, SPR_eff > 3 | R_L (pot-raise); if not legal, R_M; else check/call |
| `allin` | postflop `jam_ok`, SPR_eff > 3 | R_L (pot) |
| `raise` to 300 | preflop open | R_M |
| `raise` to 3× the open (LATE_3BET, blocker mix) | facing one min-open | R_M |
| `bet` of pot/3 | flop c-bet | R_S |
| `fold` | premium inside the floor's scope | check/call |
| `check`, `call`, `fold` | otherwise | the same class |

If the preflop amendment in §3.3 is rejected, 300 has to map to 225 or 350, and H1-v7′ drifts further from H1-v7.

### 4.4 Residual net

Features φ, 49 dimensions, all computed from the view (read-only to the net):

| Group | Features | n |
| --- | --- | ---: |
| Hole cards | high rank / 14, low rank / 14, pair, suited, gap / 12, `pre_` score / 20, premium (QQ+/AK), H1-v7 open band, H1-v7 late-steal or blocker band | 9 |
| Made hand (0 preflop) | category bin {none, pair, two pair, trips, straight or better}, top pair, overpair, flush draw, straight draw, board paired, board three-plus suited | 11 |
| Street | one-hot | 4 |
| Position | one-hot BTN, SB, BB, UTG, HJ, CO | 6 |
| Price | toCall / (pot + toCall), min(SPR_eff, 20) / 20, log2(1 + pot / 100) / 8, faced bet / pot (clipped at 3) | 4 |
| Action context | preflop raise count {0, 1, 2, 3+}, raises this street / 4, we were the last aggressor, live players / 6, players still to act / 5 | 8 |
| Teacher | one-hot of k_T | 6 |
| Mix | u = `mix_unit(view)` | 1 |

Net: 49 → 64 → 64 → 6, ReLU, linear output. Parameters 3,200 + 4,160 + 390 = **7,750**. A pure function of the view: no state between calls.

### 4.5 How WSP writes the residual

- **W0 — identity.** Zero output layer, so Δ ≡ 0 and the hybrid equals H1-v7′. Gate G0 checks that decision for decision.
- **W1 — motif library.** A motif is 1–4 first-layer units that implement a conjunction of thresholds over φ (exact on the binary features), carried through the second layer by a scaled identity block, and written onto one or two output classes. Each motif has a one-page sheet: predicate, target class, Δ, expected trigger rate on the spot corpus, and intended frequency through u. The first list, as targets rather than promises:
  - M1. Widen first-in opens by position (CO, BTN, SB; HJ a little), toward v10's VPIP/PFR of about 24/24.
  - M2. Flat-call a single min-open from the BB and BTN with pairs and suited broadways. H1-v7 never calls preflop.
  - M3. C-bet bucket by texture: R_S on dry boards, R_M on wet; multiway only with strong made hands.
  - M4. Call down with top pair or better facing ≤ 1/2 pot on the flop and turn. H1-v7 folds there.
  - M5. Thin value on the river in position with top pair and a good kicker when checked to (R_S).
  - M6. Check back in position, multiway, with a weak made hand (the spot `spots.checkback_spot` already defines).
  - M7. 3-bet bluffs with blockers at frequency θ through u. H1-v7's 21% blocker mix is the reference.
  - M8. Multiway shrink: with three or more live players, negative Δ on bluff lines.
  - M9. Escalator lines: call a 4-bet jam with QQ+/AK on a later decision. Anything that only works because the panel's escalators are known code is marked panel-specific, and it must also hold on fresh seeds and cost nothing elsewhere.
- **W2 — ablation loop.** One motif at a time on the development seeds of the decisive panel. Keep it if paired Δ ≥ 0 and no panel worsens by more than 1 SE. Confirm on a fresh seed set that no motif was authored against.
- **W3 — optional supervised fit (separate yes).** Build a spot corpus by seating v10 in the harness panels. Label each spot with v10's greedy action projected onto A(view): premium folds become check/call, near-jams snap to R_L, jams above SPR 3 become R_L. Fit Δ by cross-entropy on CPU (minutes for 7,750 parameters). Keep the W1 motifs that passed W2 as frozen units. Report agreement with v10 per street. This is imitation, not PPO: no rollout reward enters the loss.

### 4.6 What the net must not do, and how that is enforced

| Must not | Enforced by | Unit gate |
| --- | --- | --- |
| Emit an illegal action | Argmax runs over A(view) only | U1 |
| Emit a size outside the menu | The net has no size output; R1 maps classes to totals | U3 |
| Fold a premium inside the floor's scope | `fold` is not in A(view) there | U2 |
| Jam above SPR 3 | `allin` is not in A(view) there | U4 |
| Rewrite pot math | Features are computed by R0 and are read-only | U6 |
| Load an old pilot | The loader accepts only in-tree files listed by sha256 and refuses `poker/v11/runs/` | U9 |

## 5. Offline PASS before any tip

### 5.1 H0 — harness (shared with Plan B; no net yet)

- **Engine:** `poker/v10/poker.py` (6-max, blinds 50/100, 10,000 reset every hand).
- **Opponents, by exact bytes:**
  - v10 LIVE: `poker/runscript.js`, sha256 checked at start, run through a node bridge. No `.pt` rebuild; the retired `frozen/v10_live_*.pt` is gone and is not needed.
  - H1-v7: `poker/v10/h1v7.py` (node parity in `test_h1v7.py`), or the JS at `f8cb1d2` (sha256 `72dbc29446d3…`).
  - v8 MAIN: `poker/runscript.js` at `f534f58` (sha256 `98f0bbd2c6d1…`).
  - v9 MAIN: `poker/runscript.js` at `main` `4157cfe` (sha256 `c85b255a1ced…`).
  - esc3, esc4, esc5: `poker/v10/escalators.py`.
  - The three official baselines in `poker/baselines/`.
- **Scorer:** platform mbb/hand; premium first-action folds (QQ+/AK); VPIP/PFR; PF-fold (share of first preflop decisions that fold); and the war counters huge10, abs5k, war2, and allin_our per job. The soft-watch tool that defines the war counters is not in git (its data sat under `/workspace/learn_draft/main_v10_9fb1/` on the Expert's box). H0 must use those definitions. **UNVERIFIED** until it does.
- **Duplicate panel:** port of the retired `poker/v11/panel_eval.py` code only (paired deals, SEs in quadrature, per-panel premium folds). No pilot run, checkpoint, or frozen file is imported.
- **Calibration, before any result counts:** v10 LIVE in one rotating seat against 5×H1-v7, 240 hands, seed 9102 reproduces #104 (chips −28,866, −1,202.75), or the mismatch is explained (deck derivation, seat order). v10 against itself on v10x5 reads 0.0 paired, as in v11's `reference_confirm`.
- **CLI:** one command that takes a policy file and prints the B6 table and the panel table. This is the (d)+war scorer #117 found missing.

### 5.2 Probes (no residual weights yet)

| Probe | Policy | Question it answers |
| --- | --- | --- |
| C0 | v10 LIVE plus the §3.2 premium floor | Is the floor free? Expected paired ≈ 0 |
| C1 | v10 LIVE snapped to the menu, with the jam floor | What do the menu and jam locks cost v10's own play? (§3.3) |
| C2 | H1-v7′ alone (Δ ≡ 0) | Where does Plan A start? |
| C3 | H1-v7 unprojected | What does the projection cost the teacher? |

Each probe reports paired mbb/hand against v10 per panel, plus the war counters. C1 is roughly the ceiling of a perfect distillation under these locks. C2 is the floor.

### 5.3 Unit gates

| Gate | Check |
| --- | --- |
| U1 mask | 10⁶ random legal views plus the 718-view export `--check` set: 0 illegal returns. Raise and bet `to` inside `[minRaiseTo, maxRaiseTo − 1]` |
| U2 premium | Exhaustive grid: AA, KK, QQ (6 combos each) and AK (16) × 6 positions × facing {unopened, open 200 / 300 / 500, 3-bet, 4-bet, jam} × {first decision, after our open}. 0 folds in the floor's scope. Includes the replayed TEST v3 spot (BB QQ vs 220) and every premium spot in the corpus |
| U3 menu | Every emitted total equals a mapped bucket for that view. No other total is ever emitted |
| U4 jam floor | No `allin` at SPR_eff > 3 on fuzz and corpus views |
| U5 budget | ≤ 10,000 parameters, ≤ 64 features, `act` is a pure function of the view |
| U6 identity | The Δ ≡ 0 build equals H1-v7′ on the corpus |
| U7 parity | Python reference against the exported JS: logit max-abs < 1e-5, 0 action mismatches |
| U8 export | ≤ 4,096 KiB, `act` mean ≤ 20 ms and worst ≤ 50 ms (the `cont_export.py` gates). No `Math.random`, no clock |
| U9 loader | Any weight path under `poker/v11/runs/`, or without a committed sha256, exits 1. There is no resume flag |

### 5.4 Match gates

- **G0 identity:** U6 on a 10⁵-view corpus, JS and Python.
- **G1 B6 smoke:** seeds 9102, 9112, 9122, 9132, 9142; 240 hands; the candidate in one rotating seat against 5×H1-v7. PASS needs all of:
  - illegal 0 and premium folds 0;
  - VPIP and PFR inside v10's live per-job band, 15.8–34.2%;
  - PF-fold below 85% (v10's late foldbot sat at 94–98%);
  - mean platform mbb/hand, paired against C2 on the same deals, ≥ −1 SE, so the residual does not lose the mirror.
  
  Print v10 on the same seeds beside it.
- **G2 decisive panel:** duplicate deals, at least 3,000 per panel (v11's composite SE was about 95 at that size, DIG #113), paired against v10 LIVE in the same seat. Panels:
  - h1v7x5, v8x5, v9x5, v10x5, esc5x5;
  - mixed5 (pool h1v7, esc3, esc4, esc5, v8, v9);
  - base5 (the three official baselines).
  
  PASS needs all of:
  - equal-weight composite LCB90 > 0;
  - no panel below −2 SE;
  - esc5x5 ≥ −1 SE, so v10's war profit is kept;
  - `fat_dom` false, meaning the core-job mean is positive.
  
  Author on development seeds only. A fresh seed set decides.
- **G3 artifact:** U7 and U8 on the final weights, with sha256 recorded.

### 5.5 What happens on FAIL or PASS

FAIL at any gate means no tip. PASS leads to a draft tip-artifact PR, then AD HARD-BLOCK, an Expert re-smoke, and Jacky's tip-go, for TEST only. The TEST soft-watch bar is: premium folds 0/N, and the mean no more than 1 SE below the same-window MAIN mean. At n=100 that SE is about 260 mbb/hand (per-job SD 2,607), which catches only a large regression. Seeing ±130 takes about n=400. MAIN v10 stays untouched until a separate Jacky flip.

## 6. Amendment B map

| Item | In Plan A | Why |
| --- | --- | --- |
| B1 split premium gate | Superseded | Folds are impossible inside the floor's scope. G1 and G2 still count premium folds on every panel, and every count must be 0 |
| B2 esc5x5 as an equal composite panel | Kept in G2 | F6 |
| B3 keep v10x5 | Kept in G2 | REVIEW #115 lock 2 |
| B4 escalator floor 0.20, power 1, scale 10,000 | Kept only for panel seating | There is no PFSP training. If mixed5 seats by PFSP weight, it uses these values and no scale cut (F5) |
| B5 soft size / SPR | Out | The menu and jam floor are code. No size head exists |
| B6 tip = multi-seed (d) + war; seeds frozen | Kept | G1 uses 9102, 9112, 9122, 9132, 9142. G2 is added because of F6 |
| B7 no resume | Kept | No resume path exists, the pilot outputs are gone, and U9 refuses old paths |

## 7. Calibrated P(success): WSP of the residual under Plan A

Two columns. **Pure WSP** means Claude writes the weights and init (W0–W2). **With W3** adds the supervised fit to v10, which is still not PPO.

| Tier | Meaning | Pure WSP | With W3 |
| --- | --- | ---: | ---: |
| S0 | U1–U9 and G0 pass | **0.95** (0.90–0.98) | 0.95 |
| — | Each motif does what its sheet says (truth tables in JS and Python) | 0.90 | 0.90 |
| S1 | G1 B6 smoke PASS | **0.70** (0.55–0.80) | 0.70 (0.55–0.80) |
| S2 | G2 decisive panel PASS on fresh seeds | **0.15** (0.08–0.25) | **0.30** (0.18–0.42) |
| S3 | TEST n ≥ 100: premium 0/N and mean within 1 SE of the same-window MAIN v10, or above | **0.07** (0.03–0.12) | **0.17** (0.10–0.25) |
| S-safe | No premium-floor breach live | ≥ 0.99 | ≥ 0.99 |

**Assumptions.**

- H0 calibrates (the #104 seed-9102 number is reproduced). If it does not, every offline number here is suspect.
- C0 reads about 0, and C1 is within 1 SE of v10 on esc5x5 and mixed5. "What would move the estimate" covers the other cases.
- G2's composite SE stays near 100 at 3,000 deals per panel.
- No PPO, and no GPU. W3 runs only after its own yes.

**Why these numbers.**

- **The technique is not the bottleneck.** Most features are binary or easy to threshold, and a conjunction compiles into one ReLU exactly. S0 and the motif row are high.
- **The bottleneck is the gap from H1-v7′ to v10 in the field (F10), and authoring blind to that field.** Base rates on this platform: hand-written bots H1-v2 +258 (one gate match) and +25 pooled over three, H1-v7 +11.7 (8 matches), T30 −363.5. Trained nets: v9 −52.7 in the TEST v3 era, v10 +839.5 (n=1021). No hand-written bot here has come within 500 of v10.
- **This is worse than the tank Plan A.** There the host is the live tip (v7), so the floor is parity. Here the host is roughly 800 below the live tip, so the residual has to supply most of the strategy, not just an edge.
- **The panels are easier than the field.** The panel opponents are known code (esc5 never calls a 4-bet and checks or folds every postflop street), so authored motifs can exploit them. That is why S2 is well above S3: the transfer from G2 to TEST is about 0.45 for pure WSP.
- **W3 roughly doubles S2 and S3** because its labels come from a policy that already earns in the field. It is capped by fidelity: a 7.75k MLP on 49 features imitating a 113k GRU on 120 features. A guess, unmeasured, is 85–92% decision agreement, and the misses concentrate in rare multi-street lines, which may be where v10's big pots are. The menu and jam projection also remove v10's overbets (F11), which C1 measures.
- **S1 is about 0.7.** G1 needs VPIP/PFR inside the band, which H1-v7′ alone (about 8%) fails, so M1 and M2 have to work without losing the mirror. Stealing against H1-v7's 94.8% fold-to-open should pay, but H1-v7′ still raises big with premiums and punishes loose calls.

**Failure modes, roughly by weight.**

1. **The teacher gap does not close** (about 40% of failures). The motifs widen ranges but lose the extra hands postflop, or they cannot recover enough of v10's edge.
2. **The menu and jam floor cost the edge** (about 20%). v10's overbet line was the money. C1 says so early.
3. **Panel-to-field transfer** (about 20%). Motifs tuned against known-code bots do not carry to live opponents.
4. **Harness definitions and calibration** (about 10%). The war counters cannot be matched to the soft-watch tool, or #104 cannot be reproduced.
5. **Motif interaction** (about 10%). Units overlap, margins erode, and an edit that wins alone loses in combination.

**What would move the estimate.**

- C1 within 1 SE of v10 on esc5x5 and mixed5: S2 with W3 rises toward 0.4.
- C1 loses by more than 1 SE and C1′ (with a 2×-pot bucket) does not recover it: S2 roughly halves in both columns. The menu lock is then the binding constraint and a Jacky call.
- C2 within 500 of v10 on the composite: pure-WSP S2 rises toward 0.25.
- W3 agreement ≥ 95% preflop and ≥ 85% postflop: S2 with W3 rises toward 0.4.

## 8. Falsifiers

- **G0 fails:** a projection or argmax bug. Stop and fix before any motif.
- **C0 is not about 0** (\|paired\| > 1 SE): a harness bug or a floor-scope bug. Stop.
- **A motif wins on development seeds and loses by more than 1 SE on fresh seeds:** revert it (forking paths).
- **Three motifs in a row fail to move the G2 composite by +1 SE:** stop pure WSP and ask for W3.
- **W3 agreement below 80% preflop:** the feature set cannot represent v10's ranges. Revisit φ before more authoring.

## 9. Not in this plan

No harness code, no probes run, no weights, no train, no tip, no runscript edit, and no MAIN flip. No PPO and no GPU. C0 is an offline control only. It is not a candidate in this plan.
