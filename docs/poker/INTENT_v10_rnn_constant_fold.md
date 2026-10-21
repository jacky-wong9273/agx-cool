# INTENT — poker-v10 RNN trunk + constant fold (provisional magnitudes)

**Status:** LOCKED (Expert ACK + Jacky GO 2026-10-21 Asia/Hong_Kong).  
**Source DESIGN:** `/workspace/learn_draft/DESIGN_v10_rnn_constant_fold.md` (Jacky locked).  
**Base tree:** `train/poker-v10` @ `5cc38749` (PR #91).  
**Gates:** **No tip. No push until HARD-BLOCK §7 + Expert re-smoke. MAIN v9 held. AD never tips.**

---

## 0. Why / what

**Why.** PR #91 fail-closed foldbot via heat anneal + explore floors + `fold_dist_abort`, but local GAE still made fold safest (mild fold EV + heat nudge + heavy clamp on continues). Jacky 2026-10-21: change credit assignment + give a single recurrent trunk; drop heat as primary anti-war.

**What.** Replace MLP ReLU trunk with **single-layer GRU + GELU**; reshape step rewards **R1–R3** + **raw chip GAE (R4)** with **clamp off (R5)**; keep **fold_dist_abort**; tip/export must run **same RNN+GELU in JS** within AGX limits.

---

## 1. Architecture (locked + AD pick)

| Term | Spec |
| --- | --- |
| **A1** | Single-layer **GRU** over per-hand decision sequence (one step = one legal act). LSTM only if JS/speed forces it — default **GRU**. |
| **A2** | Input **120-d** continuous-v1; **feat-bump 0**. |
| **A3** | Hidden **`H = 128`** (provisional). Reset `h` each hand. No cross-hand tip state. |
| **A4** | **GELU** on feed-forward around RNN: `GRU(120→H)` then `Linear(H→H) → GELU → heads` (pi 4 / size 2 / V 1). No ReLU trunk. |
| **A5** | Tip path default: **recompute** — each `act(view)` rebuilds decision sequence from hand history, `h=0`, replay RNN so train/tip match without platform-persisted state. Carry only if later proven + documented. |
| **A6** | Checkpoint incompatible with old MLP `.pt` — README migrate note required. |

**Justify H=128:** current MLP `hidden=256` ≈98.5k params / export ~982 KiB vs 4096 KiB cap. GRU@128 keeps tip headroom and CPU; raise to 192/256 only if capacity FAIL after smoke — needs Expert ACK.

---

## 2. Reward magnitudes (provisional — Expert ACK required)

Units = **GAE after `/ reward_scale`**. Keep **`--reward-scale 1000`** (1 bb = 100 chips → **0.1 GAE**).

| ID | Knob | Provisional | Locked property |
| --- | --- | --- | --- |
| **R1** | `fold_penalty` | **−0.02** | Small const neg on ordinary fold (`toCall>0`). ≈0.2 bb. Overridable by R3/R4. |
| **R2** | `free_check_fold_penalty` | **−0.20** | Free-check fold (`toCall=0` ∧ check legal). **\|R2\| = 10×\|R1\|**. |
| **R3** | `check_bonus` | **+0.01** | Slight pos on check. **\|R3\| = 0.5×\|R1\|**. |
| **R4** | raise/call credit | **raw chip Δ via GAE** (γ=1, λ≈0.95 existing) | No sunk-cost dump beyond GAE math. |
| **R5** | clamp | **OFF** (`reward-cap-bb 0` / no spr-jam cap for GAE) | Prefer raw; soft clamp only later if war returns (would need Expert ACK). |
| **R6** | heat | **OFF** | `--heat-fold-bias` path default 0 / `heat_fold_loss` not applied. Supersedes PR #91 Term B as primary. |
| **R7** | `fold_dist_abort` | **Keep** 5M / dist[f]≥0.85 / K=3 | Safety net only. |
| **R8** | `roll_mbb` | **Always raw** | Never mutate with R1–R3. |

**Acceptance inequalities (HARD-BLOCK):**

1. Synthetic +EV raise line → `adv(raise) > adv(fold)` with R1 on.  
2. `toCall=0` → `adv(check) > adv(fold)` under R2+R3.  
3. If (1) or (2) fail → **magnitudes FAIL**, not “train longer.”

**Explore floors (carry PR #91 Term C until retune):** `ent1=0.008`, `eps1=0.05`, `temp1=1.0`.

---

## 3. HARD-BLOCK unit tests (must green)

Mirror DESIGN §7 — sign + trigger + opposite; magnitude print ≠ PASS.

**Reward:** ordinary fold gets R1 only; free-check fold gets R2 with \|rew\| > \|R1\|; check gets R3>0 and beats fold on same spot; override +EV raise; no CF fold path; `roll_mbb` raw.

**GAE:** two-step toy — no full-Δ dump on t=0 beyond γ/λ; γ=1 terminal backup.

**Arch/export:** exactly one recurrent layer; GELU present / ReLU-only FAIL; hand reset; JS GELU parity; JS RNN 1-step + multi-step parity vs torch; legal mask; export `act` smoke + NaN→passive.

**Safety:** `fold_dist_abort` spirit; heat path off by default.

**Tip gates before any TEST tip (unchanged):** (a)(b)(c)(d) + dig §5 sanity. MAIN v9 held.

---

## 4. Land path (after Jacky GO)

1. Expert ACK this INTENT (magnitudes + H + clamp-off + recompute tip).  
2. Jacky GO → AD cloud impl on `train/poker-v10` tree.  
3. §3 tests green → AD HARD-BLOCK PASS.  
4. Expert re-smoke.  
5. PA land. **AD never tips.**

---

## 5. Open only if Expert rejects provisional

- R1/R2/R3 scale (keep \|R2\|≫\|R1\| and \|R3\|<\|R1\|).  
- Soft clamp bb if raw GAE unstable.  
- H≠128 or LSTM instead of GRU under AGX smoke.

*No tip from this INTENT. MAIN v9 held.*

---

## 6. Jacky HARD constraint (2026-10-21 ~15:47 HKT)

Tip/export must fit AGX Cool **production** size/CPU budget (**not** train). HARD-BLOCK PASS requires measured proof that exported JS (GRU+GELU + hand-history recompute) is under the platform production limit. If oversize or too slow, **shrink H** (or other tip-side knobs) until it fits — **do not ship an oversize tip**. MAIN v9 held.
