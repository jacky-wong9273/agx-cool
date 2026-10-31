# Review: training paradigm and reward algorithms (poker v10, tank v8.11 / v8.12) — 2026-10-31

Read-only review. Nothing was tipped, posted, or merged. `poker/runscript.js` (sha256 `9fb1d1cd…`) and `tank/runscript.js` (sha256 `e2a26cd7…`) are unchanged. No secrets or keys were read or used. The poker v11 HOLD and the MAIN tip hold both stand. Every recommendation below is a decision for Jacky.

**Follow-up pre-train plans** (proposals with exact change lists, not implemented): [poker v11](poker/PLAN_v11_pretrain_2026-10-31.md) and [tank v8.12](tank/PLAN_v8_12_pretrain_2026-10-31.md).

## Summary

- **Poker live is genuinely positive, but the KEEP reason is the wrong number.** MAIN v10 is +807 mbb/hand at n=435 (95% CI +569 to +1,045; v9 was −52.7). 91% of that profit comes from high-swing jobs, and the "core +124.5" used for KEEP has a CI that includes zero.
- **The poker snapshot pick is mostly seat luck.** Under the trainer's fixed `Random(777)` deals, slot 3 averages +14.5 and slot 4 −38.5 regardless of the net seated there. The best3 key has rank correlation ≈ 0 with an 18,000-hand duplicate re-score.
- **"Late training did not help" is a selection artifact.** On the trainer's own pool, the 20M-hand nets beat the early best3 snapshots on average. The draft v11 case (n=9, one 240-hand seed) does not replicate at larger n.
- **No v10 net beats H1-v7 or MAIN v8 head-on**, and the fat tail is a leak against H1-v7 but the profit source live. Anti-war levers could cost EV in today's field. Per-hand live data should decide.
- **The tank RL line never learned stars.** v8.11 nets collect 0.009–0.08 stars per match in training versus 6.0 for the MAIN v7 rule bot live (n=2,294, mean place 2.44). TEST v8.11 live is 3.375 (n=8).
- **v8.12 has no trained net and keeps two reward bugs.** The grass idle term is unbounded (−1.4e11 in the v8.11 log, ev −3,820). The new path α/β pays for dithering near a target during warm and books target switches as movement.
- **Process:** gates and drafts decide on n=1 seed, n=8, or n=9; trainer mbb is 100× off; README and tank docs disagree with what is live.

## What was reviewed

| Ref | SHA | Used for |
| --- | --- | --- |
| `main` | `0c89badd` | live docs, soft-watch n=435 trace, runscript hashes |
| `train/poker-v10` | `b8fc33d7` (tip-artifact for MAIN v10) | v10 trainer source, `best3.json`, 18 best3 snapshots, `latest.pt` (20M table-hands), frozen pool |
| `train/tank-v8.11-261026-results` | `a96d9d82` | v8.11 80k-round train log `tank/v8/exports/logs/train_20261023_102655Z.txt` (12,899 lines) |
| `train/tank-v8.12` | `e510bbb9` (parent `802f1d4` = v8.11 TEST tip-artifact) | v8.12 reward/curriculum source, `tip.json`, `docs/tank/v8/TRAINING.md` |
| `train/tank-v8.7` | LFS oid `dda945a1fc86…` | MAIN tank v7 live export, `data/tank/version_7_f3cc65aa0dbb_consolidated.json` (2,294 ranked jobs) |
| PA notes, not in repo | — | `DIG_v11_fat_tail_and_late_train` (draft), `RESMOKE_PR104_net3_h505000_mbb96`, `INTENT_v8_12`, `INTENT_tank_v8_11` |

New evidence produced for this review lives next to the traces it extends. Each folder has the script and its JSON output.

- `docs/poker/traces/review_2026-10-31/`: soft-watch recomputation, offline duplicate re-score of all 18 best3 snapshots plus the 6 end-of-run nets, selection-noise test, and slot-luck test.
- `docs/tank/traces/review_2026-10-31/`: v8.11 log parse, v8.12 reward-term arithmetic, MAIN v7 live statistics.

**What "offline" means here.** The poker re-score runs the trainer's own engine (`poker/v10/tables.py::play_tables`) with greedy actors against the trainer's own frozen pool (H1-v7, the esc3/esc4/esc5 escalators, MAIN v8, discrete v1). It uses duplicate dealing: each deal is replayed six times with the candidate rotated through every seat. That isolates the candidate, but the panel is **not** the live field. Use it to test claims about selection and late training, not to predict live mbb.

**Units.** Poker figures are platform mbb/hand (chips per hand × 10, BB = 100) unless marked "trainer units". Tank places are 1-indexed (1 = first) unless marked "0-idx". The trainer's `held` lines and `tip.json` use 0-idx.

---

## 1. Poker (rsi-poker-4.1 / poker-4-cash)

### 1.1 What v10 trains, and on what reward

| Piece | v10 setting | Source (`train/poker-v10` `b8fc33d7`) |
| --- | --- | --- |
| Policy | GRU H=128 + GELU projection; 4-way class head (fold, check/call, raise, all-in) plus a raise-size latent μ/logσ; greedy at tip (argmax, z = μ) | `poker/v10/model.py`, `actors.py::act_continuous` |
| Memory | Hidden state resets every hand | `tables.py` L46–48 |
| Algorithm | Clipped PPO (ε 0.2, 3 epochs) on GAE (γ = 1, λ = 0.95) | `train.py` L111–115 |
| Terminal reward | Raw chip delta / `reward_scale` 1000, added on the hand's last decision | `tables.py::learnable_returns` |
| Shaping | Fold −0.02 (R1), fold when check is free −0.20 (R2), check +0.01 (R3); check-back and call-down aux 0.02; size aux 0.03 | `reward_xform.py` L32–34, `train.py` L129–135 |
| Off by default | Reward caps, SPR jam cap, heat | `train.py` L125–128 |
| Exploration | Entropy 0.02→0.008, ε 0.15→0.05, temperature 1.3→1.0; `fold_dist_abort` after 5M hands | `schedule.py` L7–19 |
| League | 6 learnable nets + frozen pool (H1-v7, esc3/4/5, MAIN v8, discrete v1, best3 copies) weighted by PFSP | `train.py` L217–313, `league.py` |
| Snapshot pick ("best3") | 200-hand greedy self-play among the 6 learnable nets, deals from `random.Random(777)`, every 5,000 table-hands | `train.py` L593–601, args L102–103 |
| Run | 20,000,000 table-hands, 625,000 PPO updates, 68,311,956 learnable decisions | `latest.pt` `st` |

LIVE MAIN is `net3_h505000_mbb+96`: net index 3 at 505k table-hands (2.5% of the run). The "+96" is its best3 key in trainer units (`docs/poker/MODEL.md` L8–20).

### 1.2 What the live data says (soft-watch n=435)

Source: `docs/poker/traces/softwatch_n435_summary.json`, recomputed by `review_2026-10-31/softwatch_stats.py` (output `softwatch_stats.json`). All 435 jobs are 240 hands each, 104,400 hands total.

| Metric | Value |
| --- | --- |
| Mean | **+806.8 mbb/hand**, SE 121.6, 95% CI **+569 to +1,045**; median +324; 254/435 green |
| By day (code fixed) | 10-26 **+376** (n=95) · 10-27 +627 (144) · 10-28 **+1,201** (144) · 10-29 +1,000 (52) |
| Finish (rank 0 = first) | 135 · 71 · 49 · 15 · 48 · **117** (a uniform field would give 72.5 each) |
| "Core" jobs (abs10k < 15) | n=253, **+124.5 ± 118.8** (95% CI −108 to +357) |
| "Tail" jobs (abs10k ≥ 15) | n=182, **+1,755 ± 221**, **91% of all profit**; the abs10k ≥ 30 bucket alone (n=44, +4,733) is 59% |
| Middle buckets | abs10k 5–9: n=116, mean +5.5, median −55 · abs10k 10–14: n=99, mean +217, median **−317** |
| Core by tranche | −588 → +290 → +113 → +639 (about 64 jobs each) |
| VPIP / PFR | **24.8% / 24.4%**. Flat calls are 0.4% of hands, so preflop is raise-or-fold. MAIN v9 baseline was 17.2 / 16.8 at −52.7 (`SOFTWATCH_TESTv3_799ebfe6_deep.md` L59–64) |
| All-in rate | Our all-ins / voluntary hands = 6,305 / 25,326 = **24.9%** |
| Premium folds, faults | 0 / 2,640 QQ+/AK first-action folds; 0 faults; 0 auto-acts |

What this supports:

1. **v10 is a real live improvement over v9.** The 95% CI lower bound, +569, is far above v9's −52.7. The legal, VPIP, and premium gates are clean.
2. **The KEEP rationale rests on the wrong number.** `SOFTWATCH_MAINv10…md` L1079–1083 keeps the tip because "core abs10k<15 mean +124.548" means the fat tail is "not dominating". That core mean's CI includes zero, and it has swung −588 → +639 across tranches. The tail is the profit engine: 91% of profit, with a +0.49 correlation between job mbb and abs10k. The rank histogram is bimodal (135 firsts, 117 lasts), which is what a high-variance, commit-heavy style produces.
3. **The mean rose 3× in three days under fixed code** (+376 → +1,201; the gap is about 2.4 SE). That is consistent with field drift, meaning opponents arriving, leaving, or changing. A soft-watch mean measures this tip against *that week's* field.

**Missing data:** the summary has no per-hand deltas and no opponent identities. The claim "the tail is the profit engine" is at job level. Proving it at hand level needs per-hand chip deltas tagged with all-in/war class for the 435 jobs, plus participant display names or code hashes per job, to test the field-drift explanation.

### 1.3 Gate (d) history (RESMOKE #104, #106) and DIG_v11

- RESMOKE #104 gate (d): 1 seat vs 5×H1-v7, seed 9102, 240 hands, chips −28,866 = **−1,202.75 mbb**. Dropping |Δ| ≥ 5k chips (232 hands left) gives **+471.3**. AD HOLD; Jacky override tipped MAIN anyway (`MODEL.md` L20).
- RESMOKE #106 (cited in DIG_v11 L91): `net3_h770000` on the same seed gives −1,423, read as "later checkpoint is worse".
- DIG_v11 (draft) builds its v11 case on soft-watch **n=9** (mean −241.5) and on "32/32 negative huge hands are multi-all-in war".

On the evidence:

- **n=9 cannot carry a direction.** The first 9 soft-watch jobs have mean −241.5, sd 1,489, **SE 496** (95% CI −1,214 to +731). At n=435 the same tip is +807.
- **A single 240-hand seed cannot separate checkpoints.** Live 240-hand jobs scatter with sd 2,536 mbb, so one job is a single draw with an error of about ±2,500. A −1,203 vs −1,423 difference is far inside that.
- **The offline duplicate re-score reproduces gate (d)'s shape at 75× the sample** (§1.4). LIVE vs 5×H1-v7 over 18,000 hands is −580 ± 132, and **+376** once the 2.5% of hands with |Δ| ≥ 5k chips are dropped. So the pattern is real against H1-v7, but it was over-read from one seed. It also does not rank h770 below h505 (next section).
- **"32/32 negative huge hands are war" is close to definitional.** With equal 10,000-chip stacks, the only way to lose ≥ 10k in one hand is to be all-in. It says nothing about whether war hands are net negative. In the live field they appear net *positive* at job level (point 2 in §1.2).

### 1.4 New evidence: offline re-score of every snapshot

Script `review_2026-10-31/offline_rescore.py` and `panels_and_noise.py`; results in `offline_rescore_results.json`. Duplicate dealing, greedy, 3,000 deals × 6 rotations = 18,000 hands per candidate for the `h1v7x5` and `mixed5` panels, and 12,000 hands for the single-opponent panels. `mixed5` draws 5 distinct opponents per deal from {H1-v7, esc3, esc4, esc5, v8, discrete v1}. Results are platform mbb/hand ± duplicate SE.

| Candidate | best3 key | 5×H1-v7 | 5×MAIN v8 | mixed5 | 5×esc3 |
| --- | --- | --- | --- | --- | --- |
| **LIVE** `net3_h505000` | +96 | **−580 ± 132** | **−1,863 ± 242** | +1,658 ± 225 | +4,709 ± 198 |
| `net3_h770000` (DIG "h770") | +92 | −519 ± 107 | −959 ± 172 | +1,913 ± 205 | +7,752 ± 334 |
| `net2_h7755000` | +48 | **−113 ± 103** | −1,555 ± 216 | +2,569 ± 232 | +11,669 ± 474 |
| `latest_net1` (20M) | — | −578 ± 102 | **−341 ± 144** | +1,165 ± 200 | +1,528 ± 306 |
| `latest_net3` (20M) | — | −387 ± 99 | −660 ± 143 | +1,898 ± 211 | +4,852 ± 407 |
| `latest_net2` (20M) | — | −413 ± 152 | −1,407 ± 227 | **+5,939 ± 365** | **+40,901 ± 838** |
| `net4_h1600000` (worst) | +40 | −4,780 ± 242 | −5,110 ± 301 | +37 ± 262 | +956 ± 94 |
| Gaussian init (control) | — | −1,886 ± 220 | −5,995 ± 425 | −2,906 ± 379 | +1,232 ± 186 |
| Mean of 18 best3 snapshots | — | −1,268 | — | +1,502 | — |
| Mean of 6 end-of-run nets | — | **−589** | — | **+3,164** | — |

Paired differences against LIVE on the same deals (common random numbers):

- `latest_net3`: +193 ± 78 vs 5×H1-v7, +240 ± 228 on mixed5.
- `net2_h7755000`: +468 ± 88 vs 5×H1-v7, +911 ± 237 on mixed5.
- `latest_net2`: +4,281 ± 359 on mixed5.
- `net3_h770000`: +61 ± 76 vs 5×H1-v7.

The full 25-row table, including discrete v1 and esc4/esc5, is in the JSON.

What it shows:

1. **The best3 key does not measure strength.** Across the 18 snapshots, the Spearman correlation between the best3 key and panel score is **+0.02 (5×H1-v7), −0.02 (mixed5), −0.23 (5×v8), −0.28 (5×discrete)**.
2. **The best3 key is largely slot luck.** `slot_luck.py` replays the exact trainer metric (200 hands, `Random(777)`) with the six end-of-run nets permuted over slot indices 60 times. Mean score by slot is **+5.7, +10.0, +1.0, +14.5, −38.5, +7.3** (trainer units), whatever net sits there. Slot 3 wins 19/60 permutations and slot 4 wins **0/60**. That slot order (3 > 1 > 5 > 0 > 2 > 4) almost matches the per-net order of best3 keys in `best3.json`: net3 +92–96, net5 +65–69, net1 +60–64, net0 +55–61, net2 +48–53, net4 +35–40. All three `league_best` entries are net3. Because `Random(777)` deals the same cards to the same slot index at every evaluation, net index 3 carries a fixed lucky offset.
3. **Across fresh deals, the 200-hand key is noise.** In `selfplay_noise.json` (40 seeds × 200 hands, end-of-run nets), the per-net sd across seeds is **21–29 trainer units**, while the true spread between nets at 12,000 hands is only −17 to +11. The "winner" changes from seed to seed (net1 14×, net4 10×, net3 8×, net0 5×, net2 3×, net5 0×). Taking the max over 4,000 evaluations × 6 nets of a series with that much noise is a textbook winner's curse.
4. **"Late training did not help" (DIG_v11) is a selection artifact.** On the trainer's own pool, the end-of-run nets are clearly better than the early best3 snapshots on average (−589 vs −1,268 vs 5×H1-v7; +3,164 vs +1,502 on mixed5). The best3 pick could not see this because its key is slot luck. The trainer's own (noisy, 60-hand, league-mean) baselines point the same way: `best3.json` `baselines` at 20M read vs H1-v7 −4.08 and vs v8 −4.41 trainer units, against −21.64 and −5.92 stored on the LIVE snapshot at 505k.
5. **"h770 is worse than h505" does not replicate.** At 18,000 hands, h770 vs 5×H1-v7 is −519 vs −580 (paired +61 ± 76, a tie), and vs 5×v8 it is −959 vs −1,863 (better). Seed 9102 was one noisy draw.
6. **No v10 net beats the two strongest pool opponents head-on.** Every candidate, including 20M-hand nets, loses to both 5×H1-v7 and 5×MAIN v8. All but one (`net5_h3755000`, −1,915 ± 523) beat discrete v1, and the big mixed5 numbers come mostly from exploiting esc3 (it 3-bets about 28% of hands when facing an open). LIVE still wins +807 live, so the live field is evidently softer than H1-v7 or v8. That is consistent with point 3 in §1.2.
7. **The tail cuts both ways depending on the opponent.** Against H1-v7, which commits mostly with strong hands, the |Δ| ≥ 5k hands are LIVE's leak (−580 → +376 without them). In the live field, high-tail jobs carry the profit. So **an anti-war lever helps against tight opponents and may cost EV against the current live field.** Which effect wins is an empirical question for TEST, not something the draft can settle.

I also tested the hypothesis that nets which exploit esc3 lose more to tight bots. It is rejected: the Spearman correlation between esc3 score and 5×H1-v7 score across 24 nets is +0.59, not negative.

### 1.5 Other training-mechanics findings

- **Unit bug, 100×.** `reward_xform.py::raw_mbb` returns `delta / 10` and the docstring says "mbb = delta/10" (also `train.py` L7, `league.py` L112). At BB = 100, true mbb/hand is delta × 10 (check: RESMOKE #104's −28,866 chips / 240 hands × 10 = −1,202.75). So every trainer mbb (best3 keys, `vs_*`, the `--spike-mbb 80` and `--pfsp-mbb-scale 100` thresholds) is platform mbb ÷ 100. LIVE's "+96" is +9,600 platform mbb in self-play.

  The thresholds look calibrated on observed trainer-unit keys (`league.py` L131 cites "+223 @ 5k"), so trainer behaviour is probably self-consistent. The damage is in human comparisons. DIG_v11 L5 frames the problem as "+96 not enough (~+250 target)", which compares a trainer-unit self-play key with what reads as a platform target, while live is +807 platform.
- **PPO batches are tiny.** `--tables 8 × --accum 4` = 32 table-hands per update, and each learnable is seated once per table pair, so each net gets **16 hands ≈ 18.2 decisions per update** (68,311,956 decisions / 625,000 updates / 6 nets). `_normalize_episodes` (`train.py` L402–417) standardizes advantages over those ~18 steps per net. `--minibatch 512` is never reached, so each update is 3 epochs over ~18 samples with heavy-tailed returns (a stack is ±10 in `reward_scale` units, versus shaping of ±0.01 to 0.2).
- **`vs_*` in `best3.json` is a league mean, not a per-net score.** `greedy_baseline` returns the mean over all 6 nets, and `consider` stores it on whichever net is being snapshotted. DIG_v11's "h770 milder (−8.07) than h505 (−21.64) on vs.h1v7" compares two league means taken at different times, not the two nets.
- **No eval log was kept.** `train.py` writes `eval.csv` to `--out`, and `poker/v10/.gitignore` ignores `runs/slurm/`. No train log or `eval.csv` for the 20M run is committed anywhere, which is against the spirit of RULES §9. The tank v8.11 log *is* committed.

### 1.6 Working vs failing

| Working (evidence) | Failing or unproven (evidence) |
| --- | --- |
| Legal and stable: 0 faults, 0 auto-acts in 104,400 live hands | Snapshot selection: key ≈ slot luck (§1.4 points 1–3) |
| Foldbot fixed: VPIP 24.8, premium folds 0/2,640 | Late-training gains are invisible to the pick (§1.4 point 4) |
| Live EV: +807, CI +569 to +1,045 vs v9 −52.7 | Loses head-on to H1-v7 and MAIN v8 at every checkpoint (§1.4 point 6) |
| Training improves the nets against the pool over 20M hands (§1.4 point 4) | PPO update is about 18 samples per net (§1.5) |
| | Gates and drafts drew conclusions from n=1 seed and n=9 jobs (§1.3) |
| | Trainer mbb is 100× off (§1.5) |

### 1.7 Is poker training optimal?

No. The policy-learning loop itself works: the nets improve against the frozen pool over 20M hands (§1.4 point 4). But two things waste most of that work:

- **Selection.** A 200-hand, fixed-deal, zero-sum self-play key picks by seat luck and froze the tip at 2.5% of the run.
- **Batch size.** About 18 decisions per net per PPO update with per-batch advantage standardization makes each update very noisy.

The v11 anti-war direction in DIG_v11 is not supported yet. Its two pillars (n=9, and seed-9102 h770 vs h505) do not hold at larger n, and the live data suggests the tail is where the money is in the current field.

### 1.8 Ranked suggestions (poker)

| # | Suggestion | Why (evidence) | Falsifier (what would show it is wrong) |
| --- | --- | --- | --- |
| P1 | **Replace the best3 key with a large-n duplicate panel score.** Use fresh seeds per evaluation and ≥3,000 duplicate deals per candidate vs a fixed panel (5×H1-v7, 5×v8, mixed5). Report platform mbb with SE, and pick only on a paired lower confidence bound. `offline_rescore.py` already does this offline in about 10 s per candidate on 1 CPU core. | §1.4 points 1–4: key–panel Spearman ≈ 0, slot luck dominates | Re-run the 18 snapshots on a second, independent panel seed set. If the new panel's ranking has Spearman < 0.5 with this one, the panel itself is unstable and is no better than best3. |
| P2 | **TEST soft-watch one panel-selected candidate** (e.g. `latest_net3`, or `net2_h7755000`) before any v11 work. TEST only, Jacky GO required, MAIN untouched. | Both beat LIVE on 5×H1-v7 by +193 ± 78 / +468 ± 88 and on 5×v8 | If TEST n≥100 is not above LIVE's same-window MAIN mean by more than 1 SE, panel strength does not transfer to the live field. Then select on live data only and treat the panel as a safety gate. |
| P3 | **Keep v11 anti-war levers on HOLD until per-hand live data exists.** Export per-hand deltas with war tags for the n=435 jobs (or the next 100). | §1.2 point 2 and §1.4 point 7: tail = 91% of profit; the tail's sign flips with the opponent | If live war hands (≥2 all-ins including ours) are net negative in aggregate with a CI excluding 0, anti-war is right. Proceed with DIG_v11 levers 1–3. |
| P4 | **Grow the PPO batch per net** to ≥1,024 decisions per update (e.g. `--tables 128 --accum 16`, ≈1,165; `64 × 8` gives only ≈291), or standardize with running statistics. A/B over 2M table-hands. | §1.5: about 18 decisions per update | If the larger-batch arm is not better on the P1 panel at equal hands (paired difference within ±1 SE), batch size is not binding. Revert. |
| P5 | **Fix the trainer mbb unit** (×100) and rescale `--spike-mbb` / `--pfsp-mbb-scale` with it, so logs, `best3.json`, and docs speak platform mbb. Stop quoting best3 keys next to live targets. | §1.5 | If spike flags and PFSP weights are unchanged after rescaling both the unit and the thresholds, behaviour was never affected. The fix is still worth it for reporting. |
| P6 | **Commit the train log and `eval.csv`** for every poker run. | §1.5; RULES §9 | None needed; this is hygiene. |

---

## 2. Tank (rsi-tank-3.1 / tank-3-melee)

### 2.1 Which version is where

| Version | What it is | Status | Live evidence |
| --- | --- | --- | --- |
| **MAIN v7** `f3cc65aa0dbb` | Rule bot: v6 star-farm + ring exit / repair safety (`docs/tank/REPORT.md` L40–45) | Live on the MAIN account since 2026-10-15 | **n = 2,294** ranked jobs, 2026-10-15 → 10-22 (`tank_evidence.json` `main_v7_live`) |
| **TEST v8.11** `net_00` r77600 | RL net, `best.js` ≡ `net_00.js`, sha256 `56c787a5…` (tip-artifact `802f1d4`) | Live on the TEST account | **n = 8** live soft dig (`train/tank-v8.12` `docs/tank/v8/TRAINING.md` L9). No raw jobs in repo. |
| **v8.12** | Reward / curriculum change only | **No trained net exists** (branch REPORT: "No new trained net") | None |
| `main` `tank/runscript.js` | sha256 `e2a26cd7…` (v8.6 TEST bytes per README L20) | Neither live account | — |

### 2.2 Place and score evidence

| | MAIN v7 live (n=2,294) | TEST v8.11 live (n=8) | v8.11 nets, train late block (n=233) | v5 / v6 teachers, late block |
| --- | --- | --- | --- | --- |
| Mean place (1-idx; random = 2.5) | **2.435 ± 0.025** | **3.375** (2,2,3,4,4,4,4,4) | 3.275 | 1.61 / 1.29 |
| Firsts | 31.3% (718) | 0% | **0%** | 43% / 71% |
| Fourths | 26.1% (599) | 62.5% | 42.5% | 1.5% / 0% |
| Platform score (rank-based) | 0.522 | **0.208** | — | — |
| Stars / match | **6.01** (97.4% of matches ≥ 1) | 1 total vs 99 for opponents | **0.009** | **10.7 / 15.3** |
| Kills / match | 2.04 | — | 1.13 | 2.19 / 1.74 |

- TEST v8.11 vs MAIN v7: 3.375 vs 2.435, about **0.94 places worse**. With v8.11's n=8 sd 0.92 (SE 0.32), that is about 2.9 SE. Different weeks, so field drift is possible, but the star gap (about 0.1 vs 6.0 per match) is not a field effect.
- Over the whole 80k-round v8.11 run, the nets collected **0.037 (warm), 0.081 (nets block), and 0.009 (late) stars per match** (`tank_evidence.json` `match_lines`). `move_star` was non-zero in only 21.9% of the sampled reward rows (summed over 4 seats).
- **`tip.json` overstates the pick.** It reads `mean_place 1.0`, which is 0-idx, so an average finish of 2nd. That is the best of 50 late-block held readings, whose mean is 1.428 0-idx (≈ 2.43). Live came in at 2.375 0-idx (3.375): worse than both, and about 2.2–2.7 SE worse than random.

### 2.3 Paradigm (v8.11, kept by v8.12)

- Shared encoder with 3 trunks (move / shoot / ability), each with its own GAE stream. Advantages are standardized per batch. `value_scale` is 10.
- Self-play among 4 learnable nets for warm + nets blocks (88% of rounds in v8.11, 80% in v8.12). The v5/v6 rule teachers are seated **only in the late block** (`train.py` `_v810_league` L505–529).
- **No imitation, distillation, or behaviour-cloning loss.** Teachers are opponents only; `tank/v8/train.py` has no such term.
- Checkpoint metric: `mean_place − 0.05·score − 0.15·kills` over `eval_rounds 3` + `scripted_tables 3`, about 4–6 matches per net per reading. Tip allowed only from the late block.
- v8.12 changes: break +0.05 → +0.01 with −0.02 when an enemy is in sight; star +2 → **+6** (move) and +6 (ability active); path α(d)/β(d) exponential in distance, ×4 during a 4k-round path-warm; 40k rounds (4k warm / 28k nets / 8k late) instead of 80k.

### 2.4 Reward-term correctness

Arithmetic below is from `tank_evidence.py` importing the v8.12 `reward.py` / `constants.py` directly.

**(a) The grass streak term is unbounded and blew up training. Still present in v8.12.**

`reward.py` L521–530: `grass_idle_pay(t) = 0.5 − 0.5·exp(t/50)` per tick, where t is the consecutive grass streak. Per-tick values: t=200 → −26.8; t=600 → −81,377; t=1,150 → **−4.9e9**.

In the v8.11 log:

- **50 of 800** sampled reward rows have `grass_move < −50`. 31 of those fall in rounds 21,000–31,800, and the minimum is **−1.42e11 at round 23,000**.
- The worst PPO update is round 31,600: `ev −3,819.7`, `v_loss 1.5e14`. 26 sampled updates have ev < −1, against a median ev of 0.47.

v8.12 `sim.py` L2748 calls the same function unchanged. `v811_ability_idle` (`−0.2·exp(t/50)`, e.g. −32,551 per tick at t=600) is unbounded the same way. It has not exploded in practice (worst sampled row −5.7) only because tanks cast regularly.

**(b) The v8.12 path α/β removes most of the cost of dithering near a target, and pays for it in path-warm.**

`v812_path_shaping` pays `+α(d′)` per cell closed and `−β(d′)` per cell opened, with α rising and β falling as d → 0 (`reward.py` L692–725). A step away (paying −β plus the −0.05 open-ground tick, `sim.py` L2752) followed by a step back gives:

| d | v8.12 nets/late | v8.12 path-warm (α0 0.16, β0 0.24) | v8.11 flat 0.04 / 0.06 | standing still, 2 ticks |
| --- | --- | --- | --- | --- |
| 1 | **−0.007** | **+0.122** | −0.070 | −0.100 |
| 5 | −0.024 | **+0.055** | −0.070 | −0.100 |
| 11 | −0.048 | −0.044 | −0.070 | −0.100 |

During the 4k-round path-warm, oscillating within about 10 cells of a target is net-positive income: up to about +0.12 per 2 ticks, roughly +70 over a 1,200-tick match if sustained, against +6 for a star. In the main blocks it is 10× cheaper than in v8.11. This is the textbook failure of non-potential-based shaping. No test in the branch checks the cycle sum.

**(c) Target switches are booked as movement.**

`_v89_note_path` (`sim.py` L818–829) keeps the previous distance mark "across a star spawn". `_v89_reward_dist` (L806–816) scores the last-star pickup as d=0, then measures the centre on the next tick. So:

- A new star spawning nearer or farther pays ±α/β·Δ with no action involved.
- The tick after the last star is collected books **−0.77 / −1.31 / −1.98** (D = 10 / 15 / 20 cells, main blocks), and **−3.08 / −5.24 / −7.91** in path-warm. That lands right next to the +6 star in the GAE window.

**(d) Tripling the star reward does not address the observed failure.**

The nets almost never reach a star (0.009–0.08 per match), so ×3 scales a term that is almost never sampled. In the same log, the teachers collect 10.7–15.3 per match.

**(e) Break dial.**

+0.01 / −0.02 when an enemy is in sight follows the n=8 live finding (129/387 shots into breaks). There is no training evidence for or against it yet.

### 2.5 Held evaluation and tip selection

- Held checkpoint metric by 10k-round window: **0.478, 0.565, 0.586, 0.453, 0.480, 0.371** (10k–70k, n=20 each). The metric is flat from 10k to 70k.
- The best readings in the whole run (−0.725 at rounds 54,500 and 61,500) were in the observe-only nets block and were not tippable.
- The tippable late block (n=50, with v5/v6 seated) has mean 0.906 and sd 0.334. Its best reading, 0.25 at round 77,600, became `tip.json`. That is a max over 50 draws, each based on about 4–6 matches.

### 2.6 Is tank training optimal?

No. The PPO machinery itself is healthy outside the grass-explosion windows: median ev 0.47; in the nets block, median KL 0.012 and clip fraction 0.064 against `--target-kl 0.02`. The problems are upstream:

- **Exploration and curriculum.** The nets never learned the game's main scoring channel (stars). Self-play among four star-blind nets cannot discover it, and the teachers that do collect stars arrive only for the last 12.5% (v8.11) or 20% (v8.12) of rounds, as opponents rather than as demonstrations.
- **Reward terms.** Two terms are unbounded (grass and ability idle), and the new path term rewards dithering during warm and charges target switches.
- **Selection.** The tip is a max over noisy 4–6-match readings.

The rule bot on MAIN (v7) beats every RL version on live evidence by a wide margin.

### 2.7 Ranked suggestions (tank)

| # | Suggestion | Why (evidence) | Falsifier |
| --- | --- | --- | --- |
| T1 | **Do not run v8.12 `--full` as-is. Bound grass and ability idle first** (e.g. clip per-tick to −0.5, or linear in t). | §2.4 (a): −1.42e11 rows, ev −3,820 at round 31,600; same code in v8.12 | If a bounded run shows the same held-metric curve and the same ev-collapse count as v8.11, the explosion was not hurting learning. Keep the bound anyway for safety. |
| T2 | **Make path shaping potential-based**: pay Φ(d′) − Φ(d) for a fixed Φ (e.g. Φ = −c·d, or −c·log(1+d)), and **re-baseline without paying** on star spawn, pickup, and respawn. | §2.4 (b), (c) | Count away-then-back pairs at d ≤ 11 per match in a 4k-round warm A/B. If v8.12's α/β arm does not show more of them than the potential arm, the cycle is not being exploited and this is a correctness-only fix. |
| T3 | **Behaviour-clone a star-collecting teacher before RL**: v6/v7 in-sim rollouts, and the 2,294 recorded v7 live jobs, which contain observation + action rows. Then run PPO with a KL penalty to the BC policy that anneals, and seat v5/v6/v7 from round 0. | §2.2: 0.009–0.08 stars per match over 80k rounds vs 6.0 (v7 live) and 10.7–15.3 (teachers) | If the BC-initialised nets are still below 1 star per match after 4k rounds of RL, the deficit is not exploration. Check feature/action parity for pickups instead. |
| T4 | **Larger-n held evaluation**: at least 40 matches per net per reading, fixed seeds, v5/v6/v7 seated; pick on a lower confidence bound; head-to-head vs v7 in sim before any TEST tip. | §2.5: flat metric, tip = max of 50 noisy readings; live 3.375 | If the chosen checkpoint's held place on fresh seeds stays within 0.1 of its selection reading, selection bias is small and n is adequate. |
| T5 | **Hold tank tips at v7 on MAIN** until a net beats v7 in sim over ≥200 matches. | §2.2 | A net that beats v7 in sim at n≥200, then on TEST at n≥50, is the go signal. |

---

## 3. Cross-competition process gaps

| Gap | Evidence | Fix |
| --- | --- | --- |
| **Gates decide on n=1** | Poker gate (d) is one 240-hand seed (SE ≈ 2,500 mbb). Tank held readings are about 4–6 matches. DIG_v11 uses n=9 (SE 496). | Gates report n, SE, and a paired lower bound. Poker: ≥3,000 duplicate deals (about 10 s per candidate offline). Tank: ≥40 matches per reading. |
| **Selection metric ≠ objective** | Poker: Spearman(best3 key, panel) ≈ 0, slot luck (§1.4). Tank: max over noisy late readings (§2.5). | See P1 / T4. |
| **Sample cadence** | Poker: no train log or `eval.csv` committed for the 20M run. Tank v8.11 log committed (good). | Commit logs and eval CSVs on every train branch (RULES §9). |
| **Tip vs train drift** | `README.md` L20 and `MAINLOG.md` L5 say poker MAIN is v9 `c85b255a`; the file on `main` is v10 `9fb1d1cd`. `main` `tank/runscript.js` = `e2a26cd7` is neither MAIN live (v7 `f3cc65aa`) nor TEST live (v8.11 `56c787a5…`). `main` `poker/v10` is behind `train/poker-v10` (46 files, +3,287 / −303). | One table in `docs/README.md` listing each account's live hash, source branch/SHA, and date. Update it on every tip. |
| **Docs/traces hygiene** | `main` `docs/tank/MODEL.md` describes version 3 H1.0.x; `docs/tank/REPORT.md` stops at v7 (2026-10-15) and says "no version-7 match export", but a 2,294-job export sits in LFS on `train/tank-v8.7`. `train/tank-v8.12` `exports/summary.json` is stale v8.9. The branch REPORT has no entry for the v8.11 run or TEST tip. RESMOKE #104/#106, DIG_v11, and the n=9 summary are not in the repo. The tank n=8 live jobs are not in the repo. | Land each decision doc with its traces. Refresh MODEL/REPORT per tip. |
| **Units** | Poker trainer mbb is ÷100 (§1.5). | P5. |

---

## 4. Recommended next steps for Jacky (decisions only; no tip without his GO)

1. **Poker MAIN: no change.** v10 stays live, since the live mean CI is well above v9. v11 stays on HOLD. The draft's two main pillars (n=9, and seed-9102 h770 < h505) do not survive larger samples (§1.3, §1.4).
2. **Poker, decide:** fund a per-hand live export (deltas + war tags + opponent identity) before any anti-war work (P3). This is the single measurement that decides whether v11's direction is right.
3. **Poker, decide:** allow a **TEST-only** soft-watch of one panel-selected candidate (`latest_net3` or `net2_h7755000`) (P2). This needs his GO; MAIN stays untouched.
4. **Poker, decide:** approve the panel-based selection + bigger-batch changes for the next train run (P1, P4, P5, P6). These are train-branch changes, not tips.
5. **Tank, decide:** keep the soft hold on v8.12 `--full`. Fix grass/ability bounds and potential-based path shaping first (T1, T2). There is nothing in v8.12 to tip; no net exists.
6. **Tank, decide:** approve a behaviour-cloning warm-start experiment from v6/v7 (T3). MAIN stays v7 until a net beats v7 in sim at n≥200 (T5).
7. **Hygiene (docs-only PR, no decision needed):** README/MAINLOG live hashes, tank MODEL/REPORT refresh, land RESMOKE #104/#106 + DIG_v11 + the n=9 and n=8 traces.

## Appendix A: data that would settle the open claims

| Claim | Missing | Would prove/disprove |
| --- | --- | --- |
| Live poker profit comes from war hands | Per-hand live deltas with war tags | Aggregate war-hand mbb with CI |
| Live poker mean rose because of the field | Opponent identity per job | Mean by opponent set, fixed tip |
| Panel-selected poker nets transfer live | TEST soft-watch n≥100 | P2 falsifier |
| Offline .pt behaves like the exported JS | `.pt` vs `.js` action parity on a fixed spot set | Agreement rate (the exporter rounds to 6 significant digits) |
| TEST v8.11 live is as bad as n=8 says | Raw jobs for the n=8 dig, plus any newer TEST jobs | Mean place with SE at n≥50 |
| v8.12's α/β gets exploited | Any v8.12 training run | T2 falsifier |

## Appendix B: reproduce

```bash
git fetch origin train/poker-v10 train/tank-v8.11-261026-results train/tank-v8.12 train/tank-v8.7
git lfs fetch origin origin/train/tank-v8.7 --include=data/tank/version_7_f3cc65aa0dbb_consolidated.json
python3 docs/poker/traces/review_2026-10-31/softwatch_stats.py
python3 docs/tank/traces/review_2026-10-31/tank_evidence.py
mkdir -p /tmp/pv10 && git archive origin/train/poker-v10 poker/v10 | tar -x -C /tmp/pv10
cd /tmp && POKER_V10=/tmp/pv10/poker/v10 python3 <repo>/docs/poker/traces/review_2026-10-31/offline_rescore.py 3000 "" out.json
POKER_V10=/tmp/pv10/poker/v10 python3 <repo>/docs/poker/traces/review_2026-10-31/panels_and_noise.py panels 2000
POKER_V10=/tmp/pv10/poker/v10 python3 <repo>/docs/poker/traces/review_2026-10-31/panels_and_noise.py noise 40 200
POKER_V10=/tmp/pv10/poker/v10 python3 <repo>/docs/poker/traces/review_2026-10-31/slot_luck.py
```

Poker scripts need `torch` (CPU is enough) and `numpy`. Every actor is greedy and deterministic, so reruns are bit-identical.
