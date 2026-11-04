# INTENT — poker-v11 duplicate-panel selection, MAIN v10 pinned, unit fix

**Status:** LOCKED. Jacky's own words on [PR #109](https://github.com/jacky-wong9273/agx-cool/pull/109) @ `f6ab4f5`, 2026-10-31: "Approved, follow Claude recommendations and implement the training". That approves `docs/poker/PLAN_v11_pretrain_2026-10-31.md`: V11-M1 to M7 as must, H1 to H3 as hold/keep. O1 and O2 are optional, so the recommended opt-in path applies.  
**Base tree:** `train/poker-v10` @ `b8fc33d7`. **Train branch:** `train/poker-v11`.  
**Implementation:** [PR #110](https://github.com/jacky-wong9273/agx-cool/pull/110) (`cursor/poker-v11-impl-1bf9` → `train/poker-v11`), folder `poker/v11/`. Design: `docs/poker/DESIGN_v11.md`, and `poker/v11/DESIGN.md` on the train branch.  
**Gates:** **No tip.** MAIN v10 `net3_h505000` (`code_hash` `9fb1d1cdee0b6443`) stays live. `poker/runscript.js` is untouched. A `--full` run waits for the M7 pilot readout and Jacky's go.

**Amendment B §5b (post M7 pilot, revised) is appended below.** Revised 2026-11-04 ~10:15 HKT after [#115](https://github.com/jacky-wong9273/agx-cool/pull/115); Expert ACK §5b recorded 2026-11-04 10:18 HKT. This supersedes the Amendment B body landed at 09:52 HKT (`7fdee4ce`). §§0–4 stay the pre-pilot parent (V11-M1–M7 / H1–H3, Jacky GO 2026-10-31). Where Amendment B and §§0–4 disagree, §5b is the post-pilot lock. **Hold code** until Jacky GO on impl. **No tip. No MAIN flip. No 20M train from this amendment. No RESUME of pilot 2M into 20M.**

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

**Amendment B §5b** (end of this file) revises V11-M2, V11-M5, the M2 falsifier, and the V11-H3 escalator floor (0.40 → 0.20). `--pfsp-mbb-scale` stays 10,000. B5 size/SPR stays deferred. The rows above are the pre-pilot lock.

## 2. Gates

| Stage | Gate |
| --- | --- |
| Before the pilot | `test_gae`, `test_league`, `test_h1v7`, `test_cuts`, `test_rnn_fold`, `test_v11`, `node test_mask.js` green (done on PR #110) |
| Before `--full` | `pilot_compare.py` readout of A0/A1/A2 (adopted arm, wall-clock, the M2 overfit falsifier). Jacky go |
| After training, before any tip | Fresh third seed set, ≥ 3,000 deals per panel: composite paired LCB90 vs MAIN v10 > 0, no per-panel mean below −2 SE on `h1v7x5` or `v8x5`. Premium folds 0 and illegal 0 on all panels. `.pt` ↔ `.js` action parity on the fixed spot set. TEST soft-watch n ≥ 100 vs the same-window MAIN mean. Jacky tip go |

## 3. Falsifiers (carried from the plan)

- **M2:** at 2M of the pilot, the confirm top 3 re-scored on a third seed set. Spearman < 0.5, or a mean confirm-to-fresh drop > 2 SE, means the confirm set is overfit; enlarge or rotate it. If `v10x5` replicates at Spearman < 0.5, drop it from the composite. **Amendment B §5b (B3)** supersedes that drop rule: do not drop `v10x5` on an n=4 Spearman 0.40 alone.
- **M3:** `best:` ids that stop changing before 25% of the run while the panel composite keeps rising means the refresh is too strict.
- **M4:** PFSP weights not identical to 1e-12 under the rescale means behaviour changed (tested: identical).
- **M5:** the gate firing on > 20% of snapshots means check the definition first.
- **M7:** no arm beats A0 by more than 1 SE → keep A0. If A2 loses, retry it at `--lr` × 2 before discarding it.

## 4. Deviations recorded at implementation

- O1 is not the default start. Plan §2.2 says training on from the 20M nets pushes further toward push/fold, so O1 stays an opt-in fourth arm.
- Decisions per update at random init measured about 22.7 (8 × 4) and about 1,470 (128 × 16). The plan's 18 and 1,165 use trained nets' 1.14 decisions per seat-hand. The ratio holds.
- Diagnostic panels (`discrete_v1x5`, `esc*x5`) are scored at confirm only, at 1,000 deals, and never enter the composite. **Amendment B §5b (B2)** moves `esc5x5` into the composite as a fifth equal panel. A2 top-3 is unchanged; best LCB +669.6 → −18.2. `discrete_v1x5`, `esc3x5`, and `esc4x5` stay diagnostic. Re-rank only after `panel.csv` / `eval.csv` are deduped.

*No tip from this INTENT. MAIN v10 held.*

---

## Amendment B — post M7 pilot (§5b)

**Status:** REVISED after second-opinion [#115](https://github.com/jacky-wong9273/agx-cool/pull/115) `docs/poker/REVIEW_v11_pilot_locks_second_opinion.md` (bc-4b44c6ad @ `741f082a`). **Expert ACK §5b done** 2026-11-04 10:18 HKT. **Jacky GO still required before any train code.** **Hold code. No tip. No MAIN flip. No 20M from this note alone. No RESUME of pilot 2M into 20M.**  
**When:** drafted 2026-11-04 ~09:44 HKT; §5 locked ~09:45 HKT; docs draft on this PR `7fdee4ce` at 09:52 HKT; **§5b revised ~10:15 HKT**; Expert ACK §5b recorded 10:18 HKT (Asia/Hong_Kong).  
**Cite (why/what):** [PR #113](https://github.com/jacky-wong9273/agx-cool/pull/113) DIG `docs/poker/DIG_v11_pilot_2m_train.md` @ `d38db85` (`d38db85fb1b2df4e4f5d17bf02248819ce93a531`, head `cursor/dig-v11-pilot-2m-9afe`), copied unchanged. Second opinion [#115](https://github.com/jacky-wong9273/agx-cool/pull/115) `docs/poker/REVIEW_v11_pilot_locks_second_opinion.md` (bc-4b44c6ad @ `741f082a` / `741f082a665264de822ef3681f2541fc550fd4e8`, head `cursor/review-v11-pilot-locks-2850`), copied unchanged onto this branch. Parent INTENT + DESIGN from [PR #109](https://github.com/jacky-wong9273/agx-cool/pull/109) @ `6d640e7` (`6d640e7485077f8f763e16844438c82ee9d4a4be`). Impl base: `train/poker-v11` after [PR #110](https://github.com/jacky-wong9273/agx-cool/pull/110) @ `eee33f52` (`eee33f5252872d59823db95f60e1101f6844bf96`, folder `poker/v11/`). Checkout tip `f111a25` (`f111a25e432ed8fc0b81e1da71198eeb0d0731fa`, Jacky `train(result}: 261104`) stays untouched, and so do `poker/v11/`, sbatch, `poker/runscript.js`, weights, and tip artifacts. This section supersedes the Amendment B body at `7fdee4ce`.  
**Locks source:** AD DIG reply + Expert ACK locks 1–5 + Expert §5 picks, then the #115 agree/counter table, then Expert ACK §5b. Expert-reported Jacky YES on DIG terms was draft-only. **Jacky own-words GO is still required for impl.** Tip / cloud / 20M follow land path §4.  
**Keep:** GRU H=128 + GELU; R1 −0.02 / R2 −0.20 / R3 +0.01; esc-PFSP seating; A2 arm (`--tables 128 --accum 16 --adv-norm batch`); heat OFF; reward caps OFF; MAIN tip path Expert/PA (soft-watch ROLLBACK is not this INTENT).

### 0. Why / what

**Why (DIG #113 + REVIEW #115).** M7 pilot adopted **A2** vs A0 (paired +533 ± 85, LCB90 +393; under split-gate vs A0 best still +352 ± 76, LCB90 +227). Legal/heat clean. Three issues remain; #115 tightens the knobs:

1. **Premium gate froze the pool.** Confirm gate summed composite **and** diagnostics; `discrete_v1x5` vetoed most confirms (v10 itself is 6/167 there). Under B1 split, A2 `net2@2M` LCB +669.6 (4 discrete-only) **must enter** `best:`. Time-ordered top-3 under split: net2 / net5 / net1 @2M. Those #1/#2 weights were **never written** to `snapshots/` — only inside `latest.pt`.
2. **Composite ≠ field / tip.** Equal-weight `esc5x5` in C does **not** change A2 top-3 (esc5 paired span only −2783..−2491; Pearson 4↔5 LCB 0.991). It flips best LCB **+669.6 → −18.2**, so old “composite LCB90 > 0” pre-tip would reject all A2 confirms. Label change, same policy. Tip bar stays multi-seed platform (d)+war.
3. **Esc floor / size.** A2 explored esc5 mean only **−114** → raw PFSP weight already ~0.388; floor 0.40 adds +0.012 (draw share 25.8%→25.1% at floor 0.20). Cutting `mbb_scale` to make −114 bite also amplifies explored **v10_live −469**, and escalator clamp does **not** apply to v10_live. Premium all-in **0.787** (70491/89542) — existing `--spr-jam-cap-bb` / `size_shortfall_loss` / heat **cannot** move that rate. Do **not** resume annealed 2M into 20M.

**What.** Amendment B: split tip vs pool gate; put esc5x5 into C as fifth **equal** panel (document no re-rank of A2 top-3); floor 0.20 + **keep scale 10000 / power 1** unless a later INTENT names a scoped scale; **defer B5** for this land (candidate −0.05 stays named only); tip = (d)+war; dedupe `panel.csv`/`eval.csv` before re-rank.

### 1. Amendments (revised terms)

| ID | Amends | Spec |
| --- | --- | --- |
| **B1** | V11-M5 | **Split tip HARD vs pool admission.** **Tip / HARD-BLOCK:** 0 premium (QQ+/AK) first-action folds on the **composite** panels only (screen already uses `--panels`). **Pool / `best:` admission:** allow confirms with **0 composite** folds even if `discrete_v1x5` (or other diag-only) > 0. One composite-panel fold still rejects (A1 `net5@2M` one v10x5 fold at LCB +761 stays out). Concrete: A2 `net2@2M` LCB +669.6 (4 discrete-only) **must enter** pool. Before re-rank: **dedupe** `panel.csv` / `eval.csv` after `f111a25` double-append (or read `db56e74`); join `*_pf` to npz; do not invent snapshot paths for unsaved nets. |
| **B2** | V11-M2 / DESIGN §2 | **Plain mean** composite = h1v7x5 + v8x5 + v10x5 + mixed5 + **esc5x5** (fifth **equal** panel). **No war-weights** — no coefficient locked; weighted C only if a later INTENT names one. **Document pilot arithmetic:** A2 top-3 unchanged under equal-weight esc5; best LCB **+669.6 → −18.2**; composite ≠ tip go; “LCB90 > 0” is not a reading of the old +585. Diagnostics remaining: `discrete_v1x5`, `esc3x5`, `esc4x5` (report only). Confirm-npz re-rank ≠ screen re-rank. |
| **B3** | M2 falsifier | **Do not drop `v10x5` on n=4 Spearman 0.40 alone.** Enlarge fresh set first; drop only if Spearman still < 0.5 **and** esc5/mixed stay in C. Adoption of A2 does not depend on dropping v10x5 (without it, 5-panel means go negative for gate-clean nets). |
| **B4** | V11-H3 esc clamp | Escalator PFSP clamp: floor **0.40 → 0.20**, cap **1.50** unchanged. **`--pfsp-power` stays 1** (power >1 shrinks raw weights then floor-props; unseen `best:` stays weight 1 and dominates). **`--pfsp-mbb-scale` stays 10000** unless a later INTENT **names** a new scale **and** scopes bite / clamp so **v10_live cannot dominate** (explored esc5 −114 vs v10_live −469; escalator clamp does not apply to v10_live). Floor-only edit ≈ 25.8%→25.1% esc draw share on A2 — honest small move. Do **not** ship scale 2500 from prior §5 without that scope. |
| **B5** | V11-H1 (size) | **DEFER soft size/SPR for this HARD-BLOCK.** Mag −0.05 @ open/stack≥0.50 non-premium remains the **candidate** once a real rail exists; **do not implement** by flipping `--reward-cap-bb`, `--spr-jam-cap-bb`, `--size-aux-coef`, or heat — those skip premiums / only hinge postflop short raises / never see all-in class. §5b defers B5 entirely for this land. Heat OFF; hard caps OFF. |
| **B6** | Tip bar | Tip eligibility ≠ composite LCB (incl. after esc5 joins C). Tip only after Expert **multi-seed platform (d) + war counters** (seed **9102** + ≥4 fixed seeds Expert freezes; 240h vs H1-v7 spirit). Continuum: later ckpt must beat early on that platform metric or early-stop. Greedy / panel composite = smoke secondary only. **AD never tips.** |
| **B7** | Budget | **No `RESUME=1` of pilot 2M `latest.pt` into 20M** (upd 977 @ target 20M → cosine t≈0.053, lr 3e-5→~3e-4, ε 0.05→0.14, Adam reload). Longer run = fresh `--out`, A2 batch flags, `--hands` = full budget. No `--init-from` of 2M ckpt unless Jacky yes names the file. Commit `train.log` (M6). |

**Unchanged:** GRU H=128 GELU; R1/R2/R3; fold_dist_abort; v10_live pin; feat-bump 0; 120-d; JS recompute tip path; heat OFF; hard caps OFF.

### 2. Smoke (Expert — not tip)

Order (DIG § recommended; #115 agrees — these are the **old-league saved** files):

1. `pilot_m7_A2/snapshots/net1_h2000000_lcb+585.pt`
2. `pilot_m7_A2/snapshots/net5_h500224_lcb+578.pt`
3. `pilot_m7_A2/snapshots/net2_h1250560_lcb+565.pt`
4. Optional: `pilot_m7_A0/snapshots/net5_h250000_lcb+58.pt`

Do **not** smoke `export_net0.pt`. Do **not** treat a `latest.pt` slice as a saved snapshot for this smoke list. Split-gate #1/#2 (`net2@2M`, `net5@2M`) were never written to `snapshots/` — outside this smoke lock. Report (d) mbb + war counters before any tip talk. Paths under run tree at DIG cite `db56e74` / PR #110 lineage.

### 3. HARD-BLOCK (before PA land of train code)

| Gate | Pass condition |
| --- | --- |
| B1 unit | Confirm with 0 composite + N discrete folds → **enters** `best:`; confirm with ≥1 composite premium fold → **rejects**; tip candidate still requires 0 composite |
| B2 unit | Composite = plain mean of five panels including `esc5x5`; leaving esc5 out FAIL; no war-weight path |
| B4 unit | Floor 0.20 applied to esc ids; power 1; scale **10000** (or INTENT-named scoped scale); synthetic table shows floor ≠ forever-pin when raw already >0.20 |
| B5 | **N/A this land** (Expert ACK §5b defers). If a later INTENT names a new soft rail before GO, unit that rail only (not spr-jam / size-aux / heat flips) |
| R1–R3 | Unchanged sign/magnitude tests still green |
| Export | illegal 0; KiB/CPU standing tip gates; arch GRU+GELU |
| Re-rank hygiene | Dedupe `panel.csv`/`eval.csv` before any re-rank assert |

### 4. Land path

1. Expert ACK §5 picks — DONE (superseded by §5b).  
2. Second-opinion **bc-4b44c6ad / #115** — BACK; AD folded counters into this file.  
3. **Expert ACK §5b** — **DONE** 2026-11-04 10:18 HKT (B4 keep scale 10000; B5 defer; B2 fifth equal panel, document no A2 top-3 change).  
4. PA/docs: refresh INTENT (+ DESIGN delta) on `train/poker-v11` — **this refresh of [#114](https://github.com/jacky-wong9273/agx-cool/pull/114)**, superseding `7fdee4ce`.  
5. **Jacky GO on impl** → AD cloud HARD-BLOCK on `train/poker-v11` (Grok 4.7 xhigh unless Jacky says otherwise). **Hold until then.**  
6. §3 HARD-BLOCK PASS → Expert re-smoke train code.  
7. Jacky GO on **fresh 20M** (A2 flags, new `--out`) only after smoke §2 + INTENT land.  
8. Tip only after B6 platform (d)+war + Jacky tip go. **AD never tips.** MAIN soft-watch ROLLBACK stays Expert/PA.

### 5. §5 picks — LOCKED then REVISED (§5b)

**§5 (Expert 2026-11-04 ~09:45) — superseded where noted:**

1. B4: mbb_scale 2500, power 1 — **REVISED §5b → keep scale 10000**  
2. B5: soft −0.05 @ open≥0.50 non-premium — **REVISED §5b → DEFER** until a new rail  
3. B2: plain mean + esc5 — **kept**, plus #115 doc that it does not re-pick A2 top-3

**§5b (AD fold of #115) — Expert ACK done 2026-11-04 10:18 HKT:**

1. **B2:** fifth equal panel esc5x5; no war-weights; document no A2 top-3 change + LCB sign flip; composite ≠ tip.  
2. **B4:** floor **0.20**, power **1**, scale **10000**; any scale cut needs a named number + v10_live scope.  
3. **B5:** **defer** soft size/SPR for this code land; do not flip spr-jam / size-aux / heat / reward-cap; candidate −0.05 stays named only.  
4. **Hygiene:** dedupe panel/eval after `f111a25`; smoke the three saved files only.

*No tip from this INTENT. No MAIN flip. Composite ≠ tip go. Hold code until Jacky GO.*

