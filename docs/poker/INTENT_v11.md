# INTENT — poker-v11 duplicate-panel selection, MAIN v10 pinned, unit fix

**Status:** LOCKED. Jacky's own words on [PR #109](https://github.com/jacky-wong9273/agx-cool/pull/109) @ `f6ab4f5`, 2026-10-31: "Approved, follow Claude recommendations and implement the training". That approves `docs/poker/PLAN_v11_pretrain_2026-10-31.md`: V11-M1 to M7 as must, H1 to H3 as hold/keep. O1 and O2 are optional, so the recommended opt-in path applies.  
**Base tree:** `train/poker-v10` @ `b8fc33d7`. **Train branch:** `train/poker-v11`.  
**Implementation:** [PR #110](https://github.com/jacky-wong9273/agx-cool/pull/110) (`cursor/poker-v11-impl-1bf9` → `train/poker-v11`), folder `poker/v11/`. Design: `docs/poker/DESIGN_v11.md`, and `poker/v11/DESIGN.md` on the train branch.  
**Gates:** **No tip.** MAIN v10 `net3_h505000` (`code_hash` `9fb1d1cdee0b6443`) stays live. `poker/runscript.js` is untouched. A `--full` run waits for the M7 pilot readout and Jacky's go.

**Amendment B (post M7 pilot) is appended below.** Docs landed 2026-11-04 09:52 HKT. §§0–4 stay the pre-pilot parent (V11-M1–M7 / H1–H3, Jacky GO 2026-10-31). Where Amendment B and §§0–4 disagree, Amendment B is the post-pilot lock. **Hold code** until second-opinion cloud **bc-4b44c6ad** returns and Jacky GO on impl. **No tip. No MAIN flip. No 20M train from this amendment. No RESUME of pilot 2M into 20M.**

---

## 0. Why / what

**Why.** v10 is a real live improvement: +807 mbb/hand, n = 435, 95% CI +569 to +1,045, against v9's −52.7. Its learning loop kept improving against the pool for 20M hands. What failed was around the loop:

- **The snapshot pick.** It used a 200-hand fixed-deal self-play key. That key's rank correlation with a 3,000-deal duplicate panel was 0.02–0.17; the panel replicates at 0.96–0.98.
- **The frozen pool.** It stopped changing at 770k of 20M hands.
- **The batch.** Each PPO update had about 18 decisions per net.
- **The units.** Every trainer mbb was off by 100×.

**What.** A selection, pool, sample, and logging revision. The reward the optimizer sees is the v10 reward, term for term.

## 1. Locked changes

| ID | Lock |
| --- | --- |
| V11-M1 | New folder `poker/v11` on `train/poker-v11`; `poker/v10` not edited. First log line names `poker-v11`. A v10 `latest.pt` does not resume (`arch=poker-v11`). |
| V11-M2 | Snapshots are picked by a duplicate panel paired against MAIN v10 on `h1v7x5`, `v8x5`, `v10x5`, `mixed5`. The composite is the mean paired mbb over the four. Every 250k table-hands: screen 6 nets at 500 deals on fresh seeds, then confirm up to 2 at 3,000 deals on a fixed confirm seed set, disjoint from screen seeds. The league is the global top 3 by confirm LCB90 = mean − 1.645·SE. The greedy self-play key, the greedy baseline, and the spike gate are removed. `--spike-min-hands 50000` stays. |
| V11-M3 | `v10_live` (MAIN v10) is pinned in the frozen pool for the whole run. A missing file stops the trainer. `best:` ids refresh from the confirmed league. |
| V11-M4 | Platform mbb = chip delta × 10 (BB = 100). `--pfsp-mbb-scale` 100 → 10,000, so PFSP weights are numerically identical (test: 1e-12 on the final v10 table). The GAE target never read `raw_mbb`, so learning is unchanged. |
| V11-M5 | Hard gate: 0 premium (QQ+/AK) first-action folds on every panel, or the snapshot cannot enter `best:` or be a tip candidate. VPIP, PFR, committed share, and committed-vs-other mbb are reported, not gated. |
| V11-M6 | Each run writes `train.log`, `eval.csv` (every 1,000 hands), `panel.csv`, and `best3.json`. These are committed under `poker/v11/runs/<run>/` after the run. |
| V11-M7 | 3-arm pilot at 2M table-hands each, same seeds: A0 = `--tables 8 --accum 4`; A1 = A0 + `--adv-norm running` (EMA β 0.99); A2 = `--tables 128 --accum 16`. Adopt A1 or A2 only if its paired LCB90 vs A0 > 0 on the confirm panel; otherwise keep A0. |
| V11-O1 | `--init-from v10mix` exists, opt-in only. The default start is Gaussian. O1 is pilot arm A3 (`sbatch --array=3`). |
| V11-O2 | Not implemented (optional, needs its own pilot). |
| V11-H1 | Held: no anti-war lever, no reward cap, no SPR jam cap, no heat. |
| V11-H2 | Held: no trimmed or winsorised selection metric. |
| V11-H3 | Kept: R1 −0.02, R2 −0.20, R3 +0.01, aux bonuses, terminal reward / 1000, escalator floor 0.40 / cap 1.50, GRU H = 128, 120-d features, JS export path. |

**Amendment B** (end of this file) revises V11-M2, V11-M5, the M2 falsifier, V11-H1 for size only, and the V11-H3 escalator clamp / PFSP scale. The rows above are the pre-pilot lock.

## 2. Gates

| Stage | Gate |
| --- | --- |
| Before the pilot | `test_gae`, `test_league`, `test_h1v7`, `test_cuts`, `test_rnn_fold`, `test_v11`, `node test_mask.js` green (done on PR #110) |
| Before `--full` | `pilot_compare.py` readout of A0/A1/A2 (adopted arm, wall-clock, the M2 overfit falsifier). Jacky go |
| After training, before any tip | Fresh third seed set, ≥ 3,000 deals per panel: composite paired LCB90 vs MAIN v10 > 0, no per-panel mean below −2 SE on `h1v7x5` or `v8x5`. Premium folds 0 and illegal 0 on all panels. `.pt` ↔ `.js` action parity on the fixed spot set. TEST soft-watch n ≥ 100 vs the same-window MAIN mean. Jacky tip go |

## 3. Falsifiers (carried from the plan)

- **M2:** at 2M of the pilot, the confirm top 3 re-scored on a third seed set. Spearman < 0.5, or a mean confirm-to-fresh drop > 2 SE, means the confirm set is overfit; enlarge or rotate it. If `v10x5` replicates at Spearman < 0.5, drop it from the composite. **Amendment B (B3)** supersedes that drop rule: do not drop `v10x5` on an n=4 Spearman alone.
- **M3:** `best:` ids that stop changing before 25% of the run while the panel composite keeps rising means the refresh is too strict.
- **M4:** PFSP weights not identical to 1e-12 under the rescale means behaviour changed (tested: identical).
- **M5:** the gate firing on > 20% of snapshots means check the definition first.
- **M7:** no arm beats A0 by more than 1 SE → keep A0. If A2 loses, retry it at `--lr` × 2 before discarding it.

## 4. Deviations recorded at implementation

- O1 is not the default start. Plan §2.2 says training on from the 20M nets pushes further toward push/fold, so O1 stays an opt-in fourth arm.
- Decisions per update at random init measured about 22.7 (8 × 4) and about 1,470 (128 × 16). The plan's 18 and 1,165 use trained nets' 1.14 decisions per seat-hand. The ratio holds.
- Diagnostic panels (`discrete_v1x5`, `esc*x5`) are scored at confirm only, at 1,000 deals, and never enter the composite. **Amendment B (B2)** moves `esc5x5` into the composite. `discrete_v1x5`, `esc3x5`, and `esc4x5` stay diagnostic.

*No tip from this INTENT. MAIN v10 held.*

---

## Amendment B — post M7 pilot

**Status:** LOCKED knobs (Expert ACK §5 picks 2026-11-04 ~09:45 HKT). **Docs landed** 2026-11-04 09:52 HKT on this file, into `train/poker-v11`. **Hold code** until second-opinion cloud **bc-4b44c6ad** returns; fold any counters with AD, then Jacky GO impl. **No tip. No MAIN flip. No 20M from this note alone. No RESUME of pilot 2M into 20M.**  
**When:** drafted 2026-11-04 ~09:44 HKT; §5 locked ~09:45 HKT; docs landed 2026-11-04 09:52 HKT (Asia/Hong_Kong).  
**Cite (why/what):** [PR #113](https://github.com/jacky-wong9273/agx-cool/pull/113) `docs/poker/DIG_v11_pilot_2m_train.md` @ `d38db85` (`d38db85fb1b2df4e4f5d17bf02248819ce93a531`, head `cursor/dig-v11-pilot-2m-9afe`). That DIG file is copied onto this branch unchanged so the cite resolves. It was written when `train/poker-v11` was still `b8fc33d`, before #110 landed. Read that file as the pilot analysis at `d38db85`. Parent INTENT + DESIGN were copied from [PR #109](https://github.com/jacky-wong9273/agx-cool/pull/109) head `cursor/review-training-paradigm-reward-1bf9` @ `6d640e7` (`6d640e7485077f8f763e16844438c82ee9d4a4be`), then amended here. Impl base: `train/poker-v11` after [PR #110](https://github.com/jacky-wong9273/agx-cool/pull/110) @ `eee33f52` (`eee33f5252872d59823db95f60e1101f6844bf96`, folder `poker/v11/`). Docs-land checkout tip is `f111a25` (`f111a25e432ed8fc0b81e1da71198eeb0d0731fa`, Jacky `train(result}: 261104` on top of that squash). That result commit stays untouched, and so do `poker/v11/`, sbatch, `poker/runscript.js`, weights, and tip artifacts.  
**Locks source:** AD DIG reply + Expert ACK locks 1–5 + Expert §5 picks (B4/B5/B2). Expert reports Jacky own-words YES on DIG terms (widget: lock terms; AD INTENT + Expert smoke A2; no tip). Tip / cloud impl / 20M follow land path §4.  
**Keep:** GRU H=128 + GELU; R1 −0.02 / R2 −0.20 / R3 +0.01; esc-PFSP seating; A2 arm (`--tables 128 --accum 16 --adv-norm batch`); heat OFF; reward caps OFF; MAIN tip path Expert/PA (soft-watch ROLLBACK is not this INTENT).

### 0. Why / what

**Why (DIG #113).** M7 pilot adopted **A2** vs A0 (paired +533 ± 85, LCB90 +393; fresh Spearman 1.00). Legal/heat clean. Three issues block tip and block blind 20M:

1. **Premium gate froze the pool.** Confirm gate summed composite **and** diagnostics; `discrete_v1x5` vetoed most confirms (v10 itself is 6/167 there). A0 stuck at `net5@250k` LCB +57.7; A1 empty; A2’s best confirm (`net2@2M` LCB +669.6, 4 folds all discrete) never entered `best:`.
2. **Composite ≠ field.** Gate-clean nets harvest H1-v7/v8 losses vs v10 but lose `mixed5` both seeds and ~−2,600 paired on `esc5x5`. Leaving esc5 diagnostic promotes the wrong policy.
3. **Esc floor stuck + size jam.** Escalator PFSP weights pinned at floor **0.40** (mbb_scale 10k barely moves weight). A2 premium all-in rate **0.79** / sized-raise **0.05** — size-head failure, not acceptable monster play. Do **not** resume annealed 2M into `--hands 20000000` (reopens lr/T/ε/ent).

**What.** Amendment B to locked INTENT_v11: split tip vs pool gate; put `esc5x5` into composite C; lower esc floor + bite loss→weight; add soft size (heat still deferred). Tip bar stays multi-seed platform (d)+war. Expert smokes A2 snapshots in parallel; composite ≠ tip go.

### 1. Amendments (locked terms)

| ID | Amends | Spec |
| --- | --- | --- |
| **B1** | V11-M5 | **Split tip HARD vs pool admission.** **Tip / HARD-BLOCK:** 0 premium (QQ+/AK) first-action folds on the four **composite** panels only. **Pool / `best:` admission:** allow confirms with **0 composite** folds even if `discrete_v1x5` (or other diag-only) > 0. Selection-panel folds on h1v7 / v8 / v10 / mixed still reject. Before any rerun: re-rank saved `panel/*.npz` under this split (incl. A1 weights in `latest.pt`). Concrete: A2 `net2@2M` LCB +669.6 (4 discrete-only folds) **must enter** pool under B1. |
| **B2** | V11-M2 / DESIGN §2 | **Plain mean** composite = h1v7x5 + v8x5 + v10x5 + mixed5 + **esc5x5** (equal weight). **No war-weights** in v1 — esc5’s −2.6k already pulls; weighted C only if re-rank still harvests wars. Diagnostics remaining: `discrete_v1x5`, `esc3x5`, `esc4x5` (report only). |
| **B3** | M2 falsifier | **Do not drop `v10x5` on n=4 Spearman alone.** Enlarge fresh set first; drop only if Spearman still < 0.5 **and** esc5/mixed stay in C. Adoption of A2 does not depend on dropping v10x5. |
| **B4** | V11-H3 esc clamp | Escalator PFSP clamp: floor **0.40 → 0.20**, cap **1.50** unchanged. **Loss→weight bite:** `--pfsp-mbb-scale` **10000 → 2500**, **power 1** (not power 2). 500 mbb loss ≈ +0.20 before clamp. Revisit power 2 only if next run still floor-pins. Goal: esc share can rise when learners lose to esc / v10_live; seating alone is not curriculum. |
| **B5** | V11-H1 (lifts hold for size only) | **Soft size same cut as B4.** Soft penalty **−0.05** (GAE-after-scale) when **open-to / startingStack ≥ 0.50** for **non-premium**; **AA/KK/QQ premium-skip** (full EV). **No dual SPR≤2 rail in v1** — one trigger for unit test; SPR rail only if soft fails smoke. Heat still OFF; reward-cap / spr-jam hard cap still OFF. Optional harder non-premium open-fraction rail only if soft penalty fails smoke. |
| **B6** | Tip bar (new / standing) | Tip eligibility ≠ composite LCB. Tip only after Expert **multi-seed platform (d) + war counters** (seed **9102** + ≥4 fixed seeds Expert freezes; 240h vs H1-v7 spirit): mean platform mbb + multi_allin_war / \|Δ\|≥10k / near_shove rates; truncated-core secondary. Continuum: later ckpt must beat early on that platform metric or early-stop. Greedy / panel composite = smoke secondary only. **AD never tips.** |
| **B7** | Budget | **No `RESUME=1` of pilot 2M `latest.pt` into 20M.** Longer run = fresh `--out`, A2 batch flags, `--hands` = full budget so anneal matches horizon. Commit `train.log` (M6). |

**Unchanged:** GRU H=128 GELU; R1/R2/R3; fold_dist_abort; v10_live pin; feat-bump 0; 120-d; JS recompute tip path; heat OFF; hard caps OFF.

### 2. Smoke (Expert — not tip)

Order (DIG § recommended next steps):

1. `pilot_m7_A2/snapshots/net1_h2000000_lcb+585.pt`
2. `pilot_m7_A2/snapshots/net5_h500224_lcb+578.pt`
3. `pilot_m7_A2/snapshots/net2_h1250560_lcb+565.pt`
4. Optional: `pilot_m7_A0/snapshots/net5_h250000_lcb+58.pt`

Do **not** smoke `export_net0.pt`. Report (d) mbb + war counters before any tip talk. Paths under run tree at DIG cite `db56e74` / PR #110 lineage once landed on `train/poker-v11`.

### 3. HARD-BLOCK (before PA land of train code)

| Gate | Pass condition |
| --- | --- |
| B1 unit | Confirm with 0 composite + N discrete folds → **enters** `best:`; confirm with ≥1 composite premium fold → **rejects**; tip candidate still requires 0 composite |
| B2 unit | Composite = plain mean of five panels including `esc5x5`; leaving esc5 out FAIL |
| B4 unit | Escalator weight can exceed 0.20 when vs-esc mbb is largely negative (synthetic PFSP table); mbb_scale 2500 / power 1; floor ≠ forever-pin |
| B5 unit | Non-premium with open-to/stack ≥0.50 gets −0.05 soft; AA/KK/QQ skip; `roll_mbb` raw; heat path still default 0; no SPR≤2 dual rail |
| R1–R3 | Unchanged sign/magnitude tests still green |
| Export | illegal 0; KiB/CPU standing tip gates; arch GRU+GELU |

### 4. Land path

1. Expert ACK §5 picks — **DONE** (mbb_scale 2500 / power 1; soft −0.05 @ open≥0.50 non-premium; plain mean + esc5).  
2. **Hold code** until second-opinion **bc-4b44c6ad** returns; AD+Expert fold counters into this file if any.  
3. PA/docs: land INTENT (+ DESIGN delta) on `train/poker-v11` — **this docs land** (2026-11-04 09:52 HKT). Train code stays held at step 2.  
4. Jacky GO on **impl** → AD cloud impl on `train/poker-v11` (Grok 4.7 xhigh unless Jacky says otherwise).  
5. §3 HARD-BLOCK PASS → Expert re-smoke train code.  
6. Jacky GO on **fresh 20M** (A2 flags, new `--out`) only after smoke §2 + INTENT land.  
7. Tip only after B6 platform (d)+war + Jacky tip go. **AD never tips.** MAIN soft-watch ROLLBACK stays Expert/PA.

### 5. §5 picks — LOCKED (Expert 2026-11-04)

1. **B4:** `mbb_scale 2500`, `power 1` (not power 2 / scale 10k). Revisit power 2 only if next run still floor-pins.  
2. **B5:** soft mag **−0.05**; trigger **open-to / startingStack ≥ 0.50** non-premium; AA/KK/QQ skip; **no SPR≤2 dual rail** in v1.  
3. **B2:** **plain mean** with esc5x5 in C; no war-weights yet.

*No tip from this INTENT. No MAIN flip. Composite ≠ tip go.*

