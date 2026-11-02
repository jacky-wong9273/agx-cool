# INTENT — poker-v11 duplicate-panel selection, MAIN v10 pinned, unit fix

**Status:** LOCKED. Jacky's own words on [PR #109](https://github.com/jacky-wong9273/agx-cool/pull/109) @ `f6ab4f5`, 2026-10-31: "Approved, follow Claude recommendations and implement the training". That approves `docs/poker/PLAN_v11_pretrain_2026-10-31.md`: V11-M1 to M7 as must, H1 to H3 as hold/keep. O1 and O2 are optional, so the recommended opt-in path applies.  
**Base tree:** `train/poker-v10` @ `b8fc33d7`. **Train branch:** `train/poker-v11`.  
**Implementation:** [PR #110](https://github.com/jacky-wong9273/agx-cool/pull/110) (`cursor/poker-v11-impl-1bf9` → `train/poker-v11`), folder `poker/v11/`. Design: `docs/poker/DESIGN_v11.md`, and `poker/v11/DESIGN.md` on the train branch.  
**Gates:** **No tip.** MAIN v10 `net3_h505000` (`code_hash` `9fb1d1cdee0b6443`) stays live. `poker/runscript.js` is untouched. A `--full` run waits for the M7 pilot readout and Jacky's go.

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

## 2. Gates

| Stage | Gate |
| --- | --- |
| Before the pilot | `test_gae`, `test_league`, `test_h1v7`, `test_cuts`, `test_rnn_fold`, `test_v11`, `node test_mask.js` green (done on PR #110) |
| Before `--full` | `pilot_compare.py` readout of A0/A1/A2 (adopted arm, wall-clock, the M2 overfit falsifier). Jacky go |
| After training, before any tip | Fresh third seed set, ≥ 3,000 deals per panel: composite paired LCB90 vs MAIN v10 > 0, no per-panel mean below −2 SE on `h1v7x5` or `v8x5`. Premium folds 0 and illegal 0 on all panels. `.pt` ↔ `.js` action parity on the fixed spot set. TEST soft-watch n ≥ 100 vs the same-window MAIN mean. Jacky tip go |

## 3. Falsifiers (carried from the plan)

- **M2:** at 2M of the pilot, the confirm top 3 re-scored on a third seed set. Spearman < 0.5, or a mean confirm-to-fresh drop > 2 SE, means the confirm set is overfit; enlarge or rotate it. If `v10x5` replicates at Spearman < 0.5, drop it from the composite.
- **M3:** `best:` ids that stop changing before 25% of the run while the panel composite keeps rising means the refresh is too strict.
- **M4:** PFSP weights not identical to 1e-12 under the rescale means behaviour changed (tested: identical).
- **M5:** the gate firing on > 20% of snapshots means check the definition first.
- **M7:** no arm beats A0 by more than 1 SE → keep A0. If A2 loses, retry it at `--lr` × 2 before discarding it.

## 4. Deviations recorded at implementation

- O1 is not the default start. Plan §2.2 says training on from the 20M nets pushes further toward push/fold, so O1 stays an opt-in fourth arm.
- Decisions per update at random init measured about 22.7 (8 × 4) and about 1,470 (128 × 16). The plan's 18 and 1,165 use trained nets' 1.14 decisions per seat-hand. The ratio holds.
- Diagnostic panels (`discrete_v1x5`, `esc*x5`) are scored at confirm only, at 1,000 deals, and never enter the composite.

*No tip from this INTENT. MAIN v10 held.*
