# DESIGN — poker-v10 revised paradigm (RNN trunk + constant fold)

**Status:** LOCKED (Jacky 2026-10-21, Asia/Hong_Kong). Expert design for AD.  
**Audience:** Poker Game Expert → AD → PA land.  
**Gates:** **No tip. No push from this note. MAIN v9 held** until AD HARD-BLOCK + Expert re-smoke.  
**Supersedes (train signal):** heat_fold_bias / heat anneal as primary anti-war tool (PR #91 Term B intent).  
**Keeps:** `fold_dist_abort` as optional safety net (PR #91 Term A).  
**Context digs:** `/workspace/learn_draft/REVIEW_v10_reward_walk.md`, `DIG_v10_foldbot_collapse_19m.md`, `INTENT_v10_foldbot_retrain_cuts.md`, `RESMOKE_PR91_foldbot_retrain_cuts.md`.

---

## 1. Intent

PR #91 (anneal heat residual 0.03, raise explore floors, `fold_dist_abort`) correctly **fail-closed** a foldbot, but did not change the **local GAE geometry** that made fold safest: mild fold EV + heat soft-pressure toward fold/call + heavy ±80bb/±40bb clamp on non-QQ+ continues + jam-or-fold escalators.

Jacky’s locked redesign (2026-10-21):

1. **Change the credit assignment + action step rewards**, not only anneal a fold nudge.
2. Give the policy a **single recurrent trunk over the decision sequence** so multi-street / multi-raise context is state, not a deep chess-style multi-net stack.
3. Treat heat as **dropped** from the primary anti-war path (cleaner train state). Anti-war now comes from honest (or softly capped) chip EV + fold/check shaping, with abort as brake.
4. Tip/export must still be a single AGX `act(view)` JS artifact that **runs the same RNN** within platform limits.

**Non-goals this DESIGN:** tip MAIN, change runscript, invent magnitudes AD must still set, counterfactual “what-if I had folded” labels, deep multi-net / value-search chess stacks.

---

## 2. Architecture

### 2.1 Trunk (locked shape)

| Piece | Spec |
| --- | --- |
| **Recurrence** | **Single-layer** recurrent trunk over the **per-hand decision sequence** (one step = one legal act for our seat). |
| **Cell** | **GRU preferred** (Expert). LSTM allowed if AD shows JS export / speed parity. Not a stack of nets. |
| **Input** | Existing continuous-v1 **120-d** observation features per decision (feat-bump **0** unless a later Jacky lock says otherwise). |
| **Hidden** | Carry `h_t` across decisions **within the hand**; reset at hand boundary. No cross-hand hidden on tip path unless a later lock allows it (default **reset each hand**). |
| **Activation** | **GELU** on any feed-forward pre/post RNN projection (Jacky earlier ask). Replace ReLU in current `PokerNet` trunk. |
| **Heads** | Unchanged semantics: **4-way** class (fold / check-call / raise / allin) + continuous size `(μ, logσ)` + value `V`. |
| **Not this cut** | Deep multi-net chess stack, MCTS, opponent modeling nets, match-standing features (platform forbids). |

### 2.2 Train forward

```
for each learnable seat-hand:
  h = 0
  for decision t = 0 .. T-1:
    x_t = feats(obs_t)          # 120-d
    h, z_t = RNN(x_t, h)        # single layer GRU/LSTM
    logits, size, V_t = heads(GELU_proj(z_t))
    sample / store logπ, V, mask, action
  # rewards assembled per §3; GAE over t with γ=1, λ~0.95 (existing)
```

### 2.3 Tip / export constraint (HARD)

- Export must emit **one** AGX tip file that **executes the RNN in JS** (weights inlined), greedy argmax class + `z=μ` size — same contract as today’s `cont_export.py`, but with GRU/LSTM step + GELU.
- Must stay inside **AGX act limits** (size, CPU, no Node-only APIs). AD must prove: smoke `act(view)` on legal spots, zero-fault legal mask, no NaN → passive fallback retained.
- **No tip** until that export path is HARD-BLOCK tested + Expert re-smoke. MAIN v9 held.

### 2.4 Param / schema note

- Checkpoint format will change (RNN weights + GELU). Old MLP `.pt` are **not** load-compatible — document explicitly in README when implemented.
- Obs schema stays continuous-v1 **120-d** unless Jacky later locks a feat bump (default **0**).

---

## 3. Reward terms (table)

All terms below are **train / GAE only** unless noted. True / logged `roll_mbb` stays **raw** chip delta (honesty). No counterfactual what-if fold.

| # | Event | Sign / shape | Where applied | Notes |
| --- | --- | --- | --- | --- |
| **R1** | **Fold** (normal) | **Small constant negative** in **GAE units** (after `/ --reward-scale`) | At the fold decision step | Magnitude **TBD with AD** (§6). Must be **overridable** by check bonus (R3) and by raise/call raw EV (R4). Must **NOT** collapse to foldbot (i.e. fold must not dominate every open line). |
| **R2** | **Free-check fold** | **Large negative** if `action=fold` when **check is available** (`toCall=0` / legal includes check) | At that fold step | Strictly larger magnitude than R1. Punishes giving up a free option. |
| **R3** | **Check** | **Slight positive** constant (GAE units) | At check step | Encourages check-back / free options without replacing EV. |
| **R4** | **Raise / reraise / call** | **Raw chip Δ** attributed **from that decision forward** via proper GAE (γ=1 default) | Terminal chip mass flows back through advantages; **no sunk-cost dump** of the full hand onto early nodes beyond GAE | Do not assign full hand Δ only to t=0. Existing GAE(λ) is the attribution. |
| **R5** | **Clamp** | Prefer **raw chips**; heavy ±80bb (and deep ±40bb) is **not** primary. Soft/optional clamp only if AD needs stability | `train_chip_delta` path | Exact soft clamp **TBD with AD** (§6). QQ+ premium skip of hard clamp may become moot if hard clamp is off. |
| **R6** | **Heat fold bias** | **Dropped** as primary anti-war tool | Remove / default-off `heat_fold_loss` path | Cleaner state. Do not reintroduce residual 0.03 as the main war fix. |
| **R7** | **fold_dist_abort** | **Keep** as safety net | Train loop gate | Same spirit as PR #91 Term A (optional note: thresholds may stay; not a substitute for R1–R5). |
| **R8** | **Logged mbb** | Always **raw** | `roll_mbb`, PFSP, greedy, tip honesty | Never mutate with R1–R3 constants. |

**Ordering / override intent (locked):**

```
|R2| >> |R1|     # free-check fold much worse than ordinary fold
R3 small +     # check slightly good
R4 raw EV      # must be able to beat R1 when continuing is +EV
```

If a policy can always take R1 and beat every R4 line under the chosen magnitudes, **magnitudes are wrong** — that is an AD unit-test fail, not “train longer.”

---

## 4. Train vs tip

| Concern | Train | Tip / export |
| --- | --- | --- |
| Trunk | Single-layer GRU (pref) / LSTM, GELU | **Same** RNN+GELU math in JS |
| Hidden state | Carry within hand; reset each hand | Carry within hand across `act` calls **if** AGX session allows; else recompute from hand action history each `act` (AD chooses; must match train semantics) |
| Rewards R1–R5 | On | **Off** (greedy act only) |
| Heat bias | Off (dropped) | N/A |
| Explore (T/ε/ent) | Schedule (PR #91 floors may stay until AD retunes) | Greedy T=1, ε=0 |
| `fold_dist_abort` | On (safety) | N/A — abort never tips |
| feat schema | 120-d continuous-v1 | Same |
| MAIN | Untouched | **v9 held**; no tip until HARD-BLOCK + Expert re-smoke |

**Recompute-vs-carry:** If tip cannot persist `h` across platform `act` calls, export must rebuild the decision sequence from `view.actions` / street history and replay the RNN from `h=0` each call so greedy matches train. Document the chosen path in implementation README.

---

## 5. Risks

| Risk | Why | Mitigation |
| --- | --- | --- |
| **Foldbot replay** | R1 too large vs R4, or R3 too weak | Magnitude gates in §6 + unit tests §7; keep `fold_dist_abort` |
| **War / spew replay** | Dropping heat + softening clamp restores light continues under `pf_raise_n≥2` | Monitor war/stack-off counters; soft clamp TBD; escalator policy may need separate later cut (out of scope unless Jacky locks) |
| **JS / AGX limit blow** | GRU+GELU+weights exceed tip CPU/size | Cap hidden size; prefer GRU; smoke export early; fail HARD-BLOCK if over limit |
| **Train/tip hidden mismatch** | Carry in train, recompute wrong in tip | Single documented replay path; parity unit test on synthetic hand |
| **Sunk-cost mis-credit** | Bugs dumping full Δ on early raise | GAE-only attribution tests (§7) |
| **GELU export drift** | Approx GELU in JS ≠ torch | Use a fixed JS GELU; numeric parity test vs torch on random vectors |
| **Checkpoint break** | Old MLP ckpts unloadable | Explicit migrate note; no silent load |

---

## 6. AD open magnitudes (must lock before full train)

Expert locks **signs and relative order**; AD proposes numbers, Expert ACK before 20M.

| Knob | Locked property | Open (AD proposes) |
| --- | --- | --- |
| `fold_penalty` (R1) | Small **negative** constant in GAE units; overridable by R3 and R4 | Exact value (e.g. order −0.01 … −0.1 after scale — **AD picks + justifies**) |
| `free_check_fold_penalty` (R2) | **Large** negative; `\|R2\| >> \|R1\|` | Exact value + ratio vs R1 |
| `check_bonus` (R3) | Slight **positive**; must not dominate real EV | Exact value; `\|R3\| < \|R1\|` suggested |
| `reward_scale` | Keep unless AD needs retune | Default 1000 today |
| Soft clamp | Prefer raw; soft only if needed | Cap bb or none; if soft, schedule? |
| Heat | **Off** | Confirm default `--heat-fold-bias 0` / code path removed |
| RNN | Single layer; GRU pref | `hidden` size, GRU vs LSTM final pick under AGX budget |
| GELU | On trunk projections | Exact placement (pre-RNN, post-RNN, both) |
| Explore floors | May keep PR #91 `ent1=0.008`, `eps1=0.05`, `temp1=1.0` | Retune only with Expert ACK |
| `fold_dist_abort` | Keep safety net | Keep 5M / 0.85 / K=3 unless AD+Expert retune |

**Acceptance inequality (conceptual):** for a constructed +EV raise line, advantage(raise) > advantage(fold) under R1; for `toCall=0`, advantage(check) > advantage(fold) under R2+R3.

---

## 7. Unit-test scenarios

Semantics HARD-BLOCK: sign + trigger + **opposite**. Magnitude-only log print ≠ PASS.

### 7.1 Reward shaping

1. **Ordinary fold:** legal fold with `toCall>0` → step reward includes R1 (<0); no R2.
2. **Free-check fold:** `toCall=0`, check legal, action fold → R2 applied; `|reward| > |R1|` on comparable ordinary fold.
3. **Check:** action check → R3 > 0; opposite: fold on same spot must be worse than check.
4. **Override:** synthetic terminal +EV after raise such that GAE advantage(raise) > advantage(fold) with R1 on — if fail, magnitudes FAIL.
5. **No CF fold:** codebase has **no** counterfactual fold labeler / what-if fold reward path.
6. **Raw log:** `roll_mbb` equals raw delta/10 even when R1–R3 fire.

### 7.2 Attribution / GAE

7. **Forward credit:** two-decision hand; only second decision “causes” chip change in a toy MDP → first-step advantage uses GAE backup, not full Δ dumped solely on t=0 beyond γ/λ math.
8. **γ=1 hand episode:** V_T=0; terminal chip (post-clamp-or-raw per R5) lands on last step then backs up.

### 7.3 Architecture / export

9. **GRU (or LSTM) single layer:** model graph has exactly one recurrent layer over decisions; no multi-net stack module.
10. **GELU:** trunk uses GELU; ReLU-only trunk = FAIL this DESIGN.
11. **Hand reset:** `h` cleared between hands in train.
12. **JS GELU parity:** torch GELU vs JS GELU max abs err below bound on fixed vectors.
13. **JS RNN step parity:** one-step and multi-step hidden match torch within bound on fixed weights/inputs.
14. **Legal mask:** illegal class probs exactly 0 after mask (existing guarantee).
15. **Export smoke:** exported `act(view)` returns legal action on fixture spots; NaN → passive.

### 7.4 Safety net

16. **fold_dist_abort:** same spirit as PR #91 — e.g. hands≥5M and dist[f]≥0.85 × K=3 → `stop_reason=fold_dist_abort`, tippable=False, no export from aborted live. Opposite: healthy dist continues.
17. **Heat off:** default train does **not** add `heat_fold_loss` (or bias=0 no-ops with test that path is disabled).

---

## 8. Migration from PR #91 heat cuts

PR #91 land: `train/poker-v10` @ `5cc38749` (Terms A/B/C). This DESIGN **migrates** as follows:

| PR #91 piece | v10-rnn-constant-fold |
| --- | --- |
| **Term A** `fold_dist_abort` | **Keep** as safety net (§3 R7, §7.4) |
| **Term B** `heat_fold_bias` anneal `0.15→0.03` | **Drop as primary anti-war**; default heat **off**. Delete or gate `heat_fold_loss` so it is not the war tool. DESIGN lines that center heat anneal are superseded for this paradigm. |
| **Term C** explore floors `ent1=0.008`, `eps1=0.05`, `temp1=1.0` | **May keep** until AD+Expert retune; not the main fix |
| **Clamp ±80 / deep ±40** | Demote: prefer **raw**; soft-only TBD (§3 R5, §6) |
| **MLP ReLU trunk** | Replace with **single-layer GRU(+GELU)** (§2) |
| **Export MLP ReLU JS** | Replace with **RNN+GELU JS** within AGX limits (§2.3, §4) |
| **Tip / MAIN** | Still **no tip**; MAIN **v9 held** until AD HARD-BLOCK + Expert re-smoke |
| **Intent file** | `INTENT_v10_foldbot_retrain_cuts.md` remains historical for PR #91; **this file** is the locked revised paradigm |

**Land path (when Jacky GO):** AD implements on poker-v10 tree → unit tests §7 green → HARD-BLOCK checklist → Expert re-smoke → PA land. **AD never tips.** Expert never tips from aborted / ungated latest.

---

## 9. Standing gates (unchanged)

- Tip HARD-BLOCK (a)(b)(c)(d) + fold/aggression/premium/calldown+checkback sanity still apply before any TEST tip.
- Legal PASS: 0 faults / 0 auto.
- feat-bump default 0; true mbb always raw.
- **No tip from this DESIGN alone.**

---

## 10. Sources

| Source | Path |
| --- | --- |
| Jacky locks | 2026-10-21 (this file) |
| Reward walk | `/workspace/learn_draft/REVIEW_v10_reward_walk.md` |
| Foldbot dig | `/workspace/learn_draft/DIG_v10_foldbot_collapse_19m.md` |
| PR #91 INTENT | `/workspace/learn_draft/INTENT_v10_foldbot_retrain_cuts.md` |
| PR #91 re-smoke | `/workspace/learn_draft/RESMOKE_PR91_foldbot_retrain_cuts.md` |
| Prior anti-war DESIGN | `/workspace/learn_draft/DESIGN_v10_anti_allin_war.md` |
| Landed v10 tree (reference) | `/workspace/pr91_landed/poker/v10/` (`model.py` ReLU MLP, `cont_export.py` JS ReLU, `reward_xform.py` clamp, `gae.py` heat) |

*Draft locked for AD handoff. No tip. MAIN v9 held.*
