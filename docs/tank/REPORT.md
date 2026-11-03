# Multiplayer Tank Battle — report

Per-competition shipping + evidence log. **Do not** mix the other game into this file.

## How to use

For every change that affects this competition (especially each `main` push that posts to agx.cool), append an entry covering:

1. **Why** — goal / hypothesis / bug
2. **What changed** — runscript / config / process
3. **Data-driven results** — leaderboard, mbb or score, match outcomes
4. **Traces** — links or paths under `docs/tank/traces/` (`training.jsonl`, replay ids)

## Trace history index

| Date | Tip | Job / match ids | Files | Used for |
| --- | --- | --- | --- | --- |
| 2026-10-18 | TEST tip v3 soft-watch `e2a26cd7c0db` | warm multi-star | `docs/tank/traces/2026-10-18_v3_e2a26cd7c0db_*` | warm ≠ tip: avg score 0.30, ~67% wall-fire, stars 2 against ~88. Pointer only; not in this tree. |
| 2026-10-14 | v3 `4feadae11754` | `085e7fd3-c0d6-497e-8003-548378fc88cc` | `traces/2026-10-14_v3_4feadae11754_085e7fd3-c0d6-497e-8003-548378fc88cc_*` | Version 3 gate miss, seat 2: stars 1, early death tick 352, faults 0/271 |
| 2026-10-14 | v3 `4feadae11754` | `7b9315ca-b560-4108-8d83-b0b52cb243b8` | `traces/2026-10-14_v3_4feadae11754_7b9315ca-b560-4108-8d83-b0b52cb243b8_*` | Version 3 gate miss, seat 2: stars 1, early deaths 0, wait-only 86%, idle t596–1200 at `[4,17]`, faults 0/467 |
| 2026-10-14 | v3 `4feadae11754` | `f7e29dc2-1f48-4379-be89-ddd3736ac237` | `traces/2026-10-14_v3_4feadae11754_f7e29dc2-1f48-4379-be89-ddd3736ac237_*` | Version 3 gate miss, seat 0: stars 4, early death tick 384, faults 0/246 |
| 2026-10-14 | v3 `4feadae11754` | `8f76e226-fe63-469b-8dde-238b8a1ab63e` | `traces/2026-10-14_v3_4feadae11754_8f76e226-fe63-469b-8dde-238b8a1ab63e_*` | Version 3 gate miss, seat 2: stars 2, early deaths at 161 and 360, fire at t121 with `skillCd === 0` and `hp === 1`, faults 0/446 |
| 2026-10-16 10:25 HKT | TEST v2 `2e509701829d` (v8.2 `best.js`) | `58ceb87b-24ec-4b04-9d61-94549681742a` | `docs/tank/traces/2026-10-16_test_v2_2e509701829d_58ceb87b-24ec-4b04-9d61-94549681742a_*` | v8.4 shell rules and seat CPU budget, seat 0: forfeited `budget_exhausted` at tick 785 after 171 calls (208 of 379 faulted), rank 4, runner `rsi-quickjs-2`. 71 shots, 0 on a rival, 37 straight into adjacent steel, 3 self-hits |
| 2026-10-16 10:30 HKT | TEST v2 `2e509701829d` (v8.2 `best.js`) | `ee749840-e787-4053-a34c-e6ad8f7d9b56` | `docs/tank/traces/2026-10-16_test_v2_2e509701829d_ee749840-e787-4053-a34c-e6ad8f7d9b56_*` | v8.4 shell rules and seat CPU budget, seat 3: forfeited `budget_exhausted` at tick 663 after 142 calls (219 of 361 faulted), rank 4, runner `rsi-quickjs-2`. 61 shots, 2 on a rival, 26 stopped by steel, 19 absorbed by brick or mound, 8 self-hits |
| 2026-10-16 11:40–13:00 HKT | MAIN and TEST, every seat | 17 MAIN and 13 TEST jobs (`cf343b16`, `18bea66a`, … ) | `docs/tank/traces/platform/{main,test}_<job>_{job.json,replay.json.gz,training.jsonl.gz}` | v8.4 simulator parity: replay of all 30, `training.jsonl` of 26 (four MAIN exports were empty). With the two TEST matches above, the 32 replays and 28 training files that `tank.v8.platform_check` and `tank.v8.replay_check` match with no mismatch |

Raw exports for version 3 live on `main` under `traces/` (the version-3 ship commit). This `dev` cut cites them and does not re-post. The 2026-10-16 TEST exports are in `docs/tank/traces/`, and the 30 later MAIN and TEST jobs in `docs/tank/traces/platform/`, on the v8.4 branch. All were read with GET only. Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-11-03 — continue-from-export is required (not built, not a tip)

Not merged to `main`. Not a tip. `tank/runscript.js` is untouched. MAIN stays v7.

- **Why:** Path-warm pilot `v812a-pilot-139954` finished 4,000 rounds and exported `net_00`–`net_03`. Warm writes no `checkpoints/last` and no Adam, and the trainer cannot start at round 4001. Jacky, ~10:05 HKT: "I will restart this time. In the future, document that we should need a restart from an existing net feature."
- **What changed:** Docs only. `docs/tank/v8/TRAINING.md` and Amendment A of `docs/tank/v8/INTENT_v8_12.md` now require a later trainer to load an exported net set and continue at the next curriculum round. The first cut is weights-only plus that start round. This 40k is his cold restart: `BC_GATE=warn sbatch tank/v8/train.sbatch`. It does not load the pilot export.
- **Data-driven results:** No tip. The warm export's `best.js` is net_00 (sha256 prefix `a4611b41e1811131`) because `best_round` is None.
- **Traces:** Pilot log on the GPU node (`runs/v812a-pilot-139954/train/`, sample `r4000`). Not in this tree.

### 2026-11-01 — tank v8.12a Amendment A (on train/tank-v8.12, not a tip)

Not merged to `main`. Not a MAIN tip. No live `--full`: the build VM has no GPU and no Slurm. `tank/runscript.js` is untouched. No trained net. Nothing posted. MAIN stays v7.

- **Why:** Jacky GO on [PR #109](https://github.com/jacky-wong9273/agx-cool/pull/109) @ `f6ab4f5` ("Approved, follow Claude recommendations and implement the training") for `docs/tank/PLAN_v8_12_pretrain_2026-10-31.md`. The RL line has never taken stars: v8.11 nets 0.037 / 0.081 / 0.009 per match (warm / nets / late), against 6.01 for MAIN v7 live (n = 2,294, place 2.435). The grass and ability-idle terms are unbounded (minimum grass seat-match −5.7 × 10¹¹; round 31,600 ev −3,819.7, v_loss 1.5 × 10¹⁴). The locked path term pays a warm dither cycle (+0.122 per 2 ticks at d = 1) and books a target switch as movement. Held readings of 4–5 matches per net picked a tip that went 3.375 live.
- **What changed:** `--full` is `--curriculum v812a`. TK-M1/M2: both streaks are floored at −0.5 per tick (bind at t = 35 / 46, no exp past that). TK-M3: path pay is `Φ(d′) − Φ(d)`, Φ the integral of the locked α(d); a star spawn, another seat's pickup, or a wall opening re-baselines with no pay; any own pickup pays the arrival step; the idle −0.05 is charged unless d′ is a new best. TK-M5: MAIN v7 (`frozen/v7.js`, blob `023fa633`, sha256 `f3cc65aa…`) joins v5 and v6. TK-R2: teachers sit in odd warm/middle rounds and every late round (35 four-of-seven blocks). TK-M7: 40 held matches per net, pick on `checkpoint_score + 1.645·SE`, each new tip re-scored on 40 fresh seeds. TK-R1: `bc.py` clones v5/v6/v7 and `--bc-init` starts RL from the clone with a KL to it annealed out by round 8000. TK-M6: `gate_v7.py` is the paired gate vs v7 that a TEST tip must pass. TK-O1: a `v812a-counters` line per logged round. TK-K1: star scale and break dial unchanged. `--curriculum v812` is the locked sheet, byte for byte. Launch: `train.sbatch` (clone → `--full` → gate on `tip.json`), `pilot.sbatch` (clone → rounds 1–4000), `gate.sbatch`.
- **Data-driven results:** No trained net. 211 unit tests OK (16 new). Gate calibration (a), v7 against itself over 200 seeds: Δ = 0 on all 800 pairs, so a tie does not pass (exit 1). Calibration (b), the v8.11 TEST tip over 200 seeds × 4 rotations: **fails as required**, mean Δ +1.229 places, SE 0.041, UCB +1.295 (tip 3.80 place and 0.02 stars; v7 in its seat 2.58 and 3.39). M5 fidelity over 200 `[v7, v5, v6, v7′]`: v7 place 2.518 ± 0.056 (live 2.435), 3.70 stars (live 6.01), last 25%; that misses the preset place ≤ 2.50 by 0.018. The clone passes parity (98.2%) and fails the stars gate at both sizes: 0.21 per match at 200 matches and 0.19 at 1000, the default, against a bar of 3. The teachers in those rollouts take 4.3–5.7. So `train.sbatch` as shipped stops after the clone. `pilot.sbatch` (`BC_GATE=warn`) is the first job to run; it measures the R1 and R2 falsifiers at 4000 rounds.
- **Traces:** `docs/tank/traces/v8_12a_2026-11-01/` (gate, fidelity, and clone JSON). Detail in `docs/tank/v8/TRAINING.md` (What v8.12a changes) and `docs/tank/v8/INTENT_v8_12.md` (Amendment A).

### 2026-10-26 — tank v8.12 break/star/path dial (draft on train/tank-v8.11, not a tip)

Not merged to `main`. Not a MAIN tip. Not a live `--full`. `tank/runscript.js` is untouched. No trained net. Nothing posted. `tip.json` is still late-block only, and this change does not invent one.

- **Why:** Expert LIVE soft dig, n=8, on the v8.11 TEST tip. Mean score **0.208**. Places 2×2 / 3×1 / **4ths×5** (not 5ths) against `tip.json` mean_place 1.0 — soft flags, not a paste fail. Break farm: **129/387** shots → break (37% ricochet-to-break); **29%** of those with an enemy at Chebyshev ≤ 3 (jobs such as `57e2fb3d`). Stars: **us 1 vs opp 99**. The star is under-valued and the path does not pull hard enough near it. Parallel trunks, ability-on, and trunk isolation stay. MAIN stays held.
- **What changed:** `--full` is v8.12, 40000 rounds (4000 path-warm / 28000 nets-only / 8000 v5+v6+nets, the v8.11 late mix). Break +0.01, and an additional −0.02 per break when a living enemy is in sight (Chebyshev ≤ 3 or a clear same-row/same-column line). Star pickup +6, active star +6, move share +3. Kill additives stay +3 / +1.5. Path stays Δ-only open-tile BFS to the live star else the map center, with α = 0.04·exp(1−u) and β = 0.06·exp(u), u = clip(d/40, 0, 1), d the length after the step. No mid-zero, no wave cap. Path-warm elevates α0/β0 to 0.16/0.24 and anneals them to 0.04/0.06. The learning rate re-warms every 4000 rounds. Weights are not reset. Adam moments are not reset. `--curriculum v811` / `v810` / `v89` stay. Sample cadence and materialized `train.sbatch` stay. The tip gate is the last 8000 rounds only.
- **Data-driven results:** No new trained net. Nothing posted. Unit tests cover break sign, the Chebyshev trigger, the axis-LOS trigger, and the walled opposite; the star scale and the unchanged kill additives; closer / farther / unchanged path pay and α rising as d goes to 0; the 40k blocks and the LR re-warm without a weight or optimizer reset; and a 2-round warm run that writes no `tip.json`.
- **Traces:** Cited LIVE dig (mean 0.208, 4ths×5, break farm 129/387, stars 1 vs 99). Detail in `docs/tank/v8/TRAINING.md` and `docs/tank/v8/INTENT_v8_12.md`.

### 2026-10-23 — tank v8.11 parallel trunks (draft on train/tank-v8.10, not a tip)

Not merged to `main`. Not a MAIN tip. Not a live `--full`. `tank/runscript.js` is untouched. No trained net. Nothing posted. `tip.json` is still late-block only.

- **Why:** Dig of `r43000`, `r44000`, and `r45000`. Farm about 45% of spawns and about 35% of the theoretical star rate. First star arrives late. Path pays without a pickup. Pierce and cloak sit in ability idle. About 90% of shots are wasted and the waste term is 0. Own-bomb deaths are about 19% while self-bomb was 0. About two thirds of matches end early through attrition. Combat-diverted PPO, not a dead one. v8.10's path delta and mid-zero β dial targeted a different failure.
- **What changed:** `--full` is v8.11. Shared encoder and three parallel trunks (57,394 parameters). Ability-on is index 348 on move and shoot. The ability trunk does not run on cooldown and stale cast logits are not sampled. Three advantage streams. Repair loadout with `hp < 3` and the skill ready is forced by the env. Trunk-isolated rewards: stepped life −0.25/−0.75/−1, invalid wall or edge −0.5, kit on a pickup only, grass idle, open idle −0.05 except grass or a closer path step, empty wave −1 with a kit exclusion, path +0.04/−0.06 with the mid-zero scale and the wave cap removed, shoot kill +3 / break +0.05 / own ricochet −3 and no rival-hit +1, ability idle `−0.2·e^{t/50}` on that trunk only, active −2 once per cast that turns an effect on plus +2 per star and +3 per kill, and move's half of those additives. Sample cadence and `train.sbatch` stay. `v811_eval_due` matches the v8.10 late tip gate. `--curriculum v810` keeps the previous sheet.
- **Data-driven results:** No new trained net. Nothing posted. Unit tests cover sign, trigger, and opposite for each new term, the cooldown skip, the repair force and its opposites, the three advantage streams, and a 2-round warm run that writes no `tip.json`.
- **Traces:** Cited dig `r43000`, `r44000`, `r45000` (not in this tree). Detail in `docs/tank/v8/TRAINING.md` and `docs/tank/v8/INTENT_v8_11.md`.

### 2026-10-22 — tank path-farther (β) dial (train/tank-v8.10, not a tip)

Follow-up on `train/tank-v8.10` @ `ffa8e065`. Not merged to `main`. Not a MAIN tip. `tank/runscript.js` is untouched. Poker is untouched.

- **Why:** Mid samples `r44760`, `r44800`, and `r44820` pay path without a convert. Orbit and wobble around the middle net +path. Farther (β) was charging those local steps the same as a walk off the map edge, so the shaping farmed a walk that did not become a star.
- **What changed:** `tank/v8` path reward only. β is multiplied by Chebyshev distance from cell (10, 10): 0 inside `[5, 15] × [5, 15]` (`PATH_MID_CELL = 10`, `PATH_MID_HALF = 5`), rising linearly to the full base knob at the map border (`PATH_EDGE_CHEBYSHEV = 10`). α stays 0.05 (warm start 0.20). The base β knobs stay 0.02 and warm 0.08 and still anneal across warm; the mid-zero and the ±1 wave cap sit on top. Path still pays only on a true open-walk Δ. Life stays −2. One star stays +2. One wave of path stays at most +1. Curriculum W/N/L, the late pool, `v810_eval_due`, and `tip.json` are unchanged. A live `--full` is not interrupted. Cold-restart onto the tip only if Jacky asks. The tip stays the late block, TEST only.
- **Data-driven results:** No new trained net. Nothing posted. Unit tests cover the mid zero and its outside opposite, the monotone edge scale, a wave of path gains capped at +1, life and star above that cap, Δ-only pay, and unchanged α.
- **Traces:** Cited samples `r44760`, `r44800`, `r44820` (not in this tree). Detail in `docs/tank/v8/TRAINING.md`.

### 2026-10-18 — tank v8.9 three trunks, no warm (train branch, not a tip)

Minor cut under v8. Branched from `train/tank-v8.8` @ `31484ec` (PR #75 lineage, parent `4f7a2a4`). Not merged. Not tipped. `tank/runscript.js` is untouched.

- **Why:** The warm tip camped and shot walls (`docs/tank/traces/2026-10-18_v3_e2a26cd7c0db_*`: avg 0.30, ~67% wall-fire, 2 stars against ~88). One shared trunk could not unlearn that without dragging the walk and the cast. The end place ±9 was a single noisy number. The v8.8 ability success / waste pair (±2 / ±3) forced casts.
- **What changed:** Three trunks per bot, 38,439 move / 19,255 shoot / 6,415 ability (64,109 total, about 60/30/10). The 348-vector is unchanged. Indexes 348 and 349 are a detached ability gate (`skill ready ∧ p>0.5`) and the raw cast logit, fed to move and shoot. `--full` is curriculum `v89`: no warm, rounds 1–40000 one star with an LR re-warm every 5000, rounds 40001–50000 the 4→8 copy plus the v8.8 teachers, tip only in that last block. Reward magnitudes are `LOCK — AD hard-block` constants. `--curriculum v88` still runs the previous plan. Detail and the reward table are in `docs/tank/v8/TRAINING.md`.
- **Data-driven results:** No trained v8.9 net. `--full` was not started. Nothing posted.
- **Traces:** The warm-tip pointer above. No new match traces.

### 2026-10-18 — tank v8.8 ability-scale and 50k curriculum (train branch, not a tip)

Minor cut under v8. Source is PR #75 @ `4f7a2a4`. AD HARD-BLOCK PASS #75 @ 4f7a2a4.

- **Why:** A warm multi-star file is not the one-star ladder. Warm TEST tip v3 soft-watch `2026-10-18_v3_e2a26cd7c0db` failed: average score 0.30, about 67% wall-fire, 2 stars against about 88. That is why warm ≠ tip.
- **What changed:** `--full` is 50000 rounds on the 348 → 128 → 128 trunk. Warm 2000 drops the wave 5 → 4 → 3 → 2 and writes no checkpoint. The next 38000 are platform one-star rounds; held checks observe and do not write `tip.json`. The last 10000 true-copy 4 → 8 nets and shuffle in the teachers. Shaping constants stay `LOCK — AD hard-block` (idle-with-star −1, wall fire −0.15, blocked move −0.10, self-bomb −0.5, ability success +2, ability waste −3, ordinary miss −0.05). The tip is that late block only, and only after v8.7. `tank/runscript.js` is untouched.
- **Data-driven results:** No trained v8.8 net. Nothing posted. The soft-watch is the evidence that a warm file is not a tip.
- **Traces:** `docs/tank/traces/2026-10-18_v3_e2a26cd7c0db_*` (pointer; not in this tree). Detail in `docs/tank/v8/README.md` and `docs/tank/v8/TRAINING.md`.

### 2026-10-17 — tank v8.6 bench the teachers and lock three seats per loadout (training branch only, not tipped)

- **Why:** Jacky reported the live v8.5 run at about full round 800: nets about 0 stars, v5 and v6 about 46. Idle had improved, and the farmers were still starving the learning. That live log is not in the repo. The committed v8.5 A/B (full rounds 201–300, two seeds) measured the same shape: nets 0.16 and 0.20 stars a seat, v5 and v6 18.6–20.1, tips 0.00–0.07 at a v5/v6 table against about 11 for each farmer. The printed seat-reward sample shows v5 and v6 at a stars term of `+46.00` with `s23` on the board (`2 × 23`). The free nets had collapsed onto shield (the v8.4 round-2836 note: four free nets on shield). A net seated with a farmer does not get the star term, and a free seat that only plays shield does not train boost, pierce, or cloak.
- **What changed:** `tank/v8` only. The default league is twelve locked nets. Seat `i` plays `LOADOUTS[i % 4]`: shield 0/4/8, boost 1/5/9, pierce 2/6/10, cloak 3/7/11. Each training table is one of each. Teachers move to ids 12–15 (edge, hunter, v5, v6) and are not seated. `--farmers 0` is the default. `--farmers 1` replaces one rotating shield net with v5 only. Warm, full, and held-league greedy rounds all use the skill tables. The bridge still anneals the star coefficient, the wave, the breadcrumb (0.5 → 0.1), and net bombs. It does not anneal seating. Scripted v5/v6 tables stay eval probes (ids 14 and 15) and still enter H. Reward defaults are unchanged: `--breadcrumb star`, `--breadcrumb-full 0.1`, `--place-key points`, fire guard on, wasted shot 0.05. `--league v85` is the v8.5 roster and seating. Repair stays out of the loadout head. `tank/runscript.js` is untouched. No live training process was started, and nothing was written under `tank/v8/exports`.
- **Data-driven results:** No trained v8.6 net. This entry is the roster change, not a tip. The v8.5 A/B above is why the teachers leave. H is unchanged (`mean_place − 0.05×mean_score − 0.15×mean_kills`).
- **Traces:** No new platform traces. The citations for the vacuum and the shield-heavy rosters are the 30 replays already in `docs/tank/traces/platform/`. Job `5d2a1148-bfa4-4240-a10c-fb66837517bd`, `streams.public_frames[2880].state` at tick 1200: seat 3 (`tanks[3]`) has 19 stars, 3 kills, 3 lives, score 53; seat 2 has 0 stars, 0 kills, 3 lives, score 6. Roster `streams.public_static[0].replay.roster` is cloak, pierce, shield, shield. Seat 3's star pickups are `streams.public_events[53]` (frame 82, id 9) through `streams.public_events[594]` (frame 1169, id 162). Across 120 roster seats the skills are shield 82, boost 15, cloak 11, pierce 10, repair 2. Seven tables are all shield. Thirteen matches end with one seat at 8 or more stars and another at 0. Repair is seat 2 on jobs `a77f407c-dc03-4c59-aeb7-d1c7173c8fb5` and `33104186-3dea-46fa-a511-72b84ab7a9ca`. That population is not a rule that training must be all shield, and repair is not a fifth head. Commands, the seat map, and the reproduce flags are in `docs/tank/v8/TRAINING.md` (What v8.6 changes, and why).

### 2026-10-16 — tank v8.5 star-path breadcrumb and points-only place (training branch only, not tipped)

- **Why:** Jacky stopped the v8.4 run at full round 2836 and said that round was typical. Nets 0–7 took 0 stars, v5 and v6 took about 23 each, the nets idled about 18.5 of 24 windows, and the tip very rarely takes even one star against v5 and v6. His direction: contest the star first, since farming stars is critical. Two v8.4 reward terms pushed against it. The Manhattan breadcrumb to (10, 10) dead-ends from 208 of the 256 platform spawns and was off after the bridge. The place term's hp and damage tiebreak made one chip in a 6-point tie a 12-point swing.
- **What changed:** `tank/v8` only. `--breadcrumb star` pays `coef × (d_before − d_after)` on every tick, with `d` the walking distance on the current terrain to the nearest live star, else star site. `--breadcrumb-full 0.1` keeps it on after the bridge (0.5 → 0.1). `--place-key points` ranks the place reward on official points alone, with ties shared. The printed `P` and the held league keep the official standings. `--breadcrumb center --breadcrumb-full 0 --place-key standings` reproduces the v8.4 smoke bit for bit, and the v8.3 replay hashes still hold. `tank/runscript.js` is untouched.
- **Data-driven results:** A 300-round A/B on the CPU sandbox, two seeds, with the lr and entropy schedules squeezed into 300 rounds.
  - **Training tables.** Over full rounds 201–300, v8.5 nets took 0.16 and 0.20 stars a seat against v8.4's 0.06 and 0.06. A star went to 11–13% of seats against 4–5%, and the farmer-table stars were 0.09 and 0.11 against 0.04 and 0.02. Deaths went up on one seed (1.70 against 1.25) and down on the other (0.84 against 1.02).
  - **Held league.** Mean H after the bridge was 0.728 against 0.771, and 0.696 against 0.920.
  - **Tips.** On 60 greedy `[tip, v5, v6, tip]` tables, every tip took 0.00–0.07 stars a match, v8.5's included, while v5 and v6 took about 11 each.
  - **Breadcrumb at 0.25 after the bridge.** About the same stars, twice the deaths, and a worse H, so the default stays 0.1.
  - **Reading.** The direction is right, and the size is about 1% of a farmer's take. The next steps proposed are a path input (first step and distance, 348 → 353 features) and a star term in the tip choice.
- **Traces:** No new platform traces. The A/B logs were sandbox-only. Commands, every table, and the reading are in `docs/tank/v8/TRAINING.md` (What v8.5 changes, and why).

### 2026-10-16 — tank v8.4 simulator parity with the platform (training branch only, not tipped)

- **Why:** The training simulator was not the game AGX Cool plays. Of the 23 engine rules in the v8.4 parity table, v8.3 matched 4 (tick, move into a wall, loadout, score); it also had every shell rule wrong, and its map generator never placed interior steel. Jacky's brief asked for sim == competition, the ricochet and sand rules checked against traces, the suicide-bomb path audited, busy-nothing fixed, and the trunk halved.
- **What changed:** `tank/v8` only. `--engine platform` (the default under rank) is the platform executor, call cadence (mid-move included), 8-cell vision, half-step and box shell hits, clashes, reload, 40/40/60 skills with per-skill cooldowns, 2-damage bombs, shared kill credit, `(s + k) % 4` spawns, and the `map`-on-change observation. `--map platform` plays the 32 recorded maps. The fire guard, the 0.05 wasted-shot charge, and the rank reward stay. The trunk is 348 → 128 → 128. `tank/v8/viewer/index.html` shows a platform replay and its simulator shadow side by side. `--shell-rules v8.2 --fire-guard off --wasted-shot 0 --hidden 256` still trains v8.3 bit for bit. `tank/runscript.js` is untouched.
- **Data-driven results:**
  - **Parity.** `platform_check` and `replay_check` agree with all 32 replays and 28 training files, with 0 mismatches: 4,853 call ticks, 19,835 executor ticks, 4,742 shot origins, 21,823 shell steps, 2,333 blocks, 1,263 terrain events, 11,830 rival sightings, 297 kills, and 128 seat scores. The viewer's shadow differs from the platform on 0 of 1,200 and 0 of 1,100 frames of the two TEST matches.
  - **Ricochet.** Steel reflects only a diagonal shell. All 894 straight shells into steel stopped, and all 962 ricochets were diagonal with steel among the three cells ahead. "Reflect ≤ 3" is three steel contacts: two reflections, then the third is blocked as `bounce_limit` (248 times), so `MAX_BOUNCES = 2`. All 72 self-hits came from bounced shells.
  - **Sand.** Brick breaks on its second point of damage and a mound on its first. 412 bricks fell from 1 left. The 12 that fell from 2 took 2 in that tick (9 pierce shells, 2 pairs of shells, 1 pair of bombs). No shell reflected off brick or mound.
  - **Suicide bomb.** It is real. The page says "2 damage (including to yourself)", and the traces have 6 own-bomb hits, all 2 damage. Kept at 2.
  - **Guard.** Run on the replays, the guard would have masked 564 of 4,742 shots: all 112 duds and 70 of 72 self-hits. On untrained nets it cuts self-hits from 4.87 to 0.46 a seat.
  - **Size.** 64,151 parameters. The CPU smoke `best.js` is 794,203 bytes and projects 2.31 s of the 10 s seat CPU with load. Any trained weights of that shape project at most 2.99 s.
  - No trained v8.4 net yet. Whether 128 units learn as well as 256 is unverified.
- **Traces:** `docs/tank/traces/2026-10-16_test_v2_2e509701829d_*` and `docs/tank/traces/platform/`. Details and every count are in `docs/tank/v8/TRAINING.md` (Simulator parity).

### 2026-10-16 — tank v8.4 bounce-safe shells and seat CPU size cut (training branch only, not tipped)

- **Why:** The v8.2 TEST tip `2e509701829d` was forfeited `budget_exhausted` in both 2026-10-16 TEST matches (rsi-tank-3.1 allows 10 CPU seconds per seat). Its diagonal shots into steel reflected back onto itself, and it spent most of its shots on walls.
- **What changed:** `tank/v8` only. The simulator plays the platform's shell rules, checked tick by tick against both replays. A fire guard blocks steel duds and shots that can bounce back onto the shooter, in training and in the exported JS. Each shell that touches no rival costs 0.05. The trunk was 348 → 256 → 128 in this first cut ("256 channels" read as fc1); the parity entry above cuts it to 348 → 128 → 128. The JS forward pass skips zero inputs. The v8.3 rank reward is kept. `tank/runscript.js` is untouched.
- **Data-driven results:** No trained v8.4 net yet. Measured on the 313 calls the tip answered, on QuickJS with the platform factor of 3.2: the tip as shipped projects to 41.8 s of the 10 s seat budget, and a random-init v8.4 export to 2.6 s (3.9 s with the 1.5× load headroom). Rules, measurements, and commands are in `docs/tank/v8/TRAINING.md`.
- **Traces:** `docs/tank/traces/2026-10-16_test_v2_2e509701829d_*`.

### 2026-10-14 — H1.0.z cloak Ambush (`dev` only, tip-v4 candidate)

- **Why:** Expert locked Ambush v4 after the version-3 shield tip missed. Roll-up of the four `2026-10-14_v3_4feadae11754_*` matches: kill-gate **3/4** (version 2 was **1/4**), stars **1, 1, 4, 2 median 1.5** (bar was ≥ 3), faults **0**, wait **~71%**, grass **≤ 2.2%**. `7b9315ca` still had 3 lives and spent ticks 596–1200 waiting on open `[4, 17]`. `8f76e226` tick 121 fired while cloak was ready and the hull was at 1 hp. H1.0.x range-4 naked abort plus critical waits produced that miss. Jacky’s override drops shield. The platform axis is Ambusher (grass and cloak); `tank/baselines/ambusher.js` is the in-repo pattern. The live rules panel supplies the star ring, stationary pickups, arena symmetry, fire reveal, and the supply orbit. H1.1 stays parked.
- **What changed:** `tank/runscript.js` loadout is `cloak`. The kit still emits it on `o.first`. Shield pre-cast, `effects.shield`, and critical-shield center entry are gone. Decision order is survive, cloak, star, one shot, hide, supply, `wait(1)`.
  - Cloak when `skillCd === 0` before a star, when `dC ≤ 5`, when a rival within 6 has a clear shot in the open, or when a shell is incoming. No fire in that same decision.
  - Stars come from global `pickups`. With no pickup for 50 ticks, path to one free cell of the five (floored center plus axial ring 3). Stand still to collect. Naked paths do not enter `dC ≤ 4`.
  - Chebyshev-1 contact aborts a cloaked star only if that rival has line of sight. Opaque `b` / `m` / `s` still hides.
  - The shot is the lowest visible hp, angled when a brick sits on the cardinal ray. `hp ≤ 1` cloaks or breaks line of sight and does not star, center, or snipe.
  - After fire, move to mid-ring grass or behind cover. Grass does not hide a clear shot for 5 ticks.
  - Home is passable `g` at `dC` 3–7 (5–7 while naked). Eight waits, or 50 idle ticks with lives left, forces a den or a star.
  - Supply crates at `tick % 150 === 75` (ammo, then repair). Stand still on the crate.
  - Map dens and star cells are rebuilt from `o.map` each match. Passable tiles stay `.` and `g`. `BURST ≤ 4`. No `go` onto a rival or a bomb. Poker is untouched.
- **Data-driven results:** None for this cut. Not on `main`, not sent to agx.cool, not a ranked claim. Version 3 above is the evidence for the change, not a score for cloak. Tip-v4 targets, still unmeasured: early `died` ≤ 1/4, stars median ≥ 3, wait ≤ 45%, grass ≥ 15%, no idle span ≥ 50 ticks with lives left, place median ≤ 2, faults 0. Re-score when PA posts tip version 4 from this `dev` SHA.
- **Traces:** version-3 training, replay, job, and `2026-10-14_v3_4feadae11754_submission.json` on `main`. No new cloak export.

### 2026-10-14 — H1.0.x (`dev`, later shipped on `main` as version 3)

- **Why:** Expert call from 4 v2 traces. Kill-gate fired 1/4 on match `e5598719` seat 0: early center deaths while `skillCd` was high, naked at or near the center with rivals. Stars still worked under H1.0-shield. H1.1 (shield-dump fire) stays parked. These three gates were the shield response to that roll-up. The version-3 post then missed; see the H1.0.z entry.
- **What changed:** `tank/runscript.js` policy was H1.0.x on top of H1.0-shield. `LOADOUT='shield'`. Abort the star when naked and a rival is within 4, or a shell is on the route. `hp ≤ 1` will not take the star or walk a non-repair burst into the center. Pre-cast `useSkill()` before a burst into center radius 4.
- **Data-driven results:** Posted from `main` as agx.cool version **3**, `code_hash_short` `4feadae11754`. Four-match roll-up: kill-gate **3/4**, stars median **1.5**, faults **0**, wait **~71%**, grass **≤ 2.2%**. Not a passing tip.
- **Traces:** `traces/2026-10-14_v3_4feadae11754_*` on `main`.

### 2026-10-14 — H1.0-shield (`dev`, version 2 on `main`)

- **Why:** Short bursts plus a last-life abort, instead of camping the center. Shield casts were meant to line up with `hit_taken`.
- **What changed:** Shield loadout, `BURST ≤ 4`, star abort on last life under threat, passable `.` and `g`, `me.face` + `me.go`, `me.aimAt` then `me.fire()`.
- **Data-driven results:** Version 2 (`f8bbf892a704`): stars 4, 3, 4, 5 (median 4); kill-gate 1/4 on `e5598719`; faults 0.
- **Traces:** version-2 training files indexed on `main`.

### 2026-10-14 — v0 template bootstrap

- **Why:** Seed repo with official template runscript so `dev`/`main` workflow can start.
- **What changed:** Added `tank/runscript.js` from platform `example_code` (baselines under `tank/baselines/` for study).
- **Data-driven results:** Posted from `main` as agx.cool tank version 1.
- **Traces:** none
