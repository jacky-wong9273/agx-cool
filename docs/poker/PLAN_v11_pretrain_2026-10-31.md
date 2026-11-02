# Poker v11 pre-train plan: INTENT, DESIGN, reward walk (2026-10-31)

**Status: APPROVED and IMPLEMENTED (2026-11-01).** Jacky GO on this PR @ `f6ab4f5`: "Approved, follow Claude recommendations and implement the training". Locked as `docs/poker/INTENT_v11.md` and `docs/poker/DESIGN_v11.md`. Code is on [PR #110](https://github.com/jacky-wong9273/agx-cool/pull/110) into `train/poker-v11`: M1–M7 done; O1 is opt-in (pilot arm A3); O2 is not implemented; H1–H3 are held or kept. No job has started: the build VM has no GPU or Slurm. Nothing is tipped. `poker/runscript.js` is untouched. MAIN v10 stays live.

*Original proposal status:* proposal for Jacky's review, nothing implemented.

Builds on [REVIEW_training_paradigm_reward_2026-10-31.md](../REVIEW_training_paradigm_reward_2026-10-31.md) (§1, suggestions P1–P6). New evidence for this plan is in [`traces/pretrain_2026-10-31/`](traces/pretrain_2026-10-31/), with each script next to its JSON output. Code references are `train/poker-v10` @ `b8fc33d7`.

Units: platform mbb/hand (chips × 10, BB = 100) unless marked "trainer units".

## Approve / reject checklist

| ID | Change | Order | Jacky |
| --- | --- | --- | --- |
| V11-M1 | New branch `train/poker-v11`, folder `poker/v11` (copy of v10 source) | must, before train | ☐ |
| V11-M2 | Pick snapshots with a duplicate panel score instead of the 200-hand best3 key | must | ☐ |
| V11-M3 | Pin MAIN v10 in the frozen pool; refresh the rest of the pool from the panel | must | ☐ |
| V11-M4 | Fix the 100× mbb unit; rescale the PFSP and spike thresholds with it | must | ☐ |
| V11-M5 | Behaviour report on every panel eval; premium-fold = 0 as a hard gate | must | ☐ |
| V11-M6 | Commit the train log, `eval.csv` and a new `panel.csv` | must | ☐ |
| V11-M7 | 3-arm PPO batch pilot (2M table-hands each) before `--full` | must-run, before full | ☐ |
| V11-O1 | Start the 6 nets from v10 nets (mixed set) instead of Gaussian | optional | ☐ |
| V11-O2 | Seat a share of tables as 1 learnable + 5 frozen | optional, pilot first | ☐ |
| V11-H1 | **Do not** add anti-war levers, reward caps, SPR jam cap, or heat | hold | ☐ agree |
| V11-H2 | **Do not** trim big hands out of the selection metric | hold | ☐ agree |
| V11-H3 | **Keep** R1–R3, aux bonuses, terminal reward, escalators, GRU/features | keep | ☐ agree |

---

## 1. Intent

v10 is a real live improvement: +807 mbb/hand, n=435, 95% CI +569 to +1,045, versus v9 at −52.7 (review §1.2). The v10 *learning loop* also works: nets kept improving against the pool for 20M hands (review §1.4 point 4). What failed was around the loop:

- the **snapshot pick**, a 200-hand fixed-deal self-play key that measures seat luck;
- a **frozen pool that stopped changing** at 770k hands;
- **18 decisions per PPO update** per net;
- a **100× unit error** in every trainer mbb.

So v11 is a *selection, pool, and sample* revision. The reward function stays the v10 one. DIG_v11's draft direction was anti-war levers aimed at the fat tail. The evidence below says those levers would cut the hands that make the money live, so they stay on HOLD until a per-hand live export exists (V11-H1).

v11 succeeds if a v11 net beats MAIN v10 on a fresh-seed duplicate panel with a paired 90% lower bound above 0, keeps live-safe behaviour (0 premium folds, 0 illegal actions), and then beats MAIN's same-window mean in a TEST soft-watch at n ≥ 100. Only after that would a MAIN tip be considered, on Jacky's GO.

## 2. New evidence behind this plan

### 2.1 The duplicate panel is stable enough to select on

This passes the falsifier set for P1 in the review. `panel_stability.py` re-ran all 25 candidates on a second, fully independent seed set (`replicate_seedset.py`, seeds +7777, 3,000 deals × 6 seat rotations per panel). Output is in `panel_stability.json` and `replicate_seedset_results.json`.

| Panel | Spearman, run 1 vs run 2 (24 trained nets) | Top-3 overlap | sd of (run1 − run2)/SE |
| --- | --- | --- | --- |
| 5×H1-v7 | **0.970** | 2 / 3 | 0.49 |
| mixed5 | **0.959** | 3 / 3 | 0.82 |
| composite (mean of the two) | **0.978** | 3 / 3 | 0.71 |
| *v10 best3 key vs run 2* | *0.02 / 0.17 / 0.14* | — | — |

The review's falsifier was "Spearman < 0.5 means the panel is unstable". The measured value is 0.96–0.98. The per-candidate differences between runs are within their SEs, and the z sd is below 1, so the duplicate SE is if anything conservative.

**How many deals a screen needs.** Random subsets of run 1 were scored against run 2 as ground truth, 400 bootstrap draws (`screen_size` in the JSON). On 5×H1-v7, where the top two candidates are only 212 mbb apart:

| Deals per candidate | Picks the true #1 | True #1 in screen top 5 | Mean regret of the pick |
| --- | --- | --- | --- |
| 200 (≈ v10 best3 size) | 47% | 91% | 227 mbb |
| **500** | 76% | **99.3%** | 93 mbb |
| 1,000 | 96.5% | 100% | 12 mbb |
| **3,000** | 100% | 100% | 0 |

That gives the V11-M2 design: **screen at 500 deals, then confirm the top 5 at 3,000.**

### 2.2 Late training turned the nets into push/fold bots, and their edge is all in committed hands

`behaviour_profile.py` replays the same duplicate deals (3,000 per panel) and tags each candidate hand. Its per-hand deltas match the run-1 arrays exactly. "Committed" means the candidate left ≤ 1 BB behind after its own action, whether by the all-in class, a max-size raise, or a call for its stack. Output: `behaviour_profile.json`.

| Candidate | VPIP / PFR, 5×H1-v7 | Committed per VPIP, H1-v7 / mixed5 | mixed5 mbb from committed / other hands | 5×H1-v7 committed / other |
| --- | --- | --- | --- | --- |
| **LIVE** `net3_h505000` | **25.1 / 23.8** | 11% / 41% | +1,234 ± 223 / **+425 ± 32** | −940 / +360 |
| `net3_h770000` | 17.9 / 17.9 | 20% / 51% | +1,770 / +143 | −664 / +145 |
| `net2_h7755000` | 48.7 / 48.0 | 11% / 23% | +1,931 / +638 | −643 / +530 |
| `latest_net0` (20M) | 32.3 / 29.3 | 88% / 93% | +4,928 / **−109** | −881 / −74 |
| `latest_net2` (20M) | 49.8 / 41.7 | 57% / 67% | +5,813 / +126 | −957 / +544 |
| `latest_net3` (20M) | 17.1 / 17.1 | 75% / 89% | +1,888 / +10 | −356 / −31 |
| `latest_net1` (20M) | 16.3 / 11.8 | 79% / 89% | +1,209 / −44 | −545 / −33 |

What this shows:

1. **The offline profile is calibrated for LIVE.** Offline VPIP/PFR is 25.1/23.8, against 24.8/24.4 live (n=435). Premium first-action folds are 0 offline and 0/2,640 live.
2. **After 20M hands, most of the money is in committed hands.** Five of the six 20M nets commit 77–93% of their voluntary hands on mixed5, against 41% for LIVE. Their non-committed hands earn about 0 (−109 to +126 mbb), where LIVE earns +425 ± 32. Committed hands carry 98–104% of each 20M net's mixed5 total. `latest_net2` keeps more postflop play (57–67% committed) but has the same split.
3. **Committed hands lose against H1-v7 for all 9 profiled candidates** (−356 to −957), yet they are where the mixed5 profit comes from (+1,040 to +5,813). That is the review's "the tail cuts both ways", now at hand level offline.
4. **One 20M net fails the live premium gate.** `latest_net1` folds QQ+/AK on its first action 2 times out of 454 on mixed5. The v10 pick has no premium-fold check; the trainer only logs `premium_allin_rate` / `premium_raise_rate` (AA/KK/QQ) over training decisions.

**Consequence.** A v11 run that starts from the 20M nets, or simply trains longer against the same pool, will probably push further toward push/fold. Nobody knows yet whether push/fold earns more or less than LIVE's style in the live field. That is a TEST question (review P2), so v11 reports style on every eval (V11-M5) and selects on strength without forcing a style.

### 2.3 The frozen pool was static for 19.2M of 20M hands, and PFSP was nearly uniform

`pool_composition.py` recomputes the final PFSP weights from `latest.pt` with the run's own args (`train.py` L733–737). Output: `pool_composition.json`.

- **The pool stopped changing at 770k hands.** All 39 `best:` ids that ever entered come from hands ≤ 770k. The final three are all net3 (`h505000`, `h570000`, `h770000`), each seated for 15.2–15.4M hands. Since the best3 key is slot luck (review §1.4), net3's lucky slot froze the pool.
- **PFSP did not prioritise anything.** Learnables beat every frozen id on average (+73 to +1,874 platform mbb at those tables), so the `max(0, −mean_mbb)` term is 0 everywhere. Weights are `0.05 + loss_rate` = 0.348–0.384. Escalators sit at their 0.40 floor.
- **Escalator exposure is high.** Escalators are 35.6% of frozen seats. 67.6% of learnable seat-hands have at least one escalator tablemate. 45.5% of tablemates are other learnables (self-play). The pair shuffle in `league.py::pair_tables` puts 2.73 frozen and 2.27 learnable tablemates around each learnable seat, on average.

Push/fold is a good response to escalators (esc3 3-bets 28% facing an open; esc5 jams 45% facing a 4bet). The live tail suggests the live field also commits loosely, so this is not obviously wrong. It is, however, the likely driver of the style drift in §2.2. V11-H3 keeps the escalator weights for now, for that reason.

### 2.4 Correction to the review's batch-size example (P4)

P4 suggested "e.g. `--tables 64 --accum 8`" to reach ≥ 1,024 decisions per net per update. That arithmetic is wrong. Per-net decisions per update are (tables × accum / 2) seat-hands × 1.14 decisions per seat-hand (68,311,956 / 60M), so 64 × 8 gives about **291**. Reaching ≥ 1,024 needs tables × accum ≥ 1,800, for example `--tables 128 --accum 16` (≈ 1,165). V11-M7 uses the corrected numbers.

---

## 3. Reward walk (term by term): v10 vs v11

Sources: `poker/v10/tables.py::learnable_returns`, `reward_xform.py`, `train.py` L94–155, `DESIGN.md`.

| Term | v10 | v11 | Why |
| --- | --- | --- | --- |
| Terminal reward | raw chip delta / `--reward-scale` 1000, on the hand's last decision | **keep** | Live +807; committed hands are 74% of LIVE's mixed5 EV (§2.2) |
| R1 ordinary fold | −0.02 | **keep** | Foldbot fix holds: VPIP 24.8, premium folds 0/2,640 live |
| R2 fold when check is free | −0.20 | **keep** | Same |
| R3 check | +0.01 | **keep** | Same |
| Check-back aux / call-down aux / size aux | 0.02 / 0.02 / 0.03, annealed to 1/5 | **keep** | No evidence either way; changing them would confound V11-M2/M7 |
| Reward cap, SPR jam cap | off (0 / 0) | **keep off** | They clamp exactly the committed hands that earn the money (§2.2, review §1.2) |
| Heat fold bias | off (0) | **keep off** | Same |
| γ / λ / PPO clip / epochs | 1 / 0.95 / 0.2 / 3 | **keep** | Episode = hand; no evidence against |
| Entropy / ε / temperature schedule | 0.02→0.008 / 0.15→0.05 / 1.3→1.0 | **keep** | Foldbot guard |
| `fold_dist_abort` | after 5M, `dist[f] ≥ 0.85` × 3 | **keep** | Fail-closed guard |
| Advantage normalisation | standardised per net over each update (~18 decisions) | **decided by V11-M7 pilot** | Review §1.5 |
| Logged / PFSP / spike mbb | `delta / 10` (100× too small) | `delta × 10` (**logging and thresholds only**) | V11-M4. The GAE target never used `raw_mbb`, so learning is unchanged |

**Net effect on the reward the optimizer sees: none.** Every v11 change is in selection, the pool, sample size, or logging.

---

## 4. Change list (exact files and functions)

All paths are on the future `train/poker-v11` branch under `poker/v11/`, copied from `train/poker-v10` @ `b8fc33d7` `poker/v10/`. Line numbers are v10's.

### V11-M1: branch and folder (must, first)

| What | Detail |
| --- | --- |
| Branch | `train/poker-v11` from `train/poker-v10` @ `b8fc33d7`. RULES §7: one train branch per revision, this paradigm only. |
| Folder | `poker/v11/`: copy every `.py`, `train.sbatch`, `slurm_train_body.sh`, `DESIGN.md`, `README.md` and the `frozen/` pool from `poker/v10/`. `poker/v10/` is not edited. RULES §8. |
| Frozen additions | `frozen/v10_live_net3_h505000.pt` (copy of `runs/full_4080_v10_rnnfold/snapshots/net3_h505000_mbb+96.pt`, the MAIN v10 net, with sha256 recorded in a `frozen/PROVENANCE.md`). Optionally `frozen/v10_h20m_net{0..5}.pt` extracted from `latest.pt` `nets` (needed by V11-O1). |
| Version | `train.py` L662 header print `VERSION=v10` → `VERSION=v11` (and the L3 docstring); the `"version": "v10"` fields at L327, L540 and L643 (`write_best3`) → `"v11"`. The first log line names the version (RULES §9). |
| Not touched | `poker/runscript.js`, `main`, MAIN account. |

**Why:** RULES §7–8. **Falsifier:** none; this is structure.

### V11-M2: duplicate panel selection replaces the best3 key (must)

| File / function | v10 | v11 semantic |
| --- | --- | --- |
| new `panel_eval.py` | — | Port of `review_2026-10-31/offline_rescore.py`: `FixedRng`, `make_deals(panel, n, seed)`, `run_panel` (6 seat rotations per deal, all actors greedy), plus `paired(cand, ref)` → mean, SE, LCB90 = mean − 1.645·SE over per-deal differences, and `behaviour(...)` from `behaviour_profile.py`. |
| Panels | — | `h1v7x5`, `v8x5`, `v10x5` (5 × MAIN v10), `mixed5` (5 distinct of {h1v7, esc3, esc4, esc5, v8, discrete_v1}). `discrete_v1x5` and `esc*x5` are logged as diagnostics only. |
| **Selection metric** | best3 key = per-net mean of 200 fixed-deal greedy self-play hands, `random.Random(777)` (`train.py::greedy_selfplay` L593–601, `scores_from` L580–590) | **composite = mean over the 4 panels of the paired mean (candidate − MAIN v10) on the same deals**, in platform mbb. Rank by **LCB90** of the composite (SE combined from per-panel paired SEs). |
| Sample size | 200 hands, the same deals at every eval | **Screen:** 500 deals × 6 rotations per panel on **fresh** seeds each eval (`--panel-seed` + eval index). **Confirm:** any net whose screen composite is within 2 SE of the current k-th best is re-scored at **3,000 deals** on a fixed confirm seed set, disjoint from all screen seeds. Confirm scores are comparable across the run. |
| Cadence | `--greedy-every 5000` | `--panel-every 250000` table-hands, about 80 evals per 20M run. Estimated ≤ 2 h of single-core CPU per run: offline throughput is ~3,000–3,600 hands/s/core. A screen is 84,000 hands (6 nets + the MAIN reference × 4 panels × 3,000), about 28 s per eval; confirming ≤ 2 nets is ≤ 48 s per eval. Parallel workers allowed. |
| `consider` L619–638, `league.py::global_best` L143, `spike_reason` L128–140 | top-3 per net by self-play key; spike gate on `--spike-mbb 80` (trainer units) | global top-k (k = 3) by **confirm LCB90**. Spike gate removed. `--spike-min-hands 50000` kept as the minimum before anything can enter. |
| `write_best3` L641 | key, hands, league-mean `vs_*` | per entry: `platform_mbb` and SE per panel, composite, LCB90, `n_deals`, seed ids, behaviour block. `vs_*` league means are dropped, since they were not per-net (review §1.5). File name `best3.json` kept for tooling. |
| `greedy_baseline` L604–616 | 60 hands, fixed seeds 9101–9103 | removed; the panels replace it. |

**Why:**
- The best3 key's rank correlation with real strength is 0.02 to 0.17 (§2.1; review §1.4 points 1–3, slot luck +14.5 vs −38.5).
- The panel replicates at Spearman 0.96–0.98 (§2.1).
- At 500 screen deals, the true #1 is in the top 5 99.3% of the time (§2.1).

**Falsifier:**
1. At the first 2M of the pilot (V11-M7), re-score the confirm top 3 on a third fresh seed set. If the confirm ranking's Spearman with that set is < 0.5, or the confirm-to-fresh drop exceeds 2 SE on average, the in-trainer panel is overfitting its confirm seeds. In that case enlarge or rotate the confirm set.
2. The `v10x5` panel is new and unmeasured. If its run-to-run Spearman is < 0.5 on the pilot, drop it from the composite.

### V11-M3: frozen pool (must)

| File / function | v10 | v11 semantic |
| --- | --- | --- |
| `train.py` pool setup L217–313, `refresh_best` L303 | `h1v7`, esc3/4/5, `v8`, `discrete_v1`, plus `best:` top-3 by best3 key, which froze at 770k | Same base ids, plus **`v10_live` pinned permanently** (MAIN v10). `best:` ids are the top 3 by confirm LCB90 (V11-M2), so the pool refreshes whenever a stronger snapshot is confirmed. |
| `pfsp_weight` / `adjust_escalator_weights` | floor 0.05, power 1, escalator floor 0.40 / cap 1.50 | unchanged formula, with units per V11-M4 |

**Why:**
- The v10 pool was static for 19.2M hands. MAIN v10 entered only by luck, as `best:net3_h505000` (§2.3).
- v11's job is to beat MAIN v10, so MAIN v10 must stay in the pool.

**Falsifier:** if `best:` ids still stop changing before 25% of the run while the panel composite of the live nets keeps rising, the refresh rule is too strict. Lower the confirm threshold.

### V11-M4: unit fix (must)

| File / function | v10 | v11 |
| --- | --- | --- |
| `reward_xform.py::raw_mbb` L37–39 | `delta / 10` | `delta * 10`, docstring "mbb = delta × 10" |
| `league.py::observe_table` L120 | `mbb = d / 10.0` | `d * 10.0` |
| `train.py::scores_from` L585 | `delta[s] / 10.0` | removed with `greedy_selfplay` (V11-M2) |
| `--pfsp-mbb-scale` | 100 | **10,000** (×100, so PFSP weights are numerically identical) |
| `--spike-mbb` | 80 | removed (V11-M2). If kept for any reason: 8,000 |
| Docs | `train.py` L7, `league.py` L112, `DESIGN.md` "mbb = delta/10" | "mbb = delta × 10 (BB = 100)" |

**Why:** review §1.5. −28,866 chips over 240 hands is −1,202.75 platform mbb, which only holds with ×10. Live and trainer numbers must be comparable.

**Falsifier:** a unit test replays the v10 `latest.pt` PFSP stats through the old and new code. The weights must be identical to 1e-12. If they are not, the rescale changed behaviour, and that must be explained before train.

### V11-M5: behaviour report and gate (must)

| File / function | v11 semantic |
| --- | --- |
| `panel_eval.py::behaviour` | Per candidate and panel: VPIP, PFR, committed per VPIP, premium (QQ+/AK) first-action folds, mbb from committed vs other hands. Written to `panel.csv` and `best3.json`. |
| `consider` | **Hard gate: premium first-action folds must be 0** on every panel, or the snapshot cannot enter `best:` or be a tip candidate. VPIP/PFR/committed-per-VPIP are **reported, not gated**. |

**Why:**
- `latest_net1` would have failed the live premium gate (2/454, §2.2).
- Style drift (committed per VPIP on mixed5: 41% for LIVE → 77–93% for five of the six 20M nets) should be visible before TEST, but it is not a known-bad style (§2.2 consequence).

**Falsifier:** if the gate never fires during the pilot and all 20M v10 nets except `latest_net1` pass, it is cheap insurance, so keep it. If it fires on > 20% of snapshots, check the definition before treating it as a policy defect.

### V11-M6: logs (must)

Commit the train log (poker every 1,000 hands, first line names the version), `eval.csv`, `panel.csv` and `best3.json` to `train/poker-v11` under `poker/v11/runs/<run>/`. The `.gitignore` keeps excluding large `.pt` files except the picked snapshot.

**Why:** RULES §9. No v10 log or `eval.csv` exists anywhere (review §1.5), which is why the 20M curve had to be reconstructed offline.

### V11-M7: PPO batch pilot (must-run before `--full`)

Three arms, each `--hands 2000000` with its own full anneal, the same seed, and the v11 selection and pool:

| Arm | Config | Decisions per net per update |
| --- | --- | --- |
| A0 | v10: `--tables 8 --accum 4`, per-update advantage standardisation | ≈ 18 |
| A1 | A0 + running advantage normalisation: new `--adv-norm running`, a per-net EMA of mean/var with β = 0.99, replacing `_normalize_episodes` L402–417 | ≈ 18 |
| A2 | `--tables 128 --accum 16`, per-update standardisation | ≈ 1,165 |

**Decision rule:** at 2M, score each arm's best confirmed net and its 6 final nets on the confirm panel at 3,000 deals. Adopt the arm with the highest composite if its paired LCB90 versus A0 is > 0. Otherwise keep A0, because batch size is not binding. Report wall-clock per arm. A2 does about 27× fewer gradient steps, so if A2 loses, try it again with `--lr` ×2 before discarding it.

**Why:** review §1.5 (18 decisions per update, minibatch 512 never reached), with the corrected arithmetic in §2.4.

**Falsifier:** the review's P4 falsifier. If no arm beats A0 by more than 1 SE, revert to A0.

### V11-O1: initialise from v10 nets (optional)

New `--init-from PATH[:k]` loads 6 state dicts. The architecture is identical (GRU 120 → 128, `feat_bump 0`). Optimisers and schedules start fresh; this is not `--resume`. Suggested mix for diversity, with a live anchor:

- LIVE `net3_h505000`;
- `net2_h7755000` (best on 5×H1-v7, −113);
- `latest_net2` (best on mixed5, +5,939);
- `latest_net3` (best 20M net on 5×H1-v7, −387);
- `latest_net5`;
- `latest_net0`.

**Why:** the 20M nets are better than the early snapshots on the pool (review §1.4 point 4). Starting from Gaussian spends budget relearning.

**Falsifier:** at 2M of the pilot, if LIVE-initialised and Gaussian-initialised arms are within 1 SE on the composite, initialisation does not matter. Prefer Gaussian for cleanliness.

### V11-O2: solo tables (optional, pilot first)

v10 tables average 2.27 learnable tablemates per learnable seat (45.5% self-play, §2.3). Live has none. A new `--solo-frac f` would make a fraction f of pairs into "1 learnable + 5 frozen" tables, with each learnable still seated once per pair. Pilot f = 0.5 against f = 0 on the same 2M budget.

**Falsifier:** no composite gain at 2M (paired LCB90 ≤ 0).

---

## 5. What not to change, given live all-in EV

| Hold | Evidence | What would lift the hold |
| --- | --- | --- |
| **V11-H1:** no anti-war lever (DIG_v11 levers 1–3), no reward cap, no SPR jam cap, no heat | Live: tail jobs are 91% of profit; abs10k ≥ 30 jobs alone are 59% (review §1.2). Offline: committed hands are 74% of LIVE's mixed5 EV and 98–104% of each 20M net's (§2.2). The same hands lose to H1-v7 (−356 to −957), so any anti-war lever trades H1-v7 losses for field profit. | A per-hand live export (deltas + war tags + opponent ids) showing live war hands are net negative with a CI excluding 0 (review P3) |
| **V11-H2:** no trimmed selection metric (no exclusion of hands with an absolute delta ≥ 5k chips, no winsorising) | A trimmed metric would select *against* the hands that earn live. LIVE's 5×H1-v7 is −580 raw and +376 trimmed, and the trim flips the sign. | Same as H1 |
| **V11-H3:** keep R1–R3, aux bonuses, terminal reward scale, escalator floor/cap, GRU H = 128, 120-d features, JS export path | Each has live evidence or is a guard (foldbot fix, 0 faults in 104,400 live hands). Changing reward and selection at once would make the v11 result uninterpretable. | A v11 run with V11-M1…M7 in place, so one reward change can be A/B'd at a time |

## 6. Gates after training, before any tip

1. **Fresh-seed panel** (a third seed set, never used in-trainer), ≥ 3,000 deals per panel. Composite paired LCB90 vs MAIN v10 > 0. No per-panel paired mean below −2 SE on `h1v7x5` or `v8x5`.
2. Premium first-action folds 0 and illegal actions 0 on all panels.
3. `.pt` ↔ exported `.js` action parity on a fixed spot set. The exporter rounds to 6 significant digits (review Appendix A).
4. **TEST soft-watch n ≥ 100 jobs** against the same-window MAIN mean (review P2 falsifier). MAIN untouched.
5. Tip only on Jacky's GO.

## 7. Open questions for Jacky

1. **Run review P2 first?** A TEST soft-watch of one panel-picked 20M v10 net (for example `latest_net2` or `latest_net3`) would show whether push/fold transfers live. That decides V11-O1's mix and whether the escalator share should change. It can run in parallel with V11-M1…M7 implementation.
2. **Fund the per-hand live export** (review P3)? It is the only thing that can lift V11-H1.
3. **Budget:** keep 20M table-hands (10M seat-hands per bot). The pilot adds 3 × 2M (+30%).

## Appendix: reproduce the new evidence

```bash
mkdir -p /tmp/pv10 && git archive origin/train/poker-v10 poker/v10 | tar -x -C /tmp/pv10
export POKER_V10=/tmp/pv10/poker/v10
D=docs/poker/traces
# shift 0 = the review's run-1 seeds; shift 7777 = the independent replicate
for k in 0 1 2 3; do python3 $D/pretrain_2026-10-31/replicate_seedset.py $k 4 3000 0    /tmp/rescore  & done; wait
for k in 0 1 2 3; do python3 $D/pretrain_2026-10-31/replicate_seedset.py $k 4 3000 7777 /tmp/rescore2 & done; wait
python3 $D/pretrain_2026-10-31/panel_stability.py /tmp/rescore /tmp/rescore2 panel_stability.json
python3 $D/pretrain_2026-10-31/behaviour_profile.py 3000 behaviour_profile.json
python3 $D/pretrain_2026-10-31/pool_composition.py pool_composition.json
```

`replicate_seedset.py` with shift 0 reproduces run 1's deals bit-for-bit. Every actor is greedy and deterministic. Each candidate takes about 10 s per 2 panels × 3,000 deals on one CPU core.
