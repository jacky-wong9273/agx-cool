# Tank — a fresh opinion (2026-11-05)

**Status:** Opinion only. No tip, no `tip.json`, no runscript or trainer change, no GPU. MAIN stays v7.  
**Base:** `seed/v8-v11-hybrid` @ `140f1ae`.  
**Brief:** Jacky asked for an independent view, written as if no rewrite path had been chosen. I read the repo history as evidence of what was tried, not as a plan to continue. I also took two new measurements, because the history did not answer the questions below. Numbers and method: [traces/opinion_v8_fresh_2026-11-05.json](traces/opinion_v8_fresh_2026-11-05.json).  
**Follow-up:** steps 0 and 3 of §5 are built and measured in [DIG_sc1.md](DIG_sc1.md). The steps that post wait on tip-go: [TIP_PATH_sc1.md](TIP_PATH_sc1.md).

## Short version

1. **Optimize live ladder strength measured against the tier we actually play in.** Stars against our own teachers are the wrong target, and so is mean place on the TEST account. Live v7 today loses almost every life: 2.93 deaths and 0.07 lives left per match, mean place 3.07, 0 wins in 14 public matches this morning.
2. **The official `controller.js` beats v7.** It is byte-identical to Jacky's own v0 template (MAIN version 1). In the repo's own platform-parity sim it passes the v8.12a paired gate against v7 by −0.54 places (SE 0.05, n = 200 seeds × 4 rotations). It also tops a 7-bot round robin ahead of v6, v5, and v7. Live, seats running the controller greeting place 1.38 at v7's own tables, and over 34 sampled seats they rate about 300 points above v7 after adjusting for tier.
3. **Pick: a tuned scripted controller.** Start from `controller.js`, expose its thresholds as about 25 parameters, and offer v5–v7 features only as optional modules. Tune everything with derivative-free search (CMA-ES) on simulated **place** against a pool shaped like the live field. No neural net in the tip, no RL, no reward shaping.
4. **Smallest credible path:** freeze the sim as an evaluation instrument, then measure v7's live baseline correctly. Post `controller.js` to TEST as a transfer check, then post the tuned controller. Gates are paired in the sim and tier-adjusted live.
5. **My P(beat MAIN v7 on LIVE TEST over 50+ matches) for this path is about 0.65,** judged on the tier-adjusted bar in §2. The breakdown, assumptions, and failure modes are in §6.

---

## 0. What I looked at

- **Repo:** `tank/runscript.js` on this seed, MAIN v7 source (`922598a`), the four official baselines, `FINDINGS_v8_superseded.md`, `SEED_v8_v11_hybrid.md`, the v5–v7 analysis branches (`docs/tank-v7-leads-analysis`, `cursor/tank-v7-leads`, `cursor/tank-v6-live-tip-19fe`), and `train/tank-v8.12` (INTENT, TRAINING, REVIEW_OPUS, gate traces, `sim.py`, `gate_v7.py`).
- **Live, read-only, no key:** the leaderboard (272 entries, openskill) and the newest 1,000 public ranked tank jobs, 2026-11-05 00:10–03:45 UTC. Replays were pulled for 90 of them: all 14 of Jacky's MAIN matches, 15 from `testing-jw2`, 15 from `jw`, 30 all-top-30 tables, and 20 tables in Jacky's rating band.
- **Sim, CPU only:** the v8.12a platform engine on a read-only worktree of `train/tank-v8.12` @ `561ba1d`. I ran its existing paired gate with each official baseline as the candidate, plus a 7-bot round robin (840 matches). Nothing was trained.

## 1. What the evidence says

### 1a. Place follows points, and points come from fighting well near the center

Score is `3 × kills + 2 × stars + 2 × lives left`. In 20 of 20 full-view matches in the 157-match overnight export, place order equals points order. Today's live winners have a consistent profile:

| Table type (live, today) | Winner stars | Winner kills | Winner deaths | Winner lives left |
| --- | ---: | ---: | ---: | ---: |
| All-top-30 tables (n = 29) | 8.0 | 3.76 | 1.79 | 1.21 |
| Rank 170–215 tables, Jacky's band (n = 20) | 9.65 | 3.0 | 1.95 | 1.05 |
| v7's own tables (n = 14) | 8.43 | 3.71 | 2.0 | 1.0 |
| **v7 itself** (n = 14) | **4.29** | **1.93** | **2.93** | **0.07** |

v7's gap is not only stars. It loses the fights: it kills half as often as the winners and is eliminated in 13 of 14 matches. Of its 41 deaths, 68% come before tick 480, 68% are within Chebyshev 3 of the center, and only 3 had a shield cast in the 30 ticks before. Shield tanks did 33 of the 41 kills. The median first death is at tick 118.

### 1b. v7 is sinking in a field that got stronger

On 2026-10-15 the board had 94 entries. Today it has 272, and rank 1 rates 3581. v7 sits at rank 189 with a board rating of 2049. Matchmaking is tightly tiered: the median spread of board ranks inside one match is 23. The often-quoted "v7 mean place 2.435 (n = 2,294)" is a lifetime average built while v7 climbed. It is not v7's strength today.

### 1c. The stock controller beats v7, in the sim and live

Sim: the paired gate built for v8.12a (`gate_v7.py`; candidate and v7′ each play the same seed in the same seat across 4 rotations) was never pointed at the official baselines. Pointed at them:

| Candidate (sim) | Seeds | Mean Δ place vs v7 | SE | Passes (UCB < 0) | vs three v7s |
| --- | ---: | ---: | ---: | --- | ---: |
| `controller.js` | 200 | **−0.536** | 0.050 | **yes** | 1.90 ± 0.05 |
| `rusher.js` | 50 | +0.695 | 0.090 | no | 3.07 |
| `sniper.js` | 50 | +0.705 | 0.109 | no | 3.23 |
| `ambusher.js` | 50 | +0.970 | 0.095 | no | 3.50 |

`gate_v7.py` starts every seat on shield, but a module's first-call `loadout` reply replaces it, so rusher, sniper, and ambusher played on boost, pierce, and cloak. (An earlier version of this note said they ran on shield. The freeze check in [DIG_sc1.md](DIG_sc1.md) shows the native loadouts.) The round robin below also uses native loadouts and tells the same story. The gate discriminates; controller passes it and the others do not.

Round robin, every 4-of-7 table, 840 matches, native loadouts:

| Bot | Mean place | SE | Stars | Kills | Deaths |
| --- | ---: | ---: | ---: | ---: | ---: |
| controller | **1.794** | 0.042 | 5.91 | 3.41 | 2.17 |
| v6 | 1.931 | 0.047 | 6.29 | 2.93 | 2.58 |
| v5 | 2.102 | 0.046 | 6.11 | 2.53 | 2.67 |
| v7 | 2.190 | 0.050 | 5.78 | 2.37 | 2.60 |
| rusher | 2.913 | 0.042 | 0.82 | 2.89 | 2.87 |
| sniper | 3.154 | 0.039 | 1.18 | 2.15 | 2.81 |
| ambusher | 3.417 | 0.034 | 0.38 | 1.75 | 2.56 |

Two readings matter:

- **v7 is the weakest of the v5 → v6 → v7 line in the sim.** The ring exit, the no-trade window on ticks 0–120, and the extra caution cost place.
- **Controller dies less than v7 (2.17 vs 2.60) because it kills more (3.41 vs 2.37).** It shoots any lined rival within 7 cells, chases every star, and shields on any incoming shell. Killing first is the defense.

Live: seats whose first speech is the controller greeting "The star core is mine." placed **1.38** on average at v7's tables (8 seats) and **2.47** across all sampled replays (34 seats, 11 accounts, 5.26 stars). They may be modified copies, but they are controller-shaped, and they beat v7 in its own tier.

### 1d. The sim is a better instrument than its own fidelity check suggested

The v8.12a fidelity check read v7 at 3.70 stars against a live 6.01 and flagged the sim. That table was `[v7, v5, v6, v7′]`, four star farmers sharing one star. In the mixed round-robin pool v7 takes **5.78** stars. The engine was already checked against 32 platform replays and 28 training files (every listed rule agrees). Its weakness was the opponent pool, not the physics. It runs about 36,000 matches an hour on this 4-core VM.

### 1e. TEST mean place has never been comparable to MAIN

`testing-jw2` sits at board rating 1190, rank 266. Its seats are silent and on shield, consistent with a v8 net export (not confirmed with the key). Over the 13 matches whose replays parsed, it placed **2.38** on **0.31 stars** per match, because its tier's opponents average 1.97 stars. Over all 15 job results it placed 2.60. A near-zero-star bot posts a mean place better than v7's 2.435 there. "TEST mean place vs 2.435" was never a valid bar.

A tier-adjusted reading fixes this. Fit a logistic pairwise model of finishing order against opponents' board ratings (scale fitted on 5,906 rated pairs, s = 350), then estimate one performance rating per entry:

| Entry | n | Mean place | Performance rating (90% CI) | Board |
| --- | ---: | ---: | --- | ---: |
| `jacky-wong9273` (v7) | 14 | 3.07 | **1750** (1540–1940) | 2049 |
| `testing-jw2` | 15 | 2.60 | **1160** (770–1510) | 1190 |
| controller-greeting seats | 34 | 2.47 | **2060** (1900–2230) | — |
| `duckduck` (rank 1) | 18 | 1.50 | 3770 (3560–4050) | 3581 |

### 1f. The net line never had the right inputs or objective

From the findings and the v8.12 tree:

- Every cut from v8 through v8.12a finished at about 0 stars against scripted teachers.
- The net's map input is a 5×5 tile window (`MAP_RADIUS = 2` in `features.py`, still true on v8.12a). Global routing came back only as path features and path pay, and the nets learned to collect the path pay without the star.
- Behaviour cloning reached 98.2% label parity and still produced a 0.19-star closed-loop policy.
- Routing on a 21×21 grid with walls is an exact shortest-path problem. The scripted bots (v5–v7) already solve it with Dijkstra on every call, within the CPU budget.

The platform allows 10 CPU seconds per seat in QuickJS. The repo measured a 3.2× platform factor and the rules page asks for 1.5× headroom, which leaves about 3.5 ms of local QuickJS per call at the 600-call ceiling. That fits rules with Dijkstra easily. It rules out deep online search, and it squeezes nets.

---

## 2. Q1 — What the next tip should try to win

**Objective:** expected place against the opponents the ladder actually serves us, which is what openskill rates. Since place follows points, that means maximizing `3K + 2S + 2L` relative to the table. Today's per-match target, read off the winners in §1a: about 8–10 stars, 3–4 kills, at most 2 deaths, and 1 life left at the end. v7 is short on all four, and worst on kills and survival.

**Success bar, offline (sim, paired seeds, n ≥ 200 seeds × 4 rotations):**

1. Mean Δ place versus v7 has an upper confidence bound below 0 (the existing `gate_v7.py` rule).
2. Mean Δ place versus stock `controller.js` has an upper confidence bound below 0 in the field mixture (§5, step 3). If tuning cannot beat the template, ship the template.
3. No table type where the candidate is worse than v7 by more than 0.10 place.

**Success bar, live:**

- **TEST:** at least 50 matches. The candidate's tier-adjusted performance rating exceeds v7's, measured as a v7 control block (speech tag changed) on the same TEST tier and cross-checked against v7 on MAIN over the same calendar window. The one-sided 90% bootstrap bound on the difference must be above 0. Sanity floors: 0 faults, at most 2.3 deaths per match, at least 5 stars per match.
- **MAIN:** a pre-registered keep or rollback rule at 50 matches. Keep only if the MAIN performance rating beats v7's last 50 MAIN matches.

TEST mean place against 2.435 should not be used as a bar (§1e).

## 3. Q2 — Architecture I'd pick from scratch

**A tuned scripted controller.** The tip is a hand-written rule policy built on exact primitives: turn-aware shortest paths, line-of-fire checks, and a short forward projection of shells. Every threshold in it is a named parameter. Those parameters are set by derivative-free optimization (CMA-ES, or a simple evolution strategy with successive halving) that maximizes **simulated mean place** on paired seeds against a pool shaped like the live field. Learning lives in the outer loop, never in the tip.

Why this and not the alternatives:

- **The macro problem is already solved, and a 240-line script beats everything we built.** Star routing is shortest-path search. The contest is decided by fight rules (when to shoot, shield, commit, and retreat) that are low-dimensional and parameterizable. The best bot in both the sim and the live sample is the simplest one.
- **Tuning on true place removes reward shaping.** Shaping was the root failure of the net line: path pay without stars, break farming, unbounded grass terms, an exploded critic. Black-box search scores whole matches on the platform's own ranking, so there is nothing to shape and nothing to hack.
- **The sim is the asset we under-used.** Platform-parity physics, paired seeds, and about 36k matches an hour on CPU are enough for CMA-ES on about 25 parameters. One generation is 16 candidates × 400 matches, about 11 minutes, so tens of generations run on one VM. No GPU.
- **It fits the CPU budget with large headroom and is debuggable.** Every decision carries a speech tag, as v7's already do, so live deaths can be attributed to a rule (§1a used exactly that).
- **It replaces anecdote with measurement.** Most of v2 → v7 shipped on 4- to 8-match live gates, and the round robin ranks all three survivors (v5, v6, v7) below the template they started from. A parameterized policy tuned over tens of thousands of paired matches does not have that failure mode.

Rejected alternatives:

- **Pure net (RL or imitation):** about 0 stars across every v8 cut, cloning fails closed-loop, the input is a 5×5 window, and the CPU budget caps the size. There is no evidence the game needs a learned policy to beat this tier.
- **Net-for-combat hybrid:** combat is exactly where controller beats v7, with a one-line fire rule ("lined and within 7"). A net adds a second failure surface (encoder parity, budget, training infrastructure) for a gain nobody has measured.
- **Online search (MCTS or rollouts):** about 3.5 ms of QuickJS per call and unknown opponent policies make deep search speculative. The cheap, valuable part, shell and star-race lookahead, belongs inside the rules.
- **Imitating top players from public replays:** closed-loop cloning already failed with perfect labels. Public replays are better used later to build opponent-pool bots.

## 4. Q3 — What I would not do again

1. **Use reward shaping as the main lever.** Twelve-plus dial revisions paid walking, wall breaking, and idling instead of stars. Score whole matches on place instead.
2. **Ask a local-view MLP to learn global routing.** Compute routes exactly and give the decision layer their results.
3. **Behaviour-clone a teacher whose labels are 57% waits** and expect a closed loop to recover the plan. Parity is not competence.
4. **Gate on tiny or confounded live samples.** That covers n = 4 and n = 8 tip decisions, TEST mean place in a weak tier, and a lifetime average used as today's bar.
5. **Build sim pools only from our own star farmers.** The pool never held the official baselines or controller-like bots, which are what beat us live, and it made the sim look unfaithful when the problem was the pool.
6. **Start long GPU curricula without a cheap sanity gate and a resume path.** The cold 40k ran past a failed clone gate (`BC_GATE=warn`) and ended at 0 stars.
7. **Lock decisions before measuring.** Amendments, locks, and expert picks repeatedly fixed the next design before anyone ran the six-minute check that would have changed it (§1c).
8. **Let `main` drift from the live bot** (§7).

## 5. Q4 — Smallest credible path from today to a tip that could beat v7

Each step lists its gate. Steps 0, 1, 3, and 5 are CPU-only work on a new branch. Steps 2, 4, and 6 post to agx.cool and need a Jacky GO.

| Step | Work | Gate to move on |
| --- | --- | --- |
| 0. Freeze the instrument | Copy the sim (`sim.py`, `ricochet.py`, `arena.py`, `platform_maps.json`, the node bridge, `budget.py`) into a slim eval package with no trainer. Add the round robin and a gate against any reference bot. Pool: controller ×2, v5, v6, v7, rusher, sniper, ambusher on native loadouts. | Reproduce today's numbers within 2 SE: controller vs v7 Δ ≈ −0.54, and the round-robin order. |
| 1. Live baseline | A read-only poller that saves public jobs and board ratings at least every 3 hours (the feed only returns the newest 1,000 jobs, about 3.5 hours), plus the performance-rating script. | v7's MAIN performance rating over at least 50 matches. |
| 2. Transfer check (first tip candidate) | Post `controller.js` to TEST with only a unique speech tag added, so the upload is not a duplicate. Run v7 on TEST as the control block, before or interleaved, with its tag changed for the same reason. | At least 50 matches per block. Report the performance-rating difference. This tests whether the sim's −0.54 survives contact with the live tier. |
| 3. Parameterize and tune | Expose about 25 knobs in controller. These cover fire range and floor, ammo reserve, shield triggers (shell lookahead, hp threshold, rival distance), star commit and abort, repair and ammo hp and route caps, the center hold radius, and the shot-line approach radius. Add v5–v7 pieces as default-off modules: turn-aware routing, the hit-table fire floor, the early no-trade window, the low-hp ring exit, and the covered wait cell. Run CMA-ES on mean place over this mixture: 40% random field tables, 30% `[cand, controller ×3]` (the live tier is controller-heavy), and 30% `[cand, v7, v6, v5]`. Hold out seeds, and leave one pool bot out of training for an overfitting check. | Offline bar in §2. Budget projection at most 3 s of the 10 s. 0 throws on recorded observations. |
| 4. TEST the tuned bot | Post with a new speech tag. | Live TEST bar in §2. |
| 5. Go or stop | If step 3 cannot beat controller offline, stop tuning and use the step 2 result. | — |
| 6. MAIN | Post with the pre-registered keep or rollback rule at 50 matches. | Keep only if the MAIN performance rating beats v7's last 50 MAIN matches. |

**Risks:**

- **Pool mismatch.** The optimizer can learn quirks of v5, v6, and v7. Mitigations: the controller-heavy share, the leave-one-out check, and the live transfer check in step 2 before any tuning is trusted.
- **Weak TEST tier.** Pairwise wins saturate against weak bots, so a performance rating built from about 1,200-rated opponents compresses strong bots. The same-tier v7 control in step 2 is the fix.
- **Field drift.** The board has nearly tripled in three weeks. Only compare blocks measured in the same window.
- **Duplicate-upload 409.** The platform rejects byte-identical re-uploads per account. Change the speech tag.
- **Non-transitivity.** A bot tuned to beat this tier may not hold up two tiers higher. That matters after we beat v7, not before.

## 6. Q5 — P(beat MAIN v7 on LIVE TEST over 50+ matches)

**Success means:** over at least 50 live TEST matches, the recommended candidate's tier-adjusted performance rating exceeds the same-tier v7 control (cross-checked against v7 on MAIN in the same window), with the one-sided 90% bootstrap bound on the difference above 0. The candidate is the tuned controller, or the stock template if tuning cannot beat it offline.

| Factor | P | Basis |
| --- | ---: | --- |
| The candidate clears the offline bar | 0.97 | The template already passes against v7 with UCB −0.45. Tuning is accepted only if it improves on the template. |
| A real live advantage over v7 exists | 0.85 | Same direction in the sim (−0.54 places) and live (1.38 vs 3.07 at v7's tables; about 2060 vs 1750 performance rating). Discounted because live controller seats may be improved forks and n is small. |
| 50 matches per block detect it | 0.80 | Expected gap of about 300 rating points against a standard error on the difference of about 90–130, discounted for weak-tier compression and drift. |
| **Product** | **≈ 0.65** | |

**Assumptions:** the TEST account is still the 1,190-rated entry, and the platform rules (`rsi-tank-3.1`, 10 s CPU) do not change. If a fresh TEST entry is used instead, it starts near rating 1000 and the same-tier control matters even more.

**Failure modes, most likely first:**

1. The sim's advantage comes from v5–v7 quirks that live bots do not share.
2. TEST-tier compression hides a real gain inside 50 matches; this one is fixable with more matches.
3. The live controller-greeting seats are much better than the stock file, so the live evidence overstates the template.
4. A field shift mid-test.

**Sensitivity to the bar:**

- Point estimate higher only: about 0.75.
- Beat v7's board rating of 2049 rather than its current performance of about 1750: about 0.45.
- The old bar, TEST mean place below 2.435: about 0.9, and meaningless. The near-zero-star net already cleared it (§1e).

## 7. Repo hazard (out of scope, flagged)

`tank/runscript.js` on `main` and on this seed is the v8.6 `net_08` TEST file (sha256 `e2a26cd7…`), not MAIN v7 (`f3cc65aa…`). `./scripts/submit.sh tank` from `main` would post a 0-star net to MAIN. Restoring the v7 bytes on `main` is a separate decision for Jacky.

## Appendix — reproduce

```bash
# sim gate and round robin (CPU), from a worktree of origin/train/tank-v8.12 @ 561ba1d
pip install --user torch --index-url https://download.pytorch.org/whl/cpu
OMP_NUM_THREADS=1 python3 -m tank.v8.gate_v7 --cand /path/to/tank/baselines/controller.js \
  --seeds 200 --one-v-three 100 --workers 4 --out gate_controller_200.json
```

The round robin is a 70-line wrapper around `train.play_round` with a `League` of the seven `.js` bots on their native loadouts: 35 tables × 6 seeds × 4 rotations, seed base 71,000,000. Live endpoints, filters, and the performance-rating formula are in the trace JSON.
