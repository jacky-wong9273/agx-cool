# Tank v8.12 pre-train plan: INTENT amendment, DESIGN, reward walk (2026-10-31)

**Status: APPROVED and IMPLEMENTED (2026-11-01).** Jacky GO on this PR @ `f6ab4f5`: "Approved, follow Claude recommendations and implement the training". This covers the **[amends lock]** items. The cut is amended in place as v8.12a, with a grass floor of −0.5 and R1 now. It is written up as Amendment A in `docs/tank/v8/INTENT_v8_12.md` on the train branch. Code is on [PR #111](https://github.com/jacky-wong9273/agx-cool/pull/111) into `train/tank-v8.12`: M1–M7, R1, R2, O1 done; O2 is `pilot.sbatch`; O3 is not done (no trained net to export); K1 kept. Nothing is tipped. `tank/runscript.js` is untouched. MAIN stays v7.

**2026-11-03.** Path-warm pilot `v812a-pilot-139954` finished 4,000 rounds. The trainer cannot continue those weights, so this 40k is a cold restart (`BC_GATE=warn sbatch tank/v8/train.sbatch`). Future trains must continue from an exported net set at round 4001. That loader is not built. See [Continue from an exported net](#5b-continue-from-an-exported-net-jacky-2026-11-03) below, and the same section in `TRAINING.md` / Amendment A on PR #111.

*Original proposal status:* proposal for Jacky's review, nothing implemented.

Builds on [REVIEW_training_paradigm_reward_2026-10-31.md](../REVIEW_training_paradigm_reward_2026-10-31.md) (§2, suggestions T1–T5). New evidence is in [`traces/pretrain_2026-10-31/`](traces/pretrain_2026-10-31/), with each script next to its JSON output. Code references are `train/tank-v8.12` @ `e510bbb9`. Train-log figures are from `train/tank-v8.11-261026-results` @ `a96d9d82`.

`docs/tank/v8/INTENT_v8_12.md` is **LOCKED** (Jacky GO 2026-10-26). Items marked **[amends lock]** change a locked term, so they need Jacky's own-words GO, not just AD review. Places are 1-indexed unless marked 0-idx.

## Approve / reject checklist

| ID | Change | Order | Amends lock? | Jacky |
| --- | --- | --- | --- | --- |
| TK-M1 | Per-tick floor on the grass streak term (−0.5) | must, before `--full` | yes (keep-list "grass idle") | ☐ |
| TK-M2 | Per-tick floor on ability idle (−0.5) | must | yes (keep-list "ability idle") | ☐ |
| TK-M3 | Potential-based path term (same pull as α(d)), re-baseline on target change, idle only when no new best distance | must | yes (Term P′ β; keep-list idle exemption) | ☐ |
| TK-M4 | Unit tests for M1–M3 invariants | must | no | ☐ |
| TK-M5 | Add MAIN v7 as a frozen teacher file (`frozen/v7.js`) | must | no | ☐ |
| TK-M6 | Sim gate vs v7, paired, ≥ 200 seeds, before any TEST tip | must, before tip | no | ☐ |
| TK-M7 | Held eval 40 matches per net per reading, pick on LCB, re-score the pick on fresh seeds | must | no | ☐ |
| TK-R1 | Behaviour-clone v5/v6/v7 before RL, with KL-to-BC annealed out | strongly recommended | yes (paradigm) | ☐ |
| TK-R2 | Seat teachers from round 1 in half the rounds | strongly recommended | yes (Term C′) | ☐ |
| TK-O1 | Log stars/match, dither, re-baseline and floor-hit counters every 100 rounds | optional | no | ☐ |
| TK-O2 | 4k-round pilot with the counters before `--full` | optional, recommended | no | ☐ |
| TK-O3 | Refresh stale `exports/summary.json` | optional | no | ☐ |
| TK-K1 | **Keep** star scale +6 / +6 / +3 and break dial +0.01 / −0.02 | keep | — | ☐ agree |

**Versioning proposal.** Land M1–M7 (plus R1/R2 if approved) as new commits on `train/tank-v8.12`. No run has consumed `e510bbb9`. Add a new sheet `--curriculum v812a` and point `--full` at it. Keep `v812` byte-for-byte as the locked ablation. Write `VERSION` as `tank-v8.12a` so the first log line names the cut (RULES §9). Add "Amendment A" to `INTENT_v8_12.md`. If Jacky prefers an immutable lock, cut `train/tank-v8.13` instead; the content is the same.

---

## 1. Intent

The RL line has never learned the game's main scoring channel. v8.11 nets collected **0.037 / 0.081 / 0.009 stars per match** in its warm / nets / late blocks. The v5/v6 teachers collected 10.7 / 15.3 in the same late block, and MAIN v7 collects **6.01** live (n=2,294, mean place 2.435 ± 0.025). TEST v8.11 is 3.375 live at n=8 (review §2.2).

v8.12 as locked:
- triples the star reward, which almost never fires;
- keeps two unbounded terms that blew up v8.11's value function (ev −3,820, v_loss 1.5e14);
- adds a path term that pays for dithering during warm (review §2.4).

**Goal of this amendment:**
1. Make every reward term bounded and policy-consistent before spending a 40k-round run.
2. Give the nets a way to *see* star collection (R1/R2).
3. Measure against the real bar, v7, with enough matches to tell.

**Success:**
- a v8.12a net that beats v7 in the paired sim gate (TK-M6) at n ≥ 200 with LCB90 < 0;
- then TEST n ≥ 50 before any further step.

MAIN stays v7.

## 2. New evidence behind this plan

### 2.1 How big the grass and ability floors need to be

`grass_ability_caps.py` parses all 3,033 net seat-match rows of the v8.11 `seat-reward` table (the `grass` and `idle_a` columns) and imports the per-tick functions from v8.12 `reward.py`. Output: `grass_ability_caps.json`.

A seat-match total above S(T*) cannot contain a streak longer than T*. Here T* is the first tick a floor binds and S is the uncapped sum of one streak. So "share of rows above S(T*)" is a *lower bound* on the rows a floor leaves unchanged.

| Grass floor per tick | First binding tick | Rows provably unchanged | Full 1,200-tick camp |
| --- | --- | --- | --- |
| none (v8.12) | — | 100% | **−5 × 10⁹ per tick by t = 1,150** |
| −0.10 | 10 | ≥ 45.6% | −120 |
| −0.25 | 21 | ≥ 82.4% | −297 |
| **−0.5 (proposed)** | **35** | **≥ 93.5%** | **−591** |

Observed grass totals: median −0.59, 5th percentile −11.7, 1st percentile **−26,954**, minimum **−5.7 × 10¹¹**. 72 of 3,033 rows are below −50, spread over every block (warm 5, nets 62, late 5).

| Ability-idle floor per tick | First binding tick | Rows provably unchanged | Worst observed seat-match |
| --- | --- | --- | --- |
| **−0.5 (proposed)** | **46** | **100%** | −9.5 |

**Reading:** at −0.5, both floors leave essentially every match v8.11 actually played unchanged and only cut the explosive tail. A grass camp still costs 10× the open-ground idle tick (−0.05).

### 2.2 The potential-based path term keeps the pull and removes both exploits

`potential_path.py` compares the shipped `v812_path_shaping` with a potential Φ(d) = −∫₀^d α(x) dx. That Φ has the same per-cell pull as the locked α(d) when closing in. Output: `potential_path.json`.

**Away-and-back dither cycle at distance d** (2 ticks, including the −0.05 idle rule):

| d | Shipped, nets | Shipped, path-warm | Proposed Φ, current idle rule | **Proposed Φ + "new best" idle rule** | Standing still |
| --- | --- | --- | --- | --- | --- |
| 1 | −0.007 | **+0.122** | −0.050 | **−0.100** | −0.100 |
| 5 | −0.024 | **+0.055** | −0.050 | **−0.100** | −0.100 |
| 11 | −0.048 | −0.044 | −0.050 | **−0.100** | −0.100 |
| 40 | −0.173 | −0.542 | −0.050 | **−0.100** | −0.100 |

**Pull and target switches:**

| | Shipped, nets | Proposed, nets | Shipped, warm | Proposed, warm |
| --- | --- | --- | --- | --- |
| Approach 10 cells → 0 | +0.974 | +0.962 | +3.897 | +3.848 |
| Approach 40 cells → 0 | +2.784 | +2.749 | +11.14 | +11.00 |
| Tick after the last star, new target 15 cells away | **−1.309** | **0** | **−5.238** | **0** |
| Per cell closed at d = 1 / 10 / 39 | 0.1060 / 0.0847 / 0.0410 | 0.1047 / 0.0836 / 0.0405 | ×4 | ×4 |

Checks (in the JSON):
- the proposed path term sums to exactly 0 over any cycle;
- with the "new best distance" idle rule, a cycle costs exactly the same as standing still;
- the shipped warm cycle is positive at d = 1, 2, 5.

**Trade-off to accept:** opening a cell now costs the same as closing it pays (symmetric). The shipped β > α far from a target, an extra push against running away, goes away. That asymmetry is exactly what made the term non-potential.

### 2.3 Facts used for sizing the gate and held eval

- **v7 live place sd ≈ 1.20.** From n=2,294 with SE 0.025 (`review_2026-10-31/tank_evidence.json`). At n=200 the unpaired SE is ≈ 0.085 places, and pairing lowers it.
- **One sim match takes 1.0–1.6 s**; one train round takes 1.82 s (v8.11 log L1389–1402). A 40k-round run is about 20 h.
- **Held eval is too small to rank checkpoints.** `train.py::held_league` (L4155) plays `--eval-rounds 3` four-net matches plus `--scripted-tables 3` tables of [net, v5, v6, net′] (`scripted_plans` L4122). That is **4–5 matches per net**, on the **same seeds every check** (`Random(seed + 10007)`). `tip.json` = the best of 50 late readings (mean 0.906, best 0.25 = round 77,600). Live was 3.375 (review §2.5).
- **MAIN v7 bytes are available to drop in.** Git blob `023fa633` (sha256 `f3cc65aa0dbb…`, the MAIN v7 hash) was introduced in `4637a5b` and shipped on `main` in `922598a`. It is 38,272 bytes with `const LOADOUT = 'shield'`. `frozen/v5.js` and `frozen/v6.js` already run in-sim through QuickJS the same way (`frozen/PROVENANCE.md`).

---

## 3. Reward walk (term by term): v8.12 locked vs v8.12a proposed

Sources: `reward.py`, `constants.py`, `sim.py` v8.12 tick block (L2735–2755), `INTENT_v8_12.md`.

| Trunk | Term | v8.12 (locked) | v8.12a | Why |
| --- | --- | --- | --- | --- |
| move | Star pickup | +6 | **keep** | Correct direction; it only matters once stars are reached (R1/R2) |
| move | Active-star share | +3 | **keep** | Same |
| move | Path | +α(d′)/cell closed, −β(d′)/cell opened, Δ-only, no wave cap | **Φ(d′) − Φ(d)**, Φ(d) = −α0·e^γ·(d_max/γ)·(1 − e^{−γd/d_max}), slope α0 past d_max; α0 = 0.04 (warm 0.16 → 0.04 as now); β0 unused. Re-baseline, with no pay, when the target key changes; a pickup tick pays the arrival step at d = 0 | §2.2 |
| move | Idle | −0.05 when alive, off grass, and path pay ≤ 0 | −0.05 when alive, off grass, and **d′ is not a new best distance for the current target key** | §2.2: otherwise a dither cycle (−0.05) beats standing still (−0.10) |
| move | Grass streak | 0.5 − 0.5·e^{t/50} per tick, unbounded | **max(0.5 − 0.5·e^{t/50}, −0.5)** | §2.1 |
| move | Life stepped / invalid / repair kit / empty wave | −0.25/−0.75/−1 · −0.5 · +(2.5 − hp) · −1 | **keep** | No evidence against |
| shoot | Kill / own ricochet / rival-hit chip | +3 / −3 / none | **keep** | No evidence against |
| shoot | Break / break with enemy in sight | +0.01 / −0.02 | **keep** | Follows the n=8 break-farm finding; untested, so measure it in the pilot |
| ability | Idle | −0.2·e^{t/50} per tick, unbounded | **max(−0.2·e^{t/50}, −0.5)** | §2.1 |
| ability | Active | −2 once on the cast tick; +6 per star, +3 per kill while the effect is up | **keep** | — |

Every change is to a shaping term. No terminal or rank term changes.

---

## 4. Change list (exact files and functions)

All on `train/tank-v8.12` (as v8.12a) under `tank/v8/`. Line numbers are `e510bbb9`'s.

### TK-M1: grass floor (must) [amends lock: keep-list "grass idle"]

| File / function | Change |
| --- | --- |
| `constants.py` | new `V812A_GRASS_FLOOR = -0.5` |
| `reward.py::grass_idle_pay` L521–530 | return `max(coef − coef·exp(t/τ), V812A_GRASS_FLOOR)` when the sheet is v812a. Same sign (≤ 0 for t ≥ 1); value unchanged for t ≤ 34. Guard `exp` against overflow: compute only while t ≤ the binding tick, else return the floor. |
| `sim.py` L2746–2750 | no change (calls the function) |

**Why:** §2.1 and review §2.4 (a). The minimum grass row is −5.7 × 10¹¹, and the worst PPO update is round 31,600 (ev −3,819.7, v_loss 1.5 × 10¹⁴).

**Falsifier:** if a v8.12a pilot shows the same ev < −1 count as v8.11 (26 of the sampled updates) with no grass row below −600, the explosions had another cause. Look at value scale or the ability term.

### TK-M2: ability idle floor (must) [amends lock: keep-list "ability idle"]

| File / function | Change |
| --- | --- |
| `constants.py` | new `V812A_ABILITY_IDLE_FLOOR = -0.5` |
| `reward.py::v811_ability_idle` L533–537 | return `max(coef·exp(t/τ), V812A_ABILITY_IDLE_FLOOR)`, with the same overflow guard |

**Why:** the term is −32,551 per tick at t = 600 (review §2.4 (a)). It has not exploded yet only because tanks cast regularly.

**Falsifier:** none needed. It changes 0% of observed rows (§2.1) and removes a latent overflow.

### TK-M3: potential-based path (must) [amends lock: Term P′ β(d), keep-list idle exemption]

| File / function | Change |
| --- | --- |
| `reward.py` new `v812a_path_phi(d, alpha0, gamma, d_max)` | Φ as in §3. It has the same per-cell slope as the locked α(d) (0.109 at d = 0, 0.04 at d = 40). Reference implementation: `traces/pretrain_2026-10-31/potential_path.py::phi`. |
| `reward.py` new `v812a_path_shaping(d0, d1, alpha0)` | `Φ(d1) − Φ(d0)`. `v812_path_shaping` is kept for `--curriculum v812`. |
| `sim.py::_v812_path_pay` L875–891 | Store the mark together with a per-tank copy of the target key `(open_version, v89_path_targets())` (the same key `_v89_path_grid` L788–794 caches on). Rules, in order: (1) **own pickup this tick**: pay the arrival step `Φ(0) − Φ(mark)`, progressed = true, then clear the mark so the next tick baselines; (2) **key changed** since the last tick (spawn, another tank's pickup, wall opened): re-baseline mark = best = d_now, pay 0, progressed = false; (3) otherwise pay `Φ(d_now) − Φ(mark)`, with progressed = `d_now < best`, then best = min(best, d_now). Return `(pay, progressed)`. |
| `sim.py::_v89_reward_dist` L806–816 | Generalise the existing last-star rule to *any* own pickup this tick (d = 0 for the pay). Today only the last live star counts as an arrival. |
| `sim.py::_v89_note_path` L818–829 | Docstring and behaviour: a star spawn, another tank's pickup, or a wall opening re-baselines instead of being "left alone". |
| `sim.py` L2752 idle rule | `if t.alive and not on_grass and path <= 0.0` → `if t.alive and not on_grass and not progressed` |
| `train.py` warm schedule | unchanged: α0 0.16 → 0.04 over rounds 1–4,000 now scales Φ. β0 is no longer read on v812a. |

**Why:**
- Review §2.4 (b): the warm dither cycle earns +0.122 per 2 ticks.
- Review §2.4 (c): target switches are booked as movement, −0.77 to −7.91.
- §2.2: the proposed term keeps 98.8% of the shipped pull from 10 cells (0.962 vs 0.974), and both exploits go to 0.

**Falsifier** (review T2): in a 4k-round warm A/B, count away-then-back pairs at d ≤ 11 per match. If shipped α/β does not show more of them than Φ, the cycle was not being exploited; keep Φ as a correctness fix. If stars/match in the Φ arm falls below the α/β arm by more than 2 SE, the asymmetric push mattered. Revisit with a potential that has a steeper slope instead of an asymmetric β.

### TK-M4: tests (must)

New cases in `tests/test_v8.py`:

1. `grass_idle_pay(t) ≥ −0.5` and finite for t ∈ [1, 10⁵]; unchanged for t ≤ 34.
2. `v811_ability_idle` the same, with a floor of −0.5 binding at t = 46.
3. For d ∈ 0..41 and α0 ∈ {0.04, 0.16}: `v812a_path_shaping(d, d+1) + v812a_path_shaping(d+1, d) == 0`.
4. A sim scenario: a star spawn, another tank's pickup, or a wall break pays 0 path to a stationary tank.
5. An own pickup pays exactly `−Φ(d_prev)` on the pickup tick and 0 on the next tick.
6. A 2-tick dither costs the same as 2 ticks standing still (−0.10).
7. Approach D → 0 is within 2% of the shipped Σα for D ∈ {5, 10, 20, 40}.
8. The `frozen/v7.js` hash test (TK-M5).

`python3 -m unittest tank.v8.tests.test_v8` must exit 0 (lock HARD-BLOCK 6).

### TK-M5: MAIN v7 as a frozen teacher (must)

| File | Change |
| --- | --- |
| `frozen/v7.js` | byte copy of git blob `023fa6331b9e9e60757872064ca9b2305a032056` (sha256 `f3cc65aa0dbbf4b28d515fa241bfc7f93cda75b17bf316ebe2a6690ef8671719`; commit `4637a5b`, shipped `922598a`) |
| `frozen/PROVENANCE.md` | new row: v7, "v6 star-farm + ring exit / safe repair", shield, commit, blob, sha256 |
| `constants.py` | `V812A_V7 = 6`; `V812A_POOL = (0, 1, 2, 3, V810_V5, V810_V6, V812A_V7)` |
| `train.py::_v810_league` L505–529 (or a new `_v812a_league`) | teachers dict gains `V812A_V7: ("v7", "shield", "v7.js")` |
| `train.py::scripted_plans` L4122 | v812a scripted tables are [net, v7, v5, v6] |

`tank/runscript.js` is not modified; this is a copy into the train branch's frozen pool, the same pattern as v5/v6.

**Why:** v7 is the live bar (2.435, 6.01 stars, n=2,294). v8.11 never trained or evaluated against it.

**Falsifier (sim fidelity):** in 200 sim matches of [v7, v5, v6, v7], v7 should collect stars at a rate comparable to live (≈ 6/match) and not finish last on average. If the sim v7 is far from its live numbers, the sim is not a faithful proxy, and TK-M6 is not meaningful until that is fixed.

### TK-M6: paired sim gate vs v7 (must, before any TEST tip)

| File / function | Change |
| --- | --- |
| new `tank/v8/gate_v7.py` (or `train.py --gate-v7 N`) | For each seed s in a held seed set (disjoint from training and held-eval seeds) and each of 4 seat rotations: match A = [cand, v7, v5, v6]; match B = the same seed and seats with cand replaced by a second v7. Metric: Δ = place_A(cand) − place_B(v7 in that seat), tie-shared, 1-indexed. |
| Pass | n ≥ 200 seeds × 4 rotations. **mean Δ + 1.645·SE < 0** (the candidate places better than v7 in its seat). Also report 1-vs-3 [cand, v7, v7, v7] mean place, stars/match and kills/match. |
| Calibration runs | (a) v7 vs itself: Δ ≡ 0. (b) The v8.11 TEST tip `net_00` r77600 (live 3.375) must **fail**. |

**Why:** review T4/T5. Held readings of 4–6 matches picked a tip that went 3.375 live. 200 × 4 matches puts the SE near 0.04–0.085 places (§2.3).

**Falsifier:** if the v8.11 TEST tip passes the gate, the gate is miscalibrated against live. Do not use it to tip.

### TK-M7: held eval and pick (must)

| File / function | v8.12 | v8.12a |
| --- | --- | --- |
| `train.py::apply_defaults` L1688–1691 | `eval_rounds` 3, `scripted_tables` 3 (4–5 matches per net) | `--eval-rounds 20 --scripted-tables 80` → **40 matches per net per reading** (20 four-net matches + 20 scripted [net, v7, v5, v6] tables; `scripted_plans` assigns tables round-robin over the 4 nets, so 80 tables = 20 per net) |
| `train.py::metric_key` / `metric_improved` L3897–3907 | lowest `checkpoint_score` of one reading | lowest **upper bound** `checkpoint_score + 1.645·SE(place)` (SE from the 40 per-match places). `checkpoint_score` (L3836) formula unchanged. |
| tip write (`tip.json`, L4007) | the best reading | before writing, **re-score the pick on 40 fresh-seed matches**; write both the selection and the fresh reading. TK-M6 then runs on the pick. |

**Cost:** 100 matches per reading × ~1.3 s ≈ 130 s. `v812_eval_due` (L1518) gives 56 nets-block readings plus 40 late readings, about 3.5 h, roughly +17% on a 20 h run. If that is too much, keep 40 per net in the late block (the only block that may tip) and use `--eval-rounds 10 --scripted-tables 40` (20 per net) in the nets block: about 2.4 h, roughly +12%.

**Why:** review §2.5. Late readings had mean 0.906 and sd 0.334; the tip was 0.25, a max over 50 small readings; live came in at 3.375.

**Falsifier** (review T4): if the pick's fresh-seed reading stays within 0.1 of its selection reading, selection bias is small at this n.

### TK-R1: behaviour-clone teachers before RL (strongly recommended) [amends lock: paradigm]

| File / function | Change |
| --- | --- |
| new `tank/v8/bc.py` | Roll out [v5, v6, v7, v7] and [v5, v6, v7, net] in-sim. Record per tick: features (the same 348-d `features.py` vector the nets see), masks, and the teacher's **realised** per-tick action (moved direction or wait, turret after the tick, fired, cast, bombed). Use the realised action, not the returned command list, because a JS queue can span ticks. About 1,000 matches ≈ 20 min ≈ 3–4M teacher ticks. |
| `actions.py` new `heads_from_realised(obs, prev_obs)` | inverse of `commands_from_heads` (L199–272) for move / aim / fire / cast / bomb |
| `bc.py` loss | masked cross-entropy per head into the move / shoot / ability trunks; the value heads are fit to teacher returns under the v8.12a reward |
| `train.py` | new `--bc-init PATH`, which loads BC weights into all 4 nets. New `--bc-kl0 0.1`: add `β_t·KL(π_θ ‖ π_BC)` per trunk to the PPO loss, with β_t annealed linearly to 0 by round 8,000. |
| Gate before RL | (a) round-trip parity: `commands_from_heads(heads_from_realised(·))` reproduces the teacher's realised step on ≥ 95% of ticks. (b) The BC policy in sim vs [v5, v6, v7] collects ≥ 3 stars/match (v7 live 6.01). |

**Why:**
- Review §2.2 / T3: in 80k rounds of self-play the nets never found stars (≤ 0.081/match).
- The teachers are the only star collectors (10.7–15.3/match), and today they are opponents only.
- Tripling the star reward cannot help a term that is almost never sampled (review §2.4 (d)).

**Falsifier** (review T3): if BC-initialised nets are still below 1 star/match after 4k RL rounds, the deficit is not exploration. Audit feature and action parity for pickups instead.

### TK-R2: teachers seated from round 1 (strongly recommended) [amends lock: Term C′]

| File / function | Change |
| --- | --- |
| `train.py::v812_seating` L1531–1546 → new `v812a_seating` | Warm and nets blocks: even rounds are the 4 nets; odd rounds walk a balanced 4-of-7 cycle over {nets, v5, v6, v7} (35 combinations). Late block: 4-of-7 every round. Seat rotation as now. |

**Why:** in v8.11, teachers sat in only the last 12.5% of rounds, and the nets' star rate there was 0.009. v8.12 locks the same late-only 20%.

**Falsifier:** if, by round 8,000, nets' stars/match in teacher rounds is not above nets-only rounds by more than 2 SE, seating alone does not teach. R1 is then the only lever, and R2 can revert to the locked C′.

### TK-O1 / O2 / O3 (optional)

- **TK-O1 counters**, every 100 rounds in the train log (RULES §9): per-net stars/match, away-then-back pairs at d ≤ 11, path re-baselines, grass and ability floor hits, path pay sum, break and break-in-sight counts.
- **TK-O2 pilot:** run rounds 1–4,000 of v8.12a (about 2 h) and read the counters before `--full`. Expect stars/match above v8.11 warm's 0.037, no ev < −1 rows, and dither pairs ≤ the α/β arm. If R1 is approved, the pilot starts from BC. The 2026-11-03 pilot finished this block. Today's trainer cannot carry its export into round 4001, so the following `--full` is a cold start. The standing requirement is [section 5b](#5b-continue-from-an-exported-net-jacky-2026-11-03).
- **TK-O3:** regenerate `exports/summary.json`, which still describes v8.9.

### TK-K1: keep

The star scale (+6 pickup / +6 active / +3 share) and the break dial (+0.01, −0.02 in sight) stay as locked. They are reasonable and follow the n=8 live dig. They have no training evidence for or against yet, and TK-O1's counters will provide it.

---

## 5. Gates before `--full` and before any tip

| Stage | Gate |
| --- | --- |
| Before `--full` | M1–M5 implemented, M4 tests pass, the TK-M5 sim-fidelity check is OK, TK-O2 pilot counters read, Jacky cold |
| Before a TEST tip | `tip.json` from TK-M7 (fresh-seed re-score recorded), **TK-M6 gate pass** (LCB90 Δ < 0 vs v7 at n ≥ 200 × 4), Jacky tip-go. Late TEST only. |
| After a TEST tip | TEST n ≥ 50 live matches, mean place with SE against v7's 2.435 (review T5). MAIN stays v7 until then. |

## 5b. Continue from an exported net (Jacky 2026-11-03)

Standing requirement. Not one of the approved M/R rows above, and not a change to the locked reward. Not built.

Jacky, ~10:05 HKT: "I will restart this time. In the future, document that we should need a restart from an existing net feature."

`v812a-pilot-139954` finished path-warm (`warmup_ran=4000/4000`, `rounds_ran=4000/4000`). The run exported `net_00`–`net_03` (`.js` and `.weights.json`) under `runs/v812a-pilot-139954/train/`. Warm writes no `checkpoints/last` and no Adam. The done line names `checkpoints/last` anyway. `best.js` is net_00 (shield, sha256 prefix `a4611b41e1811131`) because `best_round` is None and an empty held report selects index 0. There is no `--load-export` and no `--start-round`.

This 40k does not load that export. Jacky cold-restarts with `BC_GATE=warn sbatch tank/v8/train.sbatch`: a new clone, then rounds 1–40000. Do not tip the warm files. MAIN stays v7.

**Later tank trains must continue from an existing exported net set at the curriculum boundary.** After path-warm that round is **4001**, the first nets-only round. Cold BC plus round 1 remains how a new run starts. It does not join a finished warm to the 28k block.

First cut (weights only):

- Load the four `net_XX.weights.json` files (`state` is `export_state`; the `.js` is the same weights for the platform). Seat order is shield, boost, pierce, cloak. Also accept `checkpoints/last/net_XX.pt` when a run past path-warm actually wrote it.
- Start the curriculum clock at round 4001. LR, entropy, path pair, seating, and BC β are the v8.12a values for that round (`round 4001/40000`, train-LR cold start, `seating=teachers-4of7`). If `summary.json` is present, the start round is `rounds_ran + 1`.
- New Adam. Warm does not save moments, and round 4001 already cold-starts the train learning rate.
- The KL reference, if β is still on, is the `bc.pt` those weights were trained against. A new clone must not replace the four nets.
- Check sha256 against each file. Do not write `tip.json` from a warm export.

Restoring Adam or a mid-block crash is later work. The full note lives in `docs/tank/v8/TRAINING.md` on PR #111.

## 6. Open questions for Jacky

1. **Amend v8.12 in place (as v8.12a) or cut v8.13?** The content is the same either way. In-place keeps the `v812` sheet as the locked ablation.
2. **Grass floor −0.5 or −0.25?** −0.5 leaves ≥ 93.5% of observed matches unchanged. −0.25 makes long camps half as costly and leaves ≥ 82.4% unchanged.
3. **R1 (BC) now, or fixes-only first?** Fixes-only (M1–M7) is lower risk but on the v8.11 evidence will probably produce another star-blind net. R1 is the change that targets the star failure directly.

## Appendix: reproduce

```bash
git fetch origin train/tank-v8.11-261026-results train/tank-v8.12
mkdir -p /tmp/t811r /tmp/t812
git archive origin/train/tank-v8.11-261026-results tank/v8/exports/logs | tar -x -C /tmp/t811r
git archive origin/train/tank-v8.12 tank/v8 | tar -x -C /tmp/t812
D=docs/tank/traces/pretrain_2026-10-31
python3 $D/grass_ability_caps.py /tmp/t811r/tank/v8/exports/logs/train_20261023_102655Z.txt /tmp/t812 $D/grass_ability_caps.json
python3 $D/potential_path.py /tmp/t812 $D/potential_path.json
git cat-file -p 023fa6331b9e9e60757872064ca9b2305a032056 | sha256sum   # f3cc65aa0dbb… = MAIN v7
```
