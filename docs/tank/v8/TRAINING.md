# Tank v8.12a training

This is how `python3 -m tank.v8.train`, `tank.v8.bc`, `tank.v8.gate_v7`, and `bash tank/v8/run.sh` train the v8.12a cut. The package is the real directory `tank/v8` (not a symlink). `tank/runscript.js` is not part of this cut. Nothing here is tipped, and this branch does not merge to `main`. Jacky is cold-starting the 40k himself (`BC_GATE=warn sbatch tank/v8/train.sbatch`, 2026-11-03). Do not tip from path-warm, and do not write `tip.json` before the late block. MAIN stays v7. A finished block must be continuable from its export; that loader is required and is not built. See [Continue from an exported net](#continue-from-an-exported-net-required-not-built).

`--full` is the v8.12a plan (`--curriculum v812a`): the v8.12 blocks (40000 rounds: 4000 path-warm, 28000 middle, 8000 late) with Amendment A of `docs/tank/v8/INTENT_v8_12.md`. `--curriculum v812` is the locked v8.12 sheet, unchanged. `--curriculum v811` is the previous sheet (80000 rounds, flat path 0.04/0.06, break +0.05, star +2). `--curriculum v810` is the sheet before that (sequential trunks, annealed path, ±1 wave cap, mid-zero β). `--curriculum v89` is the 50000-round plan (no warm, 4→8 copy, four teachers). `--curriculum v88` is the 50000-round plan with the multi-star warm. `--curriculum v87` (or `stages`) is the v8.7 10000-round A/B/C plan. `--curriculum v86` is the 50-round warm-up and the 200-round bridge.

## What v8.12a changes, and why

Jacky's GO on [PR #109](https://github.com/jacky-wong9273/agx-cool/pull/109) @ `f6ab4f5` approved `docs/tank/PLAN_v8_12_pretrain_2026-10-31.md`. The RL line has never learned to take stars: v8.11 nets took 0.037 / 0.081 / 0.009 per match in warm / nets / late, against 6.01 for MAIN v7 live. Two unbounded terms blew up v8.11's critic (ev −3,819.7, v_loss 1.5 × 10¹⁴ at round 31,600). The locked path term pays a warm dither cycle. Held readings of 4–5 matches per net picked a tip that went 3.375 live. v8.12a bounds the terms, makes the path term a potential, lets the nets see star collection (clone and seated teachers), and measures against v7 with enough matches to tell. Plan IDs are in brackets.

### Reward (move and ability trunks)

| Term | v8.12 (locked, `--curriculum v812`) | v8.12a |
| --- | --- | --- |
| Grass streak [M1] | `0.5 − 0.5·e^{t/50}`, unbounded | floored at **−0.5** per tick from t = 35 |
| Ability idle [M2] | `−0.2·e^{t/50}`, unbounded | floored at **−0.5** per tick from t = 46 |
| Path [M3] | `+α(d′)` per cell closed, `−β(d′)` per cell opened | **`Φ(d′) − Φ(d)`**, `Φ(d) = −∫₀^d α(x) dx`, α the locked α(d); β0 unused |
| Target change [M3] | booked as movement (−0.77 to −7.91 after a pickup) | re-baseline, pay 0 |
| Own pickup [M3] | last live star only counts as arrival | any own pickup pays `Φ(0) − Φ(mark)`, then re-baselines |
| Idle −0.05 [M3] | off grass and path pay ≤ 0 | off grass and d′ is not a new best for the current target |

Everything else on the v8.12 sheet stays: star +6 / +6 / +3, break +0.01 / −0.02 in sight [K1], kill +3, own ricochet −3, life stepped, invalid, repair kit, empty wave. With the new idle rule a 2-tick away-and-back cycle costs −0.10, the same as standing still. A pickup tick pays the arrival step and the next tick pays 0. Approaching from 10 cells pays 0.962 (locked: 0.974).

### Teachers and seating [M5, R2]

`frozen/v7.js` is the MAIN v7 file, git blob `023fa633`, sha256 `f3cc65aa…` (`frozen/PROVENANCE.md`), id 6. The pool is the four nets, v5, v6, and v7. Warm and the 28000 middle rounds: even rounds are the four nets; odd rounds walk the 35 four-of-seven blocks in order, seats rotated. The 8000 late rounds walk that cycle every round. The first block is the four nets, so 1 odd round in 35 is still nets-only. The round line reads `seating=quad` or `seating=teachers-4of7`.

### Clone, then RL [R1]

`run.sh bc` rolls out `[v5, v6, v7, v7′]` (half the matches with a fresh net in the last seat), labels each teacher sample with the step the simulator realised, and fits one ParallelNet (masked cross-entropy per head, value MSE on the v8.12a returns, loadout inputs randomised). Two gates: parity ≥ 95% (labels replayed through `commands_from_split` reproduce the realised step) and ≥ 3 stars per match for the greedy clone as `[bc, v7, v5, v6]`. `--bc-init bc.pt` loads the clone into all four nets and adds `β_t·KL(π_θ ‖ π_BC)` per trunk to PPO, β 0.1 at round 1 falling linearly to 0 at round 8000.

### Held eval and the pick [M7]

Each reading plays 20 four-net matches and 80 `[net, v7, v5, v6]` tables: 40 matches per net. The reading keeps `se_place`. A net's top-3 and `tip.json` rank on `checkpoint_score + 1.645·SE`. When a reading writes a new `tip.json`, the pick replays on 40 fresh-seed matches (seed offset 900001 + round); `tip.json` keeps `selection`, `fresh`, and `drift`. That is 100 matches per reading, about 130 s, on the `v812_eval_due` cadence (56 nets-block and 40 late readings).

### Gate vs v7 [M6]

`run.sh gate --cand <top1.pt | best.js | v7>` plays, for each of 200 held seeds and 4 rotations, `[cand, v7, v5, v6]` and the same seed with a second v7 in the candidate's seat. Δ is the candidate's place minus that v7's place. Pass is mean Δ + 1.645·SE < 0 with SE over seeds. Exit 0 on pass, 1 on fail. `--fidelity 200` is the M5 check (`[v7, v5, v6, v7′]`).

### Counters [O1]

One line after each logged round, net seats only:

```
  v812a-counters net_seats=4 stars/match=0.000 teacher_stars/match=none rebase=221 dither_d<=11=34 grass_floor_ticks=0 ability_floor_ticks=0 path_pay=+7.658 breaks=60 breaks_in_sight=17 bc_beta=off
```

`rebase` is target-key changes, `dither_d<=11` away-then-back pairs near a target, `*_floor_ticks` ticks the M1/M2 floors bound. `bc_beta` is the KL weight and the mean KL when `--bc-init` is on. The plan's pilot reads (TK-O2): nets' stars/match above v8.11 warm's 0.037, teacher rounds above nets-only rounds by more than 2 SE by round 8000, no `ev` below −1 in `ppo-diag`.

### Measured on the build VM (CPU, no GPU)

| Check | Result |
| --- | --- |
| Unit tests | `python3 -m unittest tank.v8.tests.test_v8`: 211 tests OK, 16 new in `V812ATests`. 9 skip because their platform trace fixtures are not in this train tree |
| Gate calibration (a), v7 vs v7, 200 seeds | Δ = 0 on all 800 pairs (SE 0, UCB 0), so it does not pass; the rule is strictly below 0. Exit 1. Four copies of v7 average place 2.500 |
| Gate calibration (b), v8.11 TEST tip `best.js` (live 3.375), 200 seeds | **fails as required**: mean Δ +1.229, SE 0.041, UCB +1.295. Tip 3.80 place / 0.02 stars; v7 in its seat 2.58 / 3.39 |
| M5 fidelity, 200 × `[v7, v5, v6, v7′]` | v7 mean place 2.518 ± 0.056 (live 2.435), 3.70 stars/match (live 6.01), last 25%. Misses the preset rule (place ≤ 2.50) by 0.018 |
| Clone, 200 matches | parity **98.2%** (pass). Greedy clone 0.21 stars/match, place 3.89 (**fails** ≥ 3). Teachers in those rollouts: v5 5.6, v6 4.9, v7 4.5 |
| Clone, 1000 matches (the `train.sbatch` default), 1.24M samples | parity **98.2%** (pass). Held accuracy move 0.754, aim 0.856, fire 0.931, cast 0.931. Greedy clone **0.19** stars/match, place 3.82 (**fails** ≥ 3). Teachers: v5 5.7, v6 5.3, v7 4.3 |
| v8.12a, 3 rounds `--full` CPU | 0.7–0.9 s per round of play. Banner `sheet=v812a … teachers=v5,v6,v7 seating=odd-4of7+late-4of7 pick_z=1.645 fresh_rescore=on` |

Reading. The gate separates the v8.11 tip from v7 by about 30 SE, in the direction live measured. Sim v7 takes fewer stars than live, likely because all three of its rivals (v5, v6, a second v7) are star farmers splitting one star (not tested). Its place is within 1.5 SE of live. The gate stays usable, with that caveat recorded. The labels are right (98% of re-simulated steps match), and five times the data barely moves the clone in closed loop (0.21 → 0.19 stars). Waits are 57% of the teachers' move labels, and the clone's move accuracy is 0.75. Its errors compound into a tank that stands still: a closed-loop drift, not a data-size problem. So `train.sbatch` as shipped, with the strict gate the plan set, **stops after the clone**. Jacky chooses how to go on:

- `BC_GATE=warn`: RL starts from the clone, with the KL annealed out by round 8000.
- `SKIP_BC=1`: plain v8.12a RL, with M1–M7 and R2 only.

`pilot.sbatch` already defaults to `BC_GATE=warn`. It measures the R1 falsifier (clone-initialised nets below 1 star/match after 4000 RL rounds) and the R2 falsifier, so it is the job to run first. Training the clone on its own states (DAgger, with the JS teacher queried in shadow on the clone's states) is the usual fix for this kind of drift. It is not in the approved plan and is not built. Raw outputs are in `docs/tank/traces/v8_12a_2026-11-01/`.

### Start the v8.12a run

No GPU and no Slurm on the build VM, so no job was started here. Jacky runs these on his GPU node. The sbatch format is locked (`-p batch`, `conda activate base`, tree `~/tank` with `tank/v8/run.sh`). Do not edit the partition or the conda lines. See `docs/TRAINING_SBATCH.md`.

```bash
cd ~/tank && mkdir -p runs/slurm
sbatch tank/v8/pilot.sbatch   # TK-O2, run first: clone (400 matches, BC_GATE=warn), then rounds 1-4000
sbatch tank/v8/train.sbatch   # clone (1000 matches, strict gates), --full, then the v7 gate on tip.json
                              # measured above: the strict stars gate stops this job after the clone;
                              # BC_GATE=warn sbatch tank/v8/train.sbatch  or  SKIP_BC=1 sbatch tank/v8/train.sbatch
CAND=tank/v8/runs/v812a-<job>/train/checkpoints/net_00/top1.pt sbatch tank/v8/gate.sbatch
```

By hand, from the repo root:

```bash
bash tank/v8/run.sh bc --out runs/v812a/bc --matches 1000 --workers 8
bash tank/v8/run.sh --full --bc-init runs/v812a/bc/bc.pt --out runs/v812a/train
bash tank/v8/run.sh gate --cand runs/v812a/train/checkpoints/<tip.json weights> --out runs/v812a/gate_tip.json
```

| Artifact | Written by | When |
| --- | --- | --- |
| `bc/bc.pt`, `bc/bc.json` (gates, parity, stars, fit history, teacher sha256) | `bc` | before RL |
| `train/logs/train_*.txt` (banner, round lines, `ppo-diag`, `v812a-counters`) | trainer | every round |
| `train/net_XX.js`, `train/net_XX.weights.json`, `train/best.js`, `train/summary.json` | trainer, end of process | every finished run, including warm-only. Warm `best.js` is net_00 because `best_round` is None. That file is the export default, not a pick and not a tip |
| `train/checkpoints/net_XX/top{1,2,3}.pt` + `.json` (with `se_place`, `pick_score`) | trainer | each held reading from round 4500 |
| `train/checkpoints/tip.json` (+ `selection`, `fresh`, `drift`) | trainer | late block (rounds 32001–40000) only |
| `train/checkpoints/last/net_XX.pt` | trainer | a held reading, or the end of a run that is past path-warm. A warm-only finish does not write this directory. The log line still names the path |
| `gate_tip.json` (Δ, SE, UCB, pass, per-rotation, 1-vs-3) | `gate` | after the run |

### Continue from an exported net (required, not built)

Jacky, 2026-11-03 ~10:05 HKT: "I will restart this time. In the future, document that we should need a restart from an existing net feature."

Path-warm of `v812a-pilot-139954` finished (`warmup_ran=4000/4000`, `rounds_ran=4000/4000`). The process exported the four nets and wrote `samples/r4000`. It did not write `checkpoints/last` and it did not write Adam: `save_last` is skipped when `rounds_ran` is still inside path-warm, and `save_last` stores weights only even when it does run. `summary.json` records `best_round: null`. `best.js` is `net_00` (shield, sha256 prefix `a4611b41e1811131`) because an empty held report selects index 0. Parity on that export was feature `0` and forward `5.684e-14`. There is no `--load-export` and no `--start-round`. A new `bash tank/v8/run.sh --full` always begins at round 1, from `--bc-init` or from fresh Gaussian weights.

This 40k is the cold restart he chose for this one time: `BC_GATE=warn sbatch tank/v8/train.sbatch`. It trains a new clone and plays rounds 1–40000. It does not load `runs/v812a-pilot-139954/train/net_0X.weights.json`. Do not tip those warm files. MAIN stays v7.

**Every later tank train must be able to continue from an existing exported net set at a curriculum boundary.** Cold BC plus round 1 stays the way a new run starts. It does not satisfy this requirement, and it is not how a finished path-warm joins the 28k nets block.

First cut, weights only plus a start round. Not built in this change. There is no `continue.sbatch`. A launcher that loaded warm `net_00`–`net_03` and started at round 4001 would need `--load-export` and `--start-round`, and the trainer does not have those flags.

- Load `net_00` through `net_03` from `net_XX.weights.json` in that directory. Each file is `{"loadout", "sha256", "state"}`. `state` is `export_state`: float32 lists, a `*_shape` for each tensor, `in_dim`, `arch` (`v811` on this trunk), and `hidden`. The trainer loads `state`. The sibling `net_XX.js` is the same weights for the platform. Seat order is the training order: 0 shield, 1 boost, 2 pierce, 3 cloak.
- Also accept `checkpoints/last/net_XX.pt` when that directory exists. Path-warm does not create it.
- Start at a curriculum round. After this path-warm the round is **4001** (first nets-only round). The log reads `round 4001/40000`. Learning rate, entropy, path α0/β0, seating, and the BC β are the v8.12a settings for that round: nets block, train LR cold-start from 0 toward `--lr` 1e-3, entropy bonus back at `--entropy`, path pair already 0.04/0.06, round 4001 odd so `seating=teachers-4of7`, β still on and off at round 8000. When `summary.json` is present, the start round must be `rounds_ran + 1`.
- New Adam. Path-warm saves no moments. Round 4001 is already the schedule's LR cold start, so fresh moments match that boundary. Do not describe the load as a restored optimizer.
- Policy weights come from the export. `--bc-init` may still point at the `bc.pt` those weights were trained against, so the KL reference stays the old clone while β is on. A new clone must not replace the four nets.
- The loader checks each net's sha256 against the `sha256` field in its `weights.json`. A warm export does not write `tip.json`.

Out of scope for the first cut: restoring Adam, the RNG, or a process that died mid-block. The gap this pilot hit is the block boundary.

Time budget: v8.11 rounds took 1.82 s on the 4060 box, so 40000 rounds are about 20 h. Held eval adds about 3.5 h, fresh re-scores up to about 1.4 h, the clone about 10 min, and the gate about 10 min on 8 CPUs. `train.sbatch` asks for 48 h, the locked site line. A TEST tip needs the gate to pass, then Jacky's tip go. MAIN stays v7.

## What v8.12 changes, and why

This is the locked sheet, still `--curriculum v812`. v8.12a above changes it only where the table there says so.

Expert LIVE soft dig, n=8, on the v8.11 TEST tip. Mean score **0.208**. Places were 2×2, 3×1, and **4ths×5** — not 5ths — against `tip.json` mean_place 1.0. Those are soft flags, not a paste fail. Break farm: **129/387** shots went into a break (37% ricochet-to-break), and **29%** of those breaks had an enemy at Chebyshev ≤ 3 (jobs such as `57e2fb3d`). Stars: **us 1 vs opp 99**. The star is under-valued, and the path is not pulling hard enough when the tank is already close to it. v8.11's parallel trunks, ability-on bit, trunk isolation, repair force, three GAE streams, sample cadence, and late-only tip stay. MAIN stays held. This cut does not invent a `tip.json`.

### Break dial (shoot)

| Signal | Pay |
| --- | --- |
| Breakable finished | **+0.01** (was +0.05) |
| That break, with a living enemy in sight | **additional −0.02** |

In sight means a living rival at Chebyshev ≤ 3, or on the same row or the same column with no steel, brick, or mound strictly between. Water, grass, and open ground do not block. The check runs when the tile breaks, before that cell opens, so the wall being broken still blocks the axis line. Chebyshev does not look at the wall. A dead seat does not count. Cloak and grass do not hide a seat from this dial. Net with someone in sight: +0.01 − 0.02 = **−0.01**. Nobody in sight: **+0.01**. The two numbers are booked as `shoot_break` and `shoot_break_sight` so each sign is visible. `sh_see` is the sight column.

### Star scale

| Signal | v8.11 | v8.12 |
| --- | --- | --- |
| Star pickup (move) | +2 | **+6** |
| Ability active per star | +2 | **+6** |
| Move half-share per active star | +1 | **+3** |
| Ability active per kill / move half | +3 / +1.5 | unchanged |
| Shoot kill | +3 | unchanged |

The active −2 is still once, on the cast tick that turns an effect on. A star during an effect is +6 pickup and +3 share on move, and +6 on ability.

### Path

Open-tile BFS to the live star, else the map center (10, 10). Pay only on a change of that length. `d` is the length **after** the step. `d_max` is 40 (the 21-map corner-to-corner Manhattan span; there is no diameter constant, and `PATH_FAR` = 42 is the unreachable sentinel). `u = clip(d / 40, 0, 1)`.

```
α(d) = 0.04 · exp(1 · (1 − u))
β(d) = 0.06 · exp(1 · u)
```

α rises and β falls as `d` goes to 0. Closer pays `+α(d)` per cell. Farther pays `−β(d)` per cell. An unchanged length pays 0. There is no mid-zero scale and no wave cap. A long closing walk can pay more than 1 in one wave.

Path-warm (rounds 1–4000) elevates α0 and β0 only. Round 1 is α0 = 0.16, β0 = 0.24, four times the locked pair, the same multiple v8.10 used on its flat dial. They anneal linearly to 0.04 / 0.06 by round 4000 and stay there. γ and `d_max` do not move. The exp formula is on for the whole run. v8.11 had no elevated path sheet. v8.10's elevated sheet included the mid-zero and the ±1 cap, which this cut does not restore.

### Curriculum `v812`

| Block | Rounds | Who sits | Path α0 / β0 | Learning rate | Held check |
| --- | --- | --- | --- | --- | --- |
| Path-warm | 1–4000 | 4 nets, one match | 0.16 / 0.24 annealing to 0.04 / 0.06 | peak 5e-3, floor 5e-4 | none, and no `tip.json` |
| Nets-only | 4001–32000, seven blocks of 4000 | 4 nets, no teacher | 0.04 / 0.06 | train schedule, cold start at 4001, peak `--lr` 1e-3, floor 1e-4, re-warm every 4000 | every 500 rounds, observe only |
| Teachers | 32001–40000, two blocks of 4000 | 4 of 6: the four nets plus v5 and v6, same mix as v8.11 late | 0.04 / 0.06 | same train schedule, re-warm at 32001 from the nets floor, not a third peak | every 200 rounds, this block can tip |

The re-warm is the learning-rate schedule only. Round 1 of a block ramps over 50 rounds. The first block of path-warm and the first block of nets-only enter at LR 0. Each later block enters at the previous block's last LR and ramps back toward that schedule's peak. Weights are not reset. Adam moments are not reset: the trainer builds one Adam per net before the loop and only writes `param_groups["lr"]`. There is no 4→8 copy.

Architecture is the v8.11 one. Shared encoder, three parallel trunks, 57,394 parameters. Ability-on is index 348. The ability trunk does not run on cooldown. Three advantage streams. Repair loadout with `hp < 3` and the skill ready is still forced by the env, and that heal is still not a kit bonus. Sample cadence is unchanged (at most one per 100 rounds through round 1000, then one per 1000). `tank/v8/train.sbatch` stays a real file. `v812_eval_due` writes nothing in path-warm. A held check can write `tip.json` only in the teachers block. A 2-round run is warm and writes none.

The locked INTENT for this cut is `docs/tank/v8/INTENT_v8_12.md`.

## What v8.11 changes, and why

`--curriculum v811` keeps the plan below. `--full` no longer selects it.

Dig of the mid-net samples `r43000`, `r44000`, and `r45000` (not in this tree). The nets are farming the map and arriving at the first star late. About 45% of spawns and about 35% of the theoretical star rate sit in that farm. Path still pays when the star is not picked up. Pierce and cloak sit in ability idle. About 90% of shots are wasted, and the waste reward on this sheet is 0, so the shoot trunk is not told. Own-bomb deaths are about 19% of deaths, while the old self-bomb term was 0. About two thirds of matches end early through attrition. That is a combat-diverted PPO, not a dead one. v8.10's path delta and the mid-zero β dial were aimed at a different failure (path paid for an orbit that never became a star). v8.11 replaces the reward sheet and the trunk wiring for this dig. The 10k/60k/10k schedule, the late pool, the sample cadence, and the late-only tip stay.

### Architecture

Feedforward. No RNN. One shared encoder reads the 348-vector (`enc` 96, 64). Three trunks read that encoding in the same forward. Ability does not run first and does not hand a gate or a cast logit to move or shoot.

| Trunk | Reads | Widths | Heads |
| --- | --- | --- | --- |
| Encoder | 348 map features | 96, 64 | none |
| Move | encoder + ability-on | 72, 64 | move, value |
| Shoot | encoder + ability-on | 48, 40 | aim, fire, bomb, value |
| Ability | encoder only | 24, 20 | cast, loadout, value |

`parallel_param_counts()` totals 57,394. The encoder is counted once. A move update reaches the encoder and the move trunk. It does not reach `ability_fc`. A cast update reaches the encoder and the ability trunk. It does not reach `move_fc`.

Ability-on is index **348**. It is not part of `encode_obs`. `v811_input_ranges()` names it. The bit is 1 while shield, cloak, boost, or pierce is still counting, else 0. Repair is instant and does not count. Spawn guard does not count. Move and shoot concatenate it after the encoder. The ability trunk does not receive it.

On cooldown the ability trunk is not executed. The cast logits for that row are zeros from this forward, not a buffer from the previous ready forward. The trainer does not sample them. `ability_policy` and `ability_value` are 0, so the ability policy loss and the ability value loss skip the row. GAE still runs on the ability reward stream, and the return carries back to the last tick the trunk did run.

Three advantage streams, one per trunk, from `reward_move` / `reward_shoot` / `reward_ability` and the matching value head. There is no value head on the sum of the three rewards.

Repair loadout only: `hp < 3` and `skill_cd <= 0` inserts a skill command in `Match.finish` before the tick runs. The trainer records cast 1 with `ability_policy` 0, so PPO does not imitate a forced action. Shield, boost, pierce, and cloak never take this path. A repair seat at full hull, or one still on cooldown, does not either. The kit bonus is the pickup only. The forced heal does not pay `+(2.5 − hp_before)`.

### Reward sheet

Each term is booked on one trunk. There is no dense points-rank. Idle and the active additives are not copied onto all three trunks.

The active **−2** is once, on the cast tick that turns an effect on. It is not charged on every tick of the duration: a 30-tick shield at −2 a tick would be −60 and could not pay for itself. `+2` per star and `+3` per kill are booked on the tick they happen while the effect is still up. Move receives half of those additives only (`+1` per star, `+1.5` per kill), not half of the −2. Ability still books the full `+2` / `+3`. Move also books its own `+2` star pickup, and shoot its own `+3` kill. A star picked up during an effect is therefore `+2` pickup and `+1` share on move, and `+2` on ability. A repair cast does not pay −2, because repair does not leave an effect up.

| Trunk | Term | Amount | When | Opposite |
| --- | --- | --- | --- | --- |
| Move | star | +2 | pickup | no pickup pays 0 |
| Move | life | −0.25 / −0.75 / −1 | lives left 2, then 1, then 0. The three sum to −2 | a count other than 2, 1, 0 pays 0 |
| Move | invalid | −0.5 | go blocked by steel or by the map edge | brick, mound, water, and a rival hull pay 0 |
| Move | kit | +(2.5 − hp before) | repair pickup | an ability heal, including the forced repair, pays 0 |
| Move | grass | +0.5 − 0.5·e^(t/50) | consecutive grass ticks, t starts at 1. Negative for t > 0 | off grass the grass term is 0 and the streak resets |
| Move | idle | −0.05 per tick | alive, not on grass, and this tick's path Δ is not closer | grass, or a closer path step, pays 0. A farther step still pays −0.05 |
| Move | empty wave | −1 | tick multiple of 50, alive, and the wave had no kill, no star, and no kit | a kill, a star, or a kit clears it. A rival hit does not. A dead seat pays 0. An early finish before the 50-tick mark pays 0 |
| Move | path | +0.04 / −0.06 per open-walk cell | distance to the live star, else (10, 10), changed this tick | unchanged distance pays 0. Dead drops the mark and pays 0 |
| Shoot | kill | +3 | a rival death credited to this seat | an own bomb or own shell pays 0 |
| Shoot | break | +0.05 | a breakable tile this seat finishes | a hit that does not break pays 0 |
| Shoot | ricochet | −3 | this seat's own shell, after at least one bounce, hits this seat | an own bomb pays 0. A fresh shell pays 0 |
| Shoot | rival hit | 0 | a non-killing hit on a rival | there is no +1 chip |
| Ability | idle | −0.2·e^(t/50) | skill ready, alive, effect down, t starts at 1 | cooldown, a cast, or an effect up resets it. Move and shoot do not receive this term |
| Ability | active | −2 once, then +2 per star and +3 per kill | −2 on the cast tick with the effect up. The additives on the event tick while the effect stays up | effect down pays none of it. A later tick of the same effect does not charge −2 again |

Path is Δ only. β is 0.06 in the middle and on the edge. The mid-zero scale is not called on this sheet. There is no wave cap: a long closing walk can pay more than 1 in one wave. v8.10's anneal (0.20/0.08 down to 0.05/0.02) and its ±1 cap stay on `--curriculum v810`.

### Schedule and tip

Blocks, seating, warm learning rate, late pool (v5 + v6 + the four nets, no edge-cleaner, no kill-focus), and `v811_eval_due` match v8.10. A held check can write `tip.json` only in the late block. Warm writes none. A 2-round run is warm and writes none. This cut does not invent an early tip and does not tip MAIN.

Samples stay staged: at most one per 100 rounds through round 1000, then one per 1000. `--sample-every 0` writes none. A positive `--sample-every N` is a flat override. `tank/v8/train.sbatch` is a real file in this folder.

The locked INTENT for this cut is `docs/tank/v8/INTENT_v8_11.md`.

## What v8.10 changes, and why

`--curriculum v810` keeps the plan below. `--full` no longer selects it.

v8.9's live `--full` (`tank/v8/exports/samples/`, commit `3b1b5467`) already plays one star and pays the path, and the nets still lose the star to the farmers.

```bash
bash tank/v8/run.sh --full                         # v8.10: 10000 warm, 60000 nets-only, 10000 late
bash tank/v8/run.sh --full --curriculum v89        # v8.9: 50000 rounds, three trunks, no warm
bash tank/v8/run.sh --full --curriculum v88        # v8.8: warm, then one star, then the late tip
bash tank/v8/run.sh --full --curriculum v87        # v8.7 stages (stages is the same plan)
bash tank/v8/run.sh --full --curriculum v86        # v8.6: 50 warm rounds, then the 200-round bridge
bash tank/v8/run.sh --full --league v85            # v8.5 exactly
```

## What v8.10 changes, and why

v8.9's live `--full` (`tank/v8/exports/samples/`, commit `3b1b5467`) already plays one star and pays the path, and the nets still lose the star to the farmers.

- Pre-late, four nets share the one star but the count stays low. `r39000` match 1 ends with stars 3, 3, 0, 3. `r39540` is 1, 4, 0, 3. `r39800` is 2, 2, 1, 1. Mean `move_path` on those rounds is +4.29, +4.66, and +4.86, next to `move_life` −5.50. The walk is paid. The star is not taken often enough.
- Late, v5 and v6 take the board. `r49880` match 1: v6 (bot 11) finishes on 15 stars; the three nets finish on 1, 1, and 0, each with `mv_life` −6.00 and `mv_path` +5.60, +4.78, +5.85. Tick 317 kills net 4 (seat 3). Tick 318 v6 picks up the star. Match 2: v5 finishes on 10 stars and three lives; the nets are on 1, 1, and 0.
- Edge-cleaner and kill-focus do not teach that contest. `r40660` match 1: edge-cleaner 0 stars, kill-focus 0 stars, and the idle term is −89269 and −37177. `r49880` match 3: kill-focus 0 stars, edge-cleaner 0 stars. `r46760`'s mean idle is about −2.2e6, which is those two teachers, not the nets.

So the next run is longer, the path is louder only while the nets are learning the walk, and the late table is the two farmers that actually take stars.

### Curriculum `v810`

The platform rule does not change. Every block is still one live star per 50 ticks, on the five sites. Warm is not the v8.8 multi-star populate.

| Block | Global rounds | Who sits | Path α / β | Learning rate | Held check |
| --- | --- | --- | --- | --- | --- |
| Warm | 1–10000, two blocks of 5000 | 4 nets, one match | 0.20 / 0.08 annealing to 0.05 / 0.02 | peak 5e-3, floor 5e-4, re-warm at round 5001 | none, and no `tip.json` |
| Nets-only | 10001–70000, twelve blocks of 5000 | 4 nets, one match, no teacher | 0.05 / 0.02 | separate schedule, peak `--lr` 1e-3, floor 1e-4, cold start at 10001, re-warm every 5000 | every 500 rounds, observe only |
| Late | 70001–80000, two blocks of 5000 | 4 of 6: the four nets plus v5 and v6 | 0.05 / 0.02 | same train schedule, re-warm at 70001 from the nets-only floor, not a third peak | every 200 rounds, this block can tip |

There is no 4→8 copy and no second match. Edge-cleaner (`edge.js`) and kill-focus (`hunter.js`) are not in the pool.

Late membership is every 4-subset of `(0, 1, 2, 3, v5, v6)`, in lexicographic order, fifteen blocks, then it repeats. Each id sits in ten of the fifteen, so each net gets the same number of seats and the same number of seats beside a farmer (nine of its ten). Seat order rotates inside the four. It is not a fresh shuffle each round.

### Why the path dial moves, and why the cap does not

Life stays **−2** flat, and one wave of path stays clipped at **±1**. ±1.5 would let a wave of walking approach a life, so the cap is not raised. Warm only raises the per-cell step: α 0.20 and β 0.08, four times 0.05 and 0.02, same ratio. Five cells of closing fill the +1 cap (0.20 × 5 = 1), instead of a 16-cell walk paying about 0.80 and never binding. The step anneals linearly across the 10000 warm rounds and is the v8.9 dial from round 10000 on. Signs stay closer-positive, farther-negative, unchanged 0. The target is still the open-tile BFS to the live star, else cell (10, 10). Standing in the mid is still not a penalty. β is additionally 0 inside the near-middle box and scaled up toward the edge (see Path-farther (β) is zero in the near middle). The term is still move-only.

Warm's Adam is its own schedule. Round 1 is 5e-3 / 50. Round 50 is 5e-3. Round 5000 is 5e-4. Round 5050 is 5e-3 again. Round 10001 starts the train schedule at 1e-3 / 50, not at 5e-3 and not by continuing 5e-4 up toward 5e-3. `--lr` changes the train peak only. Weights and Adam moments are not reset at either boundary.

### Path-farther (β) is zero in the near middle

**Why.** Mid samples `r44760`, `r44800`, and `r44820` pay path without a convert. An orbit or a wobble around the middle still nets +path. Farther (β) was charging those local steps the same as a walk off the map edge, so the shaping farmed a walk that did not become a star. Life stays **−2**. One star stays **+2**. One wave of path has to stay under both.

**What.** α is unchanged: `V89_PATH_CLOSER` is 0.05, and the warm start `V810_PATH_CLOSER_WARM` is 0.20. The base β knobs are unchanged too (`V89_PATH_FARTHER` 0.02, warm `V810_PATH_FARTHER_WARM` 0.08) and still anneal linearly across the 10000 warm rounds. On top of that annealed knob, β is multiplied by Chebyshev distance from map mid `(10, 10)`:

| Distance from (10, 10) | β scale |
| --- | --- |
| Chebyshev `d ≤ PATH_MID_HALF` (5) | **0**. Box `[5, 15] × [5, 15]`, 11×11 |
| `5 < d < 10` | `(d − 5) / 5`, monotone |
| `d = PATH_EDGE_CHEBYSHEV` (10), the map border | **1** (full annealed β) |

`PATH_MID_CELL` is 10. `PATH_MID_HALF` is 5. `PATH_EDGE_CHEBYSHEV` is 10. The two 10s are different jobs: the mid coordinate, and the border radius. A 10×10 box cannot sit on cell 10, so the window is the centered 11×11. An edgeward step that stays inside the box pays 0 on β. The cell is the one the tank occupies when the Δ is booked.

Path still pays only on a true open-walk Δ (the BFS length change). Unchanged distance pays 0 at every level. There is no flat or level distance wage. Closer stays `+α` per cell, inside the box and at the edge. The wave cap stays **±1** (`V89_PATH_WAVE_CAP`). Warm does not raise it. The sum of path gains in a wave is at most +1, which is under `|life|` (−2) and under a star (+2).

This cut does not interrupt a live `--full`. Cold-restart onto a new tip only if Jacky asks. The tip gate is still the late block, and it is a TEST tip. No MAIN tip. `v810_eval_due` and `tip.json` are unchanged.

### What stays from v8.9

Three trunks, bomb on the shoot head, dense rank +0.15 / +0.05 / 0 / 0 on the move trunk only, life −2 on lives 1, 2, and 3, ability idle −0.1 · exp(t/80) and the effect additives, no ammo-waste charge. `tank/v8` stays a real directory.

The tip gate is unchanged: a held check can write `tip.json` only in the late block. A 2-round smoke is warm and writes none. `tank/runscript.js` is not written.

### Standing ops (Jacky 2026-10-21)

**Why.** A flat `--sample-every 20` on an 80000-round run writes about 4000 readable dumps. Jacky reads those by hand. The standing cadence keeps a look at the opening and then thins out. `tank/v8/train.sbatch` is how a copied `tank/` folder is submitted. A train branch that drops that file, or replaces it with a symlink, does not submit.

**What.** Omit `--sample-every` and the trainer uses the built-in staged default. Rounds 1–1000 write a sample on 100, 200, …, 1000 (at most one per 100 rounds). After round 1000 the trainer writes one sample per 1000 rounds (2000, 3000, …). `--sample-every 0` writes no samples. A positive `--sample-every N` is a flat override and is not the default. The round number is the phase round the log already prints (`round N/cap`, or `warm N/cap` when that phase exists).

`tank/v8/train.sbatch` stays a real file in `tank/v8` on train branches, not a symlink. Copy `tank/` and submit from that folder. This does not change the tip gate: a held check can write `tip.json` only in the late block.

### Input features

`feature_ranges()` is the 348-vector. `split_input_ranges()` adds the two ability-ahead inputs that move and shoot read. `start` is inclusive and `end` is exclusive.

| Purpose | Indexes | What |
| --- | --- | --- |
| tick | 0:1 | match clock, tick / 1200 |
| loadout | 1:5 | shield, boost, pierce, cloak one-hot |
| self | 5:30 | position, facing, hp, ammo, cooldowns, effects, score, center offset |
| rivals | 30:69 | three nearest rivals, 13 values each |
| pickups | 69:117 | eight nearest pickups, star / repair / ammo |
| shells | 117:159 | six nearest shells, including whether the shell is closing |
| bombs | 159:175 | four nearest bombs and their fuses |
| tiles | 175:325 | 5×5 terrain, six tile types |
| board | 325:341 | four seats: score, lives, alive, and whether it is me |
| events | 341:348 | hit taken, hit dealt, pickup, died, respawn, kill, rejected |
| ability gate | 348:349 | 1 when `skillCd` is 0 and cast p>0.5, else 0. Not part of `encode_obs` |
| ability logit | 349:350 | raw cast logit, cast minus none, detached. Not part of `encode_obs` |

## What v8.9 changes, and why

### Warm-tip camp and wall-fire become three trunks

A warm multi-star file taught the single trunk to camp and shoot walls. The traces `docs/tank/traces/2026-10-18_v3_e2a26cd7c0db_*` are that failure: average score 0.30, about 67% wallish shots, 2 stars against about 88. v8.8 answered by not tipping the warm block. v8.9 drops the warm block and splits the policy. Move, shoot, and ability no longer share one trunk, so a wall-fire update does not drag the walk, and a cast update does not drag the aim.

Each bot is about 64,109 parameters, the same size as the old 348 → 128 → 128 net (64,151). The split is move 38,439 (87, 84), shoot 19,255 (47, 45), ability 6,415 (17, 19): about 60% / 30% / 10%. That is per bot, not the roster total. Widths are `V89_MOVE_HIDDEN`, `V89_SHOOT_HIDDEN`, and `V89_ABILITY_HIDDEN`. Init is the same Gaussian as the single trunk: Kaiming on each trunk, policy and value heads `N(0, 0.01²)`, zero biases.

The shared map stays **348** floats. `encode_obs` is unchanged. Move and shoot then read two more numbers that are not in that map:

| Index | Name | What it is |
| --- | --- | --- |
| 0:1 | tick | normalized match clock |
| 1:5 | loadout | skill one-hot |
| 5:30 | self | hull, turret, hp, ammo, cooldowns, effects |
| 30:69 | rivals | four rival slots |
| 69:117 | pickups | stars, ammo, repair |
| 117:159 | shells | nearest shells |
| 159:175 | bombs | nearest bombs |
| 175:325 | tiles | 5×5 terrain |
| 325:341 | board | score, lives, alive |
| 341:348 | events | the last tick's events |
| 348:349 | ability gate | 1 only when `skillCd == 0` and cast `p > 0.5` |
| 349:350 | ability logit | raw cast logit, cast minus none |

Indexes 348 and 349 are detached. A move or shoot step does not train the ability trunk. PPO stores the gate from the decision and replays it, so a later ability update does not rewrite the input the move and shoot log-probs were computed on.

### Heads

Action spaces stay independent. The fire guard still refuses a shot that would bounce onto the mover; that is legality, not a learned coupling. Cast does not mask bomb.

| Trunk | Heads |
| --- | --- |
| ability | cast (none / skill), loadout (locked on this roster, so it is not sampled), value |
| move | 5 directions (wait + four faces), value |
| shoot | aim (8), fire (no / yes), bomb (no / yes), value |

The ability trunk runs first. `p = sigmoid(cast − none)`. The gate is 1 only when the skill is off cooldown and `p > 0.5` (a tie at 0.5 stays shut). Move and shoot see that gate and the raw logit.

One Adam covers all three trunks of a bot. The 4→8 true copy still copies weights and Adam moments into a separate optimizer per new bot.

### No warm, so the walk is shaped on the live one-star game

v8.8 needed a warm wave because the breadcrumb and the +8 star coefficient were what walked a corner seat inward. v8.9 has no warm checkpoints and no warm saves. From round 1 the wave is one star, bombs are legal, and the v8.5 breadcrumb coefficient is off. One star is **+2**. The move net is paid each tick for a shorter true walk to the live star, or to the mid center when no star is up. Visiting that mid is not a penalty. The walk is paid on the game the tip will play.

### Dense rank instead of a noisy end −9

The old place term paid +9 / +3 / −3 / −9 once, at the end, from a noisy ranking. v8.9 pays a points-rank every 50 ticks from the official score `3×kills + 2×stars + 2×lives`: **+0.15 / +0.05 / 0 / 0**. Ties share the places they cover. There is no end place. That rank, and the empty-wave **−0.5**, are booked once on the move trunk. They are not copied onto shoot or ability.

### A gentle ability idle instead of a force-cast

v8.8 charged ability success **+2** and ability waste **−3**, which pushed a cast even when the cast did nothing. v8.9 drops both. While `skillCd == 0` and the effect is down, consecutive idle ticks `t` (starting at 1) cost **−0.1 · exp(t/80)** on all three nets. A cast, a cooldown, or an effect that is up resets the streak. While an effect is up, every net also receives **+2 / star**, **+0.5 / on-target hit**, and **+3 / kill** on top of the move and shoot terms. The cast is worth taking because the effect pays, not because the cast itself is a jackpot.

### Dial after the live `--full` trace

A live `--full` through about rounds 600–1300 took almost no stars and suicided often. Four terms explain that return, and this cut changes only those four. The curriculum, the ability idle, the effect additives, the ability gate, and the late-only tip stay as they were.

- `move_life` was −18 to −25 and dominated. Life 1 and life 2 were already −2, but the eliminating death was −2 × (1200 − t) / 50: −48 at tick 0, about −24 at mid-match. Early deaths were most of the return, so the net was paid to survive the curve instead of taking the star.
- `wave_m`, `wave_s`, and `wave_a` were each −5 to −6.5. The empty-wave −0.5, and the points-rank beside it, were written onto all three trunks, so one 50-tick close was booked three times.
- Breakable hits at +0.25 were an easy farm. Clearing brick and mound paid more, and more often, than the +2 star, and stars stayed near 0.
- `mv_core` was −2 on almost every seat. The charge was once per match, and almost every seat never entered the 5×5 mid. A seat that missed the mid for all 24 waves paid the same −2 as a seat that missed one, and the charge did not share the 50-tick close that rank and the empty wave already use.

Life, break, rank, and the empty wave stay `LOCK — AD hard-block` in `tank/v8/constants.py`. The path magnitudes that replace never-mid are locked constants too, not command-line flags:

1. Life 1, life 2, and life 3 are each **−2**, flat. The (1200 − t) / 50 curve is gone.
2. The never-mid charge is gone. Soft-watch of rounds 500–700, after that −1 per missed wave, showed `mv_core` at **−14 to −24** and stars still near 0. Twenty-four waves in a 1200-tick match made a seat that never entered the mid pay almost −1 × 24, and the lump at the wave boundary still did not walk a corner seat onto the star. There is no visit flag and no `[8..12]²` tax.
3. A breakable that reaches 0 is **+0.05** on the shoot net (was +0.25). Terrain still clears. It no longer outruns a star.
4. Points-rank stays **+0.15 / +0.05 / 0 / 0** and the empty wave stays **−0.5**, every 50 ticks, and both are paid **once, on the move trunk**. `rank_shoot`, `rank_ability`, `wave_shoot`, and `wave_ability` are not parts.

In place of the never-mid tax, the move trunk gets a path potential each tick. The distance is the v8.5 walk: `path_field`, a 4-connected BFS on open and grass. It is not Euclidean and not Manhattan through steel. An unreachable cell counts as `PATH_FAR` (42). Tanks and bombs do not block the field, same as the star breadcrumb. The target is not that breadcrumb's fallback. `star_path_targets` aims at every empty star site when nothing is live, which is where a star might spawn. This term aims at the live star's cell, and at cell **(10, 10)** when no star is up. That cell is `size // 2`, the same center `_center_dist` uses, and it is the center of the 5×5 mid `[8..12]²`.

| This tick | Pay |
| --- | --- |
| True open-path length decreased | **+0.05** × cells closer (`V89_PATH_CLOSER`). Not scaled by the mid window |
| True open-path length increased | **−0.02** × mid-scale × cells farther (`V89_PATH_FARTHER`). Scale is 0 for Chebyshev ≤ 5 of (10, 10), and 1 on the map border |
| Distance unchanged | 0. No flat or level distance wage |
| Visited the mid, or stood in the mid | not a penalty. Walking farther inside the near-middle box is also 0 on β |

The sum of the term over one 50-tick wave is clipped to **±1** (`V89_PATH_WAVE_CAP`). One tick can shorten the path by `PATH_FAR` when a wall opens or a star appears: 0.05 × 42 = 2.1, which would match a star. The cap stays under the +2 star and the −2 life. A later step the other way spends the room the clip held back, and the sum resets when the 50-tick window closes. A round trip of N cells on the map edge nets +(0.05 − 0.02) × N. The same trip inside the near-middle box nets +0.05 × N, because β is 0 there. Standing still adds nothing. The v8.10 section above is the dial that put this scale on the shared term.

It is booked once, on the move trunk (`move_path`, logged as `mv_path`). It is not copied onto shoot or ability. A dead seat is not measured, so the death and the respawn do not pay the jump from the death cell to the spawn. The next slide starts from a fresh baseline at the spawn. A star that appears or disappears changes the path on that tick, and the same signs apply. Collecting the last live star counts as arriving (distance 0 on that tick) so the pickup itself is not measured as a walk to the center.

### Curriculum `v89`

| Rounds | What happens |
| --- | --- |
| 1–40000 | One star. Four nets, one match. Learning rate re-warms to the peak every 5000 rounds. No weight reset, no optimizer reset. Held check every 500 rounds. Those checks do not tip. |
| 40001–50000 | Three matches a round. True copy 4→8, each copy its own Adam. Teachers are the v8.8 set: edge clearer (`edge.js`, pierce), kill-focus (`hunter.js`, boost), v5, v6. Held check every 200 rounds. **Only this block can tip.** |

There is no warm block. `--full` selects this plan. A 2-round smoke of v89 writes no `tip.json`.

### Reward terms

Ability idle and the effect additives are paid to move, shoot, and ability, so each critic sees them. Points-rank, the empty wave, and the path potential are paid once, on the move trunk. The seat row's `reward` is the sum of the three streams (idle and the effect additives counted three times; rank, wave, and path once). Magnitudes below are constants in `tank/v8/constants.py`. Life, break, rank, and wave stay the `#83` hard-block dial. The path row is the soft lock that replaced never-mid.

| Term | Who | Magnitude | When |
| --- | --- | --- | --- |
| points-rank | move | +0.15 / +0.05 / 0 / 0 | every 50 ticks, ties share. Not copied to shoot or ability |
| empty wave | move | −0.5 | once per full window with no opponent hit, no star, and no repair kit. Not copied to shoot or ability |
| ability idle | all three | −0.1 · exp(t/80) | `skillCd == 0`, effect down, streak `t` from 1; reset on cast |
| effect star | all three | +2 | a star taken while the effect is up, on top of the move star |
| effect hit | all three | +0.5 | an on-target hit while the effect is up |
| effect kill | all three | +3 | a kill while the effect is up, on top of the shoot kill |
| star | move | +2 | each star |
| life 1, life 2, or life 3 | move | −2 | each death, including the eliminating one. No time curve |
| path | move | +0.05 per cell closer; −0.02 × mid-scale per cell farther (0 inside Chebyshev ≤ 5 of (10, 10), 1 at the map edge); 0 if unchanged; ±1 per 50-tick wave | each tick, true walk Δ only. Not copied to shoot or ability |
| unseen enter | move | +1 | ever stood on grass or under cloak |
| unseen cancel | move | −1 | that entry never became an opponent hit or a star |
| repair kit | move | +(2.5 − hp_before) | pickup, `MAX_HP` is 3 |
| kill | shoot | +3 | each kill |
| on-target hit | shoot | +1 | a rival hit, including a full shield absorb |
| break | shoot | +0.05 | a brick or mound that reaches 0 |
| ricochet | shoot | −3 | own shell with `bounces > 0` hits the owner |
| ammo waste | — | none | dropped |
| end place | — | none | dropped |
| ability success / waste | — | none | the v8.8 ±2 / ±3 charges are dropped |

## Previous cut: v8.8

v8.8 is `--curriculum v88`, stacked on v8.7 (`cursor/tank-v8-7-star-stages-cc72`, PR #66, `cbbb26e`). The trunk stays 348 → 128 → 128. Dense stays +2 a star, +3 a kill, and −0.5 a hull point. The place table stays +9 / +3 / −3 / −9. What changes is the length, who sits down, and a few shaping charges.

`--curriculum v88` is that 50000-round plan.

## What v8.8 changes, and why

### A warm score is not a tip

The traces `docs/tank/traces/2026-10-18_v3_e2a26cd7c0db_*` are a warm multi-star run that looks active and is not the platform game. Average score 0.30, about 67% of shots wallish, stars 2 against about 88. Those files are the pointer. They are not in this tree. A checkpoint taken there would ship a net that shoots steel and does not take the one star the ladder scores.

v8.8 therefore does not write a checkpoint or an eval during the warm 2000 rounds. A held check during the next 38000 one-star rounds is logged and then dropped: it does not write `tip.json`. The tip is the best platform metric from the last 10000 rounds only. `tank/runscript.js` is not part of this cut, and this cut does not tip or merge.

### The 50000 rounds

Early and through the one-star block, four learning nets sit one match: shield, boost, pierce, cloak, one of each. A skill is one cast per match, and each net sits one match per round, so that is one cast per round.

| Block | Global rounds | Stars | Who sits | Learning rate | Held check |
| --- | --- | ---: | --- | --- | --- |
| Warm | 1–500, 501–1000, 1001–1500, 1501–2000 | 5, then 4, then 3, then 2 | 4 nets | re-warm at each boundary, full peak | none, and no checkpoint |
| Real | 2001–40000, in blocks of 5000, the last block 3000 (37001–40000) | 1, all five sites | 4 nets | re-warm every 5000, moments kept | every 500 rounds, observe only |
| Late | 40001–45000 and 45001–50000 | 1 | 8 nets, three matches, shuffle of 12 | re-warm at 40001 and 45001 | every 200 rounds, this block can tip |

Warm pays the curriculum star coefficient 8 and the 0.5 breadcrumb, and bombs are off. From round 2001 the star coefficient is 2, the breadcrumb is 0.1, bombs are on, and the forfeit rate starts tracking the league. The last real block is 3000 rounds so round 40001 is its own re-warm instead of a 5000-round block that crosses the roster change.

On round 40001 the four nets are true-copied to eight. Each copy gets a new Adam whose moments are a separate copy of the parent's, so the next step can pull the two of a skill apart. The teachers join that shuffle: `edge.js` as the edge clearer (pierce), `hunter.js` as kill-focus (boost), v5, and v6. Two nets of each skill, plus those four, is twelve seats and three matches a round.

Every block re-warms to the original peak (`--lr` 1e-3, `--entropy` 0.01), not the v8.7 half and quarter. The first 50 rounds of a block walk linearly up to that peak. The rest of the block cosines to the floor (`--lr-end` 1e-4, `--entropy-end` 0.001). The first block's learning rate enters at 0, so rounds 1–50 are `1e-3 × t / 50`. Its entropy enters at 0.01 and stays there through the ramp. Later blocks enter at the previous block's last value. The Adam objects are not rebuilt, except for the four new ones at the copy.

### Shaping charges

These are named constants in `tank/v8/constants.py`, tagged `LOCK — AD hard-block`. They are not command-line flags. `--curriculum v87`, `stages`, and `v86` keep the old idle charge of −0.5 and one 0.05 wasted-shot charge for every miss.

| Constant | Charge | When |
| --- | ---: | --- |
| `IDLE_STAR_PRESENT` | −1.0 | a full idle window, a star was live, and the seat is not standing on that star and did not walk closer to it |
| `IDLE_NO_STAR` | 0 | the same idle window with no live star: grass is fine |
| `USELESS_WALL_FIRE` | −0.15 | the shell dies on steel or the border. This replaces the 0.05 for that shell |
| `USELESS_MOVE_WALL` | −0.10 | a go is rejected as `blocked_terrain` |
| `USELESS_SELF_BOMB` | −0.5 | the bomb damages its owner and no rival |
| `ABILITY_SUCCESS` | +2.0 | once, when the cast matters inside 40 ticks |
| `ABILITY_WASTE` | −3.0 | once, when the cast does nothing in those 40 ticks |
| `WASTED_SHOT` | −0.05 | a miss that is not steel or the border. A brick or a mound stays this |

A cast matters when the shield absorbs a hit, the boost changes the cell or lands a star, a kill, or damage, the pierce shell scores or breaks a brick or mound, or the cloak has a living rival inside vision (or an enemy shell in the cell). Anything else, including a shield that only appears, is a waste at tick 40 or at the end of the match.

A typical bad match of these charges is one ability waste (−3), one idle window with a star (−1), two wall fires (−0.30), two blocked moves (−0.20), one self-bomb (−0.5), and ten ordinary misses (−0.50). That pile is −5.5. The place table runs from +9 to −9, a span of 18, and one place step is 6. −5.5 does not buy or lose a place by itself, so the place table stays dominant. Dense stays +2 / +3 / −0.5.

### Feature index ranges

`feature_ranges()` is the 348-vector split by purpose. `start` is inclusive and `end` is exclusive. The spans tile `feature_names()`.

| Purpose | Indexes | What |
| --- | --- | --- |
| tick | 0:1 | match clock |
| loadout | 1:5 | shield, boost, pierce, cloak |
| self | 5:30 | position, facing, hp, ammo, cooldowns, effects, score |
| rivals | 30:69 | three nearest rivals, 13 values each |
| pickups | 69:117 | eight nearest pickups |
| shells | 117:159 | six nearest shells |
| bombs | 159:175 | four nearest bombs |
| tiles | 175:325 | 5×5 terrain, six tile types |
| board | 325:341 | four seats |
| events | 341:348 | the seven event kinds |

The trunk that reads this vector is 348 → 128 → 128.

## What v8.7 changes, and why

v8.7 is the escape hatch `--curriculum v87` (the same plan as `--curriculum stages`). It is stacked on v8.6 (`cursor/tank-v8-6-bench-teachers-4d8d`, PR #65, `3ec746c`). The league, the reward, the fire guard, the wasted-shot charge, the simulator, the maps, the features, the trunk, the export, and the seat budget stay v8.6's. The star schedule changes.

- **Three stages over the 10000 rounds.** A is 1000 rounds at 5 stars, B is 5000 at 3, C is 4000 at the platform's one star. Weights continue. Adam is not rebuilt.
- **A small learning-rate re-warm at A→B and at B→C.** Entropy uses the same shape. The fractions are 1, then 1/2, then 1/4, not the v8.8 full peak. Stage C pays +2 per star from its first round, with one live star on any of the five sites: the game a tip plays.
- **Each stage saves every bot.** `checkpoints/stageA/net_XX.pt` (and B, and C), plus that bot's Adam state. A later stage writes a different directory.

The v8.6 league stays: `--farmers 0`, twelve locked nets, three of each loadout, skill tables, `--breadcrumb star`, `--breadcrumb-full 0.1`, `--place-key points`, fire guard on, wasted shot 0.05, trunk 348 → 128 → 128. [What v8.6 changes, and why](#what-v86-changes-and-why) is the previous cut.

### The v8.6 run contests stars, then they collapse

Jacky reported the live v8.6 run. The early rounds and the warm multi-star rounds do contest stars. The bridge then spends its 200 rounds annealing the wave from 5 down to the platform's one live star, and from full round 201 the match is that one-star game. By about full round 1000, stars have collapsed to about 5 league-wide. That run is not a tip. The log of that round is not in this repo, so there is no match id, tick, or JSON path for it. The shape is the same one the v8.5 section records at a smaller count: multi-star rounds produce stars, and the one-star game after the bridge does not keep them.

The roster is not the problem. Twelve locked nets, three of each skill, farmers at 0, is the league this cut keeps. The 200-round bridge drops the wave while the cosine is still near its peak, and then leaves about 9800 rounds of a one-star game the nets have not had time to learn. v8.7 holds 5 stars for 1000 rounds and 3 stars for 5000, and only then plays the one-star game, for the last 4000.

### The schedule

| Stage | Rounds | Global rounds | stars_per_wave | Sites | Star coef | Breadcrumb | Bombs |
| --- | ---: | --- | ---: | --- | ---: | ---: | --- |
| A | 1000 | 1–1000 | 5 | all five `STAR_CELLS` | 8 | 0.5 | off |
| B | 5000 | 1001–6000 | 3 | `(10, 10)`, `(10, 7)`, `(10, 13)` | 5 | 0.3 | on |
| C | 4000 | 6001–10000 | 1 | all five, one live | 2 | 0.1 | on |

Stage B's three sites are the center and the sites three cells north and south of it, the column `x = 10`. On the 32 platform maps, in both orientations, every one of the five star sites is passable, and the walk from every spawn to every site is open (256 pairs). The center is 16–20 walking cells (mean 16.4). Each ring site is 13–23 (mean 16.9). East `(13, 10)` and west `(7, 10)` match the north and south distances, because half the draws are transposed. The column is the documented choice: the breadcrumb's fallback targets are three sites on one line through the center, and a star does not spawn on the east or west site during stage B. When no star is live, the path is to those three sites only.

The star coefficient is 8 in A. One star is then louder than a kill (+3) and under a place step. B is 5, the midpoint of 8 and the platform's 2, which is also what the v8.6 bridge paid when the wave was 3. C is 2 on round 6001 and on every round after it. There is no anneal inside C. A star in C is worth the two points the platform adds to the score, and the spawn rule is the platform's: a new star only when fewer than one is live, on a free site among all five `STAR_CELLS`. That is the game the held league already scores, so a net that learned stage C can be tipped onto it. Do not tip the collapsed v8.6 run, and do not tip a stage A or stage B final onto the one-star ladder: those weights were paid for a different wave.

The breadcrumb stays the star path. Its coefficient steps with the stages: 0.5, then the midpoint 0.3, then `--breadcrumb-full` (0.1) for all of C. `--place-key points` is unchanged.

Net bombs are off in A, the same as the old warm rounds, and on from the first round of B. The action space grows at the same boundary as the first re-warm. The forfeit rate ρ stays at its start value through A and B, because a 5-star or 3-star wave inflates points per live window. The EMA starts on stage C, once the star economy is the platform's.

### Learning rate and entropy

Weights are not reinitialized. The twelve Adam optimizers are the same objects from round 1 to round 10000. A boundary writes a new value into each param group's `lr`. It does not construct a new Adam, so the moments stay.

Both schedules share one function. The re-warm target is `floor + frac × (peak − floor)`. The fractions are 1, then 1/2, then 1/4. The first `--stage-rewarm` rounds of a stage (50) walk linearly from the previous stage's last value up to that target. The rest of the stage cosine-decays from the target to the floor. The floors are `--lr-end` (1e-4) and `--entropy-end` (0.001). The peaks are `--lr` (1e-3) and `--entropy` (0.01).

Stage A's learning rate enters at 0, so rounds 1–50 are the cold start: `1e-3 × t / 50`, the same ramp the v8.6 curriculum used. Round 50 is 1e-3. Round 1000 is 1e-4. Stage A's entropy enters at 0.01 and the re-warm target is also 0.01, so entropy stays 0.01 through those 50 rounds and then anneals to 0.001 by round 1000.

Stage B's re-warm target is halfway back: learning rate 5.5e-4 at local round 50 (global round 1050), entropy 0.0055. Stage C's is a quarter of the way back: learning rate 3.25e-4 at global round 6050, entropy 0.00325. Neither returns to 1e-3 or to 0.01. Both are back at the floor on the last round of the stage (6000 and 10000).

### Stage finals

At the end of stage A (round 1000), stage B (round 6000), and stage C (round 10000), after that round's PPO update, the run writes one directory per stage:

```text
checkpoints/stageA/net_00.pt … net_11.pt
checkpoints/stageA/opt_00.pt … opt_11.pt
checkpoints/stageA/meta.json
checkpoints/stageB/…
checkpoints/stageC/…
```

`net_XX.pt` is that bot's `state_dict`, the same kind of file as `checkpoints/last/net_XX.pt`. `opt_XX.pt` is that bot's Adam `state_dict`. `meta.json` records the stage, the round, the star coefficient, the wave, the sites, the learning rate, and the entropy. Writing stage B creates `checkpoints/stageB` and does not open `checkpoints/stageA`. A later stage does not replace an earlier final.

To load a stage back into the twelve nets:

```python
from tank.v8.train import load_stage_final
load_stage_final(nets, out, "C", device, opts)
```

Omit `opts` to load weights only, which is what an export needs. Passing the Adam list restores the moments as well. This cut does not add a `--resume` flag and does not continue the collapsed v8.6 run. A new `bash tank/v8/run.sh --full` starts from fresh Gaussian weights. The stage files are the snapshot a later resume or a tip of that stage would load. The held-league `top1` files are separate, and they are still chosen by H on the platform one-star game. A tip of this cut should be a stage C net, or a held-league top1 taken during stage C.

`--rounds` shorter than 10000 stops inside the stage it has reached and writes a stage final only when that stage's last round was played. `--stage-rounds 1000,5000,4000` is the locked plan.

### What does not change

Farmers stay 0. Skill tables stay. Rank reward, fire guard, wasted shot 0.05, breadcrumb `star`, breadcrumb-full 0.1, place key `points`, trunk 348 → 128 → 128. The held league is still every 20 full rounds, still the platform one-star rules, still `mean_place − 0.05×mean_score − 0.15×mean_kills`. `tank/runscript.js` is not part of this cut.

## What v8.6 changes, and why

v8.6 is stacked on v8.5 (`cursor/tank-v8-5-star-path-467b`). The reward, fire guard, wasted-shot charge, simulator, maps, features, trunk, export, and seat budget stay v8.5's. The league changes. Under v8.5 the teachers took the stars, and the free nets collapsed onto shield, so boost, pierce, and cloak were not trained.

- **Teachers leave the training tables.** `--farmers 0` (the default) seats no v5, no v6, no edge, and no hunter. `--farmers 1` puts v5 in place of one shield net. `--league v85` is the v8.5 roster and seating, unchanged.
- **Three locked nets of each loadout.** Seat `i` plays `LOADOUTS[i % 4]`. Each training table is one shield, one boost, one pierce, and one cloak. The free loadout head is not used.

The v8.5 reward defaults stay: `--breadcrumb star`, `--breadcrumb-full 0.1`, `--place-key points`, fire guard on, wasted shot 0.05. `--curriculum v86` is this schedule: 50 warm rounds, then the 200-round bridge. [What v8.5 changes, and why](#what-v85-changes-and-why) is the previous cut, including the 300-round A/B against v8.4.

### The v8.5 run still does not contest the star

Jacky reported the live v8.5 run at about full round 800: the nets took about 0 stars, and v5 and v6 took about 46. Idle had improved, and the farmers were still starving the learning. That live log is not in this repo, so there is no match id, tick, or JSON path for round 800. The measurements that are committed say the same thing at a smaller star count.

The v8.5 A/B in [the table below](#ab-v84-against-v85-300-full-rounds), full rounds 201–300, two seeds: nets 0.16 and 0.20 stars a seat, v5 and v6 18.6–20.1. Tips at a v5/v6 table took 0.00–0.07 stars while each farmer took about 11. The printed seat-reward sample later in this file is the same shape. Its board line is `10/shield P1 58 (k2 s23 L3 d0)` and `11/shield P1 52 (k0 s23 L3 d0)`, and the stars column of the reward is `+46.00` for both, which is `2 × 23`. The v8.4 note at round 2836 was nets at 0 stars and v5/v6 at about 23, with four free nets on shield and the no-farmer table's star untaken for 1200 ticks.

A platform match shows why a farmer at the table ends the lesson. Job `5d2a1148-bfa4-4240-a10c-fb66837517bd`, file `docs/tank/traces/platform/test_5d2a1148-bfa4-4240-a10c-fb66837517bd_replay.json.gz`:

- `streams.public_frames[2880].state.tick` is 1200. Seat 3, `streams.public_frames[2880].state.tanks[3]`: stars 19, kills 3, lives 3, score 53, hp 2. Seat 2 in the same frame: stars 0, kills 0, lives 3, score 6, hp 2. Score is `3 × kills + 2 × stars + 2 × lives` on all four seats (seat 0 is 8 with 1 star; seat 1 is 4 with 2).
- `descriptor.result`: winner 3, ranks `[1, 3, 2, 0]`, reason `time_limit`, steps 1200.
- Roster `streams.public_static[0].replay.roster`: seat 0 cloak, seat 1 pierce, seat 2 shield, seat 3 shield.
- Seat 3's 19 star pickups run from `streams.public_events[53]` (frame 82, pickup seat 3 kind star id 9 at (10.5, 13.5)) through `streams.public_events[594]` (frame 1169, pickup seat 3 kind star id 162 at (7.5, 10.5)). Tick 1169 is `streams.public_frames[2806]` and `[2807]`; at `[2806]` seat 3 already has 19 stars.

Across the 30 platform replays (120 roster seats), `streams.public_static[0].replay.roster[].skill` is shield 82, boost 15, cloak 11, pierce 10, repair 2. Seven of the 30 tables are all shield. Thirteen matches end with one seat at 8 or more stars and another at 0. The next largest after `5d2a1148` are `a5b6b5fa-5a3b-4351-b841-584e20572773` (tick 1023, seat 3, 18 stars, score 42, skills shield/boost/shield/boost), `8868342e-03f5-4dd5-b7ab-3b3a19002f5f` (tick 1200, seat 1, 17 stars), `bea6ef79-c69e-43e6-b9cb-264ef68dce44` (tick 1200, seat 0, 17 stars), and `9ab2d5d3-d479-4769-a6a2-877ed71d0400` (tick 1200, all shield, seat 0 at 15 stars and the other three at 0). Those are platform games, not a rule that training must be all shield. They are the shape v5 and v6 already play, which is why a net seated with them does not get the star term.

Repair is a platform skill (`SKILL_CD`, cooldown 150). It appears twice, both times seat 2: jobs `a77f407c-dc03-4c59-aeb7-d1c7173c8fb5` and `33104186-3dea-46fa-a511-72b84ab7a9ca`, roster shield, shield, repair, shield. It is not a fifth training seat. The loadout head is the four strings in `LOADOUTS` (`shield`, `boost`, `pierce`, `cloak`). Adding repair would change that head.

### The changes

| Piece | v8.5 | v8.6 | Why |
| --- | --- | --- | --- |
| Training roster | 8 nets (0–3 locked, 4–7 free) and 4 teachers at seats 8–11 | 12 locked nets. Teachers are ids 12–15 and are not seated | The star term has to be able to fire for a net. v5 and v6 were taking it. |
| `--farmers` | always the four teachers | `0` (default): none. `1`: v5 replaces one shield net. v6, edge, and hunter stay out | One farmer is the most that still leaves three tables of four. Two farmers would be 13 seats. |
| Skill seats | free nets sampled a loadout and settled on shield | three of each loadout, and every table is one of each | A match is shield against boost against pierce against cloak, so the other three skills get games. |
| Seating anneal | warm is the teacher table; the bridge mixes teachers in | warm and full are both skill tables. `mix` is recorded and ignored | There is no teacher table to anneal toward. The bridge still anneals the star coefficient, the wave, the breadcrumb (0.5 → 0.1), and net bombs. |
| Held-league greedy rounds | mixed shuffle, teachers included | the same skill tables, `--farmers 0` | The league the nets are scored on is the league they train on. |
| Scripted v5/v6 tables | eval probes, ids 10 and 11 | eval probes only, ids 14 and 15. They still enter H | Measuring against the farmers stays. Training against them does not. |
| Reward | star breadcrumb 0.1, place on points, fire guard, wasted shot 0.05 | the same | The v8.5 A/B moved stars in the right direction. This cut changes who is at the table, not the pay. |

This is a training choice. Nothing in the platform traces says a table must be three of each loadout, or that teachers are illegal. `--league v85` puts the v8.5 roster back, including the free loadout head and the teacher shuffle.

### Seat → skill

`SEAT_SKILLS` is `LOADOUTS[i % 4]`.

| Skill | Seats |
| --- | --- |
| shield | 0, 4, 8 |
| boost | 1, 5, 9 |
| pierce | 2, 6, 10 |
| cloak | 3, 7, 11 |

Three copies of each skill are shuffled, table `t` takes copy `t`, and the four seats inside the table are shuffled. Every table's skills sort to boost, cloak, pierce, shield.

Teacher ids, not seated by default: edge 12 (pierce), hunter 13 (boost), v5 14 (shield), v6 15 (shield). `--farmers 1` drops shield seat `0`, `4`, or `8` by `(round − 1) % 3` and puts v5 there. The other three skills on that table stay. v6 is not that farmer.

v8.5 ids, only with `--league v85`: nets 0–7, edge 8, hunter 9, v5 10, v6 11. Scripted probes are `[i % 8, 10, 11, (i+1) % 8]`. Smoke is `[0, 10, 11, 4]`.

v8.6 scripted probes are `[i % 12, 14, 15, (i+1) % 12]`. The three full-run tables are `[0, 14, 15, 1]`, `[1, 14, 15, 2]`, `[2, 14, 15, 3]`. Smoke is `[0, 14, 15, 4]`. `--scripted-tables 10` index 9 is `[9, 14, 15, 10]`.

The second log line reads `tank v8.6 … league=v86 farmers=0 … breadcrumb=star breadcrumb_full=0.1 place_key=points`, then `skill-map 0=shield 1=boost … 11=cloak`. A round line reads `farmers=none seating=skill-tables`. `summary.json` records `cut: v8.6`, `league`, `farmers`, `skill_map`, `teacher_ids`, and `teachers_in_training` (empty at the default).

The path-input and the star term in H from [the v8.5 next note](#next-a-path-input-and-stars-in-the-tip-choice) are not in this cut. H is still `mean_place − 0.05×mean_score − 0.15×mean_kills`.

## What v8.5 changes, and why

### The v8.4 run at round 2836

Jacky stopped the v8.4 run (PR #51, `646242d`) at full round 2836 of 10000 and said that round was typical:

- nets 0–7 took 0 stars, while v5 and v6 took about 23 a match each;
- the nets were idle in about 18.5 of 24 windows;
- at the table with no farmer, the live star sat untaken for all 1200 ticks;
- four of the free nets had settled on `shield`;
- the tip net very rarely takes even one star against v5 and v6.

His direction: contest the star first, because kills and lives are easier to teach, and farming stars is critical. Two parts of the v8.4 reward pushed the other way.

1. **The breadcrumb pointed the wrong way and then stopped.** v8.4 paid each Manhattan cell closed toward (10, 10) when a window closed, and only during warm rounds and the bridge. On the 32 platform maps, in both orientations (256 spawn and map pairs), a walker that only takes Manhattan-closer steps dead-ends from 208 spawns. A wall is in the way, and the way around starts with a step that the breadcrumb charges. After the bridge nothing paid the walk at all. From a corner, the 5×5 tile view shows neither the star nor the way around.
2. **The place term punished contact in a points tie.** Most net tables at round 2836 ended with every seat on 6 points: three lives and nothing scored. The official standings then sort by alive hp and damage dealt. With two seats untouched and two chipped, the untouched pair shares 1st and 2nd (+6 each) and the chipped pair shares 3rd and 4th (−6). One chip taken is a 12-point swing, six stars, against 0.5 for an idle window. Staying hidden paid better than going to the star.

### The changes

| Piece | v8.4 | v8.5 | Why |
| --- | --- | --- | --- |
| Breadcrumb target (`--breadcrumb`) | `center`: Manhattan cells to (10, 10) | `star`: walking cells, over the current terrain, to the nearest live star, else the nearest star site | Along a shortest path every step closes exactly one cell, so a greedy walker never dead-ends (0 of 256 spawns). The target is the star the seat can take, not the middle of the map. |
| Breadcrumb timing | at each window close | on each tick the distance changes | The pay lands inside the decision that made the step, not up to 49 ticks later mixed with the rest of the window. |
| Breadcrumb after the bridge (`--breadcrumb-full`) | 0.5 → 0 over the bridge, then off | 0.5 → 0.1 over the bridge, then 0.1 for the whole run | The single full-game star is where the walk matters most. At 0.1 a walk in pays +1.3 to +1.7, under one star (+2). |
| Place key (`--place-key`) | official standings: points, lives, alive hp, damage dealt, elimination tick | official points alone; seats tied on points share the mean bonus of the places they cover | A chip in a points tie now costs only its dense −0.5. Four seats on 6 points share 0. |

Nothing else changes: engine, maps, shells, fire guard, wasted shot, trunk, the 348 features, the JS export and its parity, the seat-CPU budget, forfeit, idle, star denied, the held-league formula, and checkpoints. The second log line reads `tank v8.5 … breadcrumb=star breadcrumb_full=0.1 place_key=points`, and `summary.json` records `cut: v8.5` with `breadcrumb`, `breadcrumb_full`, and `place_key`.

### The star-path breadcrumb

`d` is the walking distance in cells: a 4-connected breadth-first search over open and grass tiles, from the seat's cell to the nearest target. The seat's cell is the destination cell while moving, like the observation's `me.cell`.

- **Targets.** The live stars. When none is live, every passable star site (the center and the axial ring at 3), since the next star spawns on one of them. A site under a tank still counts, so the seat that picks up a star stays at `d = 0` and is not charged for the pickup.
- **What blocks.** Steel, water, brick, and mounds. Tanks, bombs, and pickups do not. When a brick or mound breaks, the field is rebuilt on that tick.
- **Cap.** A cell with no open path counts `PATH_FAR` (42). That never happens on the platform maps: in both orientations every star site is reachable from every spawn (1,280 pairs). On the generated `arena` maps, 16 of 256 spawns have no open path.
- **Death.** A dead seat counts at its spawn, as in v8.4's rank breadcrumb. A death returns the walk, and a respawn is not paid for it again.
- **Payment.** On every tick, `coef × (d_before − d_after)`, logged in the `center` column. A seat's match sums to `coef × (d_start − d_end)`, whatever the route, deaths, or target changes. `StarContestTests.test_star_path_is_a_potential_under_random_play` checks this on platform maps under random play: deaths, broken walls, and stars spawned and taken.
- **Target switches.** When a star spawns, the target becomes that star. When a rival takes it, the target falls back to the sites. Those jumps pay or charge the difference. They are not caused by the seat, but they telescope with everything else, so they add noise and no bias.
- **Distances.** A platform spawn is 13–17 walking cells from the nearest site (13.5 on average). Manhattan is 13. In 56 of the 256 pairs the walk is longer, by up to 31%. A walk in pays +6.5 to +8.5 on warm rounds (0.5 a cell) and +1.3 to +1.7 in the full game (0.1).
- **Discount.** Each tick pays the plain difference rather than `γ·Φ(after) − Φ(before)`. With γ = 0.999 per tick, that adds a pull of `(1 − γ) × coef × d` per tick toward the star: 0.0015 a tick at `d = 15` and coef 0.1, at most about 1.8 over a match spent far away. It points the same way as the breadcrumb.

The coefficient follows the bridge. It is 0.5 on warm rounds, `0.5 × (1 − p) + 0.1 × p` on bridge round `p`, and 0.1 from full round 201 on. `--star-warmup-center` is the warm value, `--breadcrumb-full` the full one.

### Place on points, ties shared

The place term is still `+9 / +3 / −3 / −9`, zero-sum, paid once at match end. v8.5 ranks seats by official points (`3 × kills + 2 × stars + 2 × lives`) and nothing else. Seats tied on points split the bonuses of the places they cover.

| Points | v8.5 place reward | v8.4, with the hp and damage tiebreak |
| --- | --- | --- |
| 6, 6, 6, 6, seat 1 chipped by seat 0 | 0, 0, 0, 0 | +9, −9, 0, 0 |
| 8, 6, 6, 6 | +9, −3, −3, −3 | +9, then the 6s ordered by hp and damage |
| 8, 8, 6, 2 | +6, +6, −3, −9 | the 8s ordered by lives, hp, and damage |

Lives still count through points (2 a life), and a death still pays its forfeit. What leaves the reward is alive hp, damage dealt, and elimination time. Those were the tiebreaks that turned a chip into a place. Under either key a star lifts a seat out of a tie. Under v8.5 a chip taken on the way to it does not drop the seat back.

The printed `P`, the round samples, the held league's tie-shared `mean_place`, H, and the tip choice all stay on the official standings. Those measure the game as the platform scores it. The reward is the only part that changed.

### A/B: v8.4 against v8.5, 300 full rounds

Two seeds on this CPU sandbox, each 50 curriculum rounds and then 300 full rounds with a 100-round bridge, held checks every 20 rounds:

```bash
C="--full --star-warmup 50 --rounds 300 --bridge 100 --eval-every 20 --device cpu --sample-every 0"
python3 -m tank.v8.train $C --breadcrumb center --breadcrumb-full 0 --place-key standings  # v8.4
python3 -m tank.v8.train $C                                                                # v8.5
python3 -m tank.v8.train $C --breadcrumb-full 0.25                                         # seed 7 only
```

Seed 20261015 (the default) ran at `OMP_NUM_THREADS=2`, and `--seed 7` at 1. `--rounds 300` squeezes the lr (1e-3 → 1e-4) and entropy (0.01 → 0.001) schedules into 300 rounds, 33 times faster than the 10000-round run, and the bridge is 100 rounds, not 200. So this A/B shows the direction over the first few hundred rounds. It does not forecast round 2836. A full round averaged 2.14–2.52 s per arm. The spread follows how many transitions the nets play, not the path search: on seed 20261015, v8.4 averaged 2.35 s and v8.5 2.29 s.

Nets 0–7, per seat per match, over full rounds 201–300 (after the bridge). A farmer table is one with v5 or v6 seated:

| Seed | Arm | Stars | Stars, no farmer | Stars, farmer table | Seats with a star | Deaths | Eliminated | Idle windows | Score | Kills |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 20261015 | v8.4 | 0.06 | 0.08 | 0.04 | 4.1% | 1.25 | 23.8% | 13.7 | 6.12 | 0.83 |
| 20261015 | v8.5 | 0.16 | 0.22 | 0.09 | 11.4% | 1.70 | 39.4% | 10.8 | 4.82 | 0.63 |
| 7 | v8.4 | 0.06 | 0.10 | 0.02 | 5.1% | 1.02 | 23.9% | 14.3 | 4.75 | 0.23 |
| 7 | v8.5 | 0.20 | 0.31 | 0.11 | 12.9% | 0.84 | 16.2% | 14.1 | 5.68 | 0.32 |
| 7 | v8.5, `--breadcrumb-full 0.25` | 0.23 | 0.35 | 0.11 | 15.0% | 1.74 | 42.2% | 10.4 | 4.77 | 0.60 |

v5 and v6 took 18.6–20.1 stars a seat over the same rounds in every arm.

Net stars a seat, by 50 full rounds (rounds 1–100 are the bridge):

| Rounds | 20261015 v8.4 | 20261015 v8.5 | 7 v8.4 | 7 v8.5 | 7 v8.5, 0.25 |
| --- | ---: | ---: | ---: | ---: | ---: |
| warm 1–50 | 1.51 | 1.76 | 1.53 | 1.57 | 1.57 |
| 1–50 | 1.94 | 2.23 | 2.44 | 2.48 | 2.48 |
| 51–100 | 0.36 | 0.72 | 0.39 | 0.66 | 0.66 |
| 101–150 | 0.08 | 0.27 | 0.10 | 0.17 | 0.23 |
| 151–200 | 0.04 | 0.20 | 0.09 | 0.28 | 0.21 |
| 201–250 | 0.04 | 0.21 | 0.07 | 0.20 | 0.20 |
| 251–300 | 0.07 | 0.10 | 0.05 | 0.21 | 0.26 |

Held league after the bridge (the 10 checks at rounds 120–300; the check's best net each time; H is lower-better), and the tip each run exported:

| Seed | Arm | Mean H | Place | Score | Kills | Tip | Tip H |
| --- | --- | ---: | ---: | ---: | ---: | --- | ---: |
| 20261015 | v8.4 | 0.771 | 1.19 | 6.86 | 0.49 | net_07, round 160 | 0.167 |
| 20261015 | v8.5 | 0.728 | 1.24 | 7.90 | 0.75 | net_06, round 40 | 0.133 |
| 7 | v8.4 | 0.920 | 1.30 | 6.50 | 0.37 | net_04, round 300 | 0.400 |
| 7 | v8.5 | 0.696 | 1.40 | 9.95 | 1.35 | net_04, round 60 | −0.133 |
| 7 | v8.5, 0.25 | 0.902 | 1.29 | 6.68 | 0.39 | net_04, round 300 | 0.267 |

Each tip then played 60 greedy `[tip, v5, v6, tip]` tables in full-game settings, on the same 60 match seeds for every arm (120 tip seats; place is the tie-shared official place, 0 = 1st):

| Seed | Arm | Stars | Seats with a star | Score | Kills | Deaths | Place |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 20261015 | v8.4 | 0.07 | 6.7% | 6.24 | 0.61 | 0.87 | 2.42 |
| 20261015 | v8.5 | 0.04 | 4.2% | 6.60 | 0.80 | 0.94 | 2.36 |
| 7 | v8.4 | 0.05 | 4.2% | 6.22 | 1.07 | 1.55 | 2.44 |
| 7 | v8.5 | 0.00 | 0.0% | 7.06 | 0.41 | 0.08 | 2.38 |
| 7 | v8.5, 0.25 | 0.00 | 0.0% | 6.59 | 0.56 | 0.54 | 2.35 |

v5 and v6 took 10.8–11.4 stars each a match at those tables.

What this says:

- **The nets contest the star more in training, on both seeds.** Over rounds 201–300 v8.5 took 2.7 and 3.3 times v8.4's stars, and a star went to 11–13% of seats against 4–5%. At farmer tables it took 0.09 and 0.11 against 0.04 and 0.02. The gap opens in the second half of the bridge. There v8.5 kept 0.66–0.72 stars a seat, and v8.4 fell to 0.36–0.39.
- **Deaths are not a consistent cost.** On seed 20261015 v8.5 died more (1.70 against 1.25; 39% eliminated against 24%) and scored less. On seed 7 it died less (0.84 against 1.02) and scored more.
- **The held league prefers v8.5 on both seeds** (mean H 0.728 against 0.771, and 0.696 against 0.920). The gain comes from score and kills. Mean place was slightly worse on both.
- **It does not fix the problem Jacky reported.** 0.16–0.20 stars a seat is still about 1% of a farmer's take. On seed 20261015 v8.5's stars fell from 0.21 to 0.10 over the last 100 rounds: the slide back to hiding is slower, not gone. Every tip, v8.5's included, takes 0.00–0.07 stars at a v5/v6 table. The tip choice has no star term beyond the 2 points a star adds to score, and a seat that hides keeps its 6 points from lives. Both v8.5 tips came from the bridge. Seed 7's tip died 0.08 times a match at the farmer tables and took no stars.
- **0.25 after the bridge is not better than 0.1.** On seed 7 it took about the same stars (0.23 against 0.20) with twice the deaths and a worse H. The default stays 0.1.

### Next: a path input, and stars in the tip choice

v8.5 pays the walk but leaves the net to find it with the inputs it already has: the 5×5 tile view and the star's relative offset. The A/B shows more nets heading for the star and still very few taking it. The input I would add next is the reward's own path field:

- the first step of the shortest open path to the nearest live star (else star site), as four one-hot inputs (N, E, S, W; all zero on the target);
- the walking distance divided by 20, one input.

That is 348 → 353 features and 640 more parameters at 128 wide. The JS would run one 441-cell breadth-first search per call, which `python3 -m tank.v8.budget` has to measure against the seat CPU budget before a run. The feature vector changes, so it is a fresh run, and the features need the same JS parity check as the others.

The second change is the tip choice. H is `mean_place − 0.05 × mean_score − 0.15 × mean_kills`, and a star only enters through its 2 points of score. In this A/B the chosen tips take 0.00–0.07 stars at a v5/v6 table. A star term in H, for example `− 0.1 × stars at the v5/v6 tables`, would stop the tip being whichever net hid best.

v8.5 includes neither, so the two reward changes can be read on their own first.

## Start the run

From the repo root on the 4060 box:

```bash
bash tank/v8/run.sh --full
```

That plays 50000 rounds of 1200 ticks on the 348 → 128 → 128 trunk, on the platform engine and the 32 recorded maps. The first 2000 rounds are the warm wave 5 → 4 → 3 → 2. Rounds 2001–40000 are the platform's one star, four nets. The last 10000 copy those nets to eight, shuffle in the edge clearer, kill-focus, v5, and v6, and play three matches a round. The learning rate re-warms at each warm boundary and every 5000 rounds after that, back to the full peak. Weights are not reset. Nothing is checkpointed during warm. A held check in the 38000 one-star rounds does not write `tip.json`. The tip comes from the last 10000 only. There is no early stop.

The second log line must read `tank v8.8` and `curriculum=v88`, with `ability_scale=on`, `idle_star_present=-1`, `useless_wall_fire=-0.15`, `useless_move_wall=-0.1`, `useless_self_bomb=-0.5`, `ability_success=2`, `ability_waste=-3`, and `v88_rounds=50000 warm=2000 real=38000 late=10000`. A warm round reads `block=warm` and `stars_per_wave=5` (then 4, 3, 2). A real round reads `block=real stars_per_wave=1`. Round 40001 logs `true-copy 4→8`. This is a fresh start. Do not tip the warm traces `docs/tank/traces/2026-10-18_v3_e2a26cd7c0db_*` (average score 0.30, about 67% wallish shots, stars 2 against about 88).

`run.sh` installs `tank/v8/requirements.txt`, which pins `quickjs==1.19.4` for the budget check. Before shipping a file, check it against the seat budget:

```bash
python3 -m tank.v8.budget --module tank/v8/exports/best.js
```

It must print `ok` and exit 0. A CPU smoke export of this trunk prints `platform 1.54 s, seat 2.31 s of 10 … ok`.

To train the v8.7 stages on this branch (10000 rounds, A/B/C, the half and quarter re-warm, a stage final in `checkpoints/stageA`, `stageB`, and `stageC`):

```bash
bash tank/v8/run.sh --full --curriculum v87
```

`--curriculum stages` is the same plan. The second log line then reads `tank v8.7` and `curriculum=v87` (or `curriculum=stages`). A stage A round reads `stage=A … star_sites=all` with `stars_per_wave=5`. Stage B reads `star_sites=10:10,10:7,10:13` with `stars_per_wave=3`. Stage C reads `star_coef=2 stars_per_wave=1 star_sites=all`. The skill map is the twelve-net v8.6 map.

To train the v8.6 schedule on this branch (50 warm rounds, then the 200-round bridge, same league and reward):

```bash
bash tank/v8/run.sh --full --curriculum v86
```

The second log line then reads `tank v8.6` and `curriculum=v86`, with `star_warmup=50` and `bridge=200`.

To train v8.5 exactly on this branch, including the eight-net roster, the free loadout head, and the teacher seating:

```bash
bash tank/v8/run.sh --full --league v85
```

The reward flags are already the v8.5 defaults, so `--league v85` is the whole difference. On the v8.5 branch the CPU smoke (`OMP_NUM_THREADS=1 python3 -m tank.v8.train --full --star-warmup 1 --rounds 2 --eval-every 0 --device cpu`) hashed net_05 `6b8d2edb5078d1c9…`, `best.js` `e718c0ba8d8c…`, 794,564 bytes. `--league v85` is that roster and that seating RNG. A newer torch can move the hash without moving the seating.

To train v8.4 exactly on this branch:

```bash
bash tank/v8/run.sh --full --league v85 --breadcrumb center --breadcrumb-full 0 --place-key standings
```

On the v8.4 CPU smoke (`OMP_NUM_THREADS=1 python3 -m tank.v8.train --full --star-warmup 1 --rounds 2 --eval-every 0 --device cpu`), those three reward flags with the v8.5 roster reproduce v8.4 bit for bit: net_05 `95e4ba178535d3ff…`, `best.js` `fb12d18910f3…`, 794,203 bytes. The same smoke without the reward flags is the v8.5 smoke above. Its two full rounds took 2.48 s and 2.71 s, the same as v8.4's 2.50 s and 2.71 s. The per-tick path costs nothing measurable.

To train v8.3 exactly on this branch:

```bash
bash tank/v8/run.sh --full --league v85 --shell-rules v8.2 --fire-guard off --wasted-shot 0 --hidden 256 \
  --breadcrumb center --breadcrumb-full 0 --place-key standings
```

`--shell-rules v8.2` selects `--engine v8.2` and `--map arena`, the v8.3 simulator and map generator. Its observations carry a private `_engine` key, so the features and move mask keep the v8.3 encoding there: 30-tick skill scales, and a bomb blocks a `go`. The export writes `const ENGINE`, so the JS does the same. This was checked against `6b14f13` (seed 20261015, `--star-warmup 2 --rounds 2 --eval-every 0 --device cpu`, `OMP_NUM_THREADS=1`):

- those flags give the v8.3 rank run's eight weight hashes (net 0 `607e005308ad25ce`);
- `--reward default --hidden 256` gives the v8.2-reward run's eight (net 0 `c12b70b8dff6f94e`). The v8.2 modes default to `--breadcrumb center --breadcrumb-full 0 --place-key standings` already.

Pass `--full` every time. Without it, `run.sh` only runs the long loop when `torch.cuda.is_available()` is true, so a CPU-only torch wheel silently turns the slot into a 2-round smoke. Smoke skips the stages.

Time budget: on the review sandbox a 1200-tick round on the platform engine takes about 2.5 s (2.49 to 2.65 s over three rounds), and a held check about 6.5 s. 10000 rounds plus 500 checks is about 8 hours. If `round 1/10000 end` on CUDA is well above 5 s, `bash tank/v8/run.sh --full --device cpu` is likely the faster run on that box. Rollouts are batch-1 forwards, so the GPU mostly helps the PPO update.

There is no `--resume` flag. If the process dies, the per-net top files, `checkpoints/last`, and any stage directory that was finished (`checkpoints/stageA`, then `stageB`, then `stageC`) still hold weights. A restart of `bash tank/v8/run.sh --full` begins again from fresh Gaussian weights. It does not continue the collapsed v8.6 run. `load_stage_final` is how a later process would load one of those directories. v8.12a still has no such flag. A finished block must be continuable from its export at the next curriculum round; that requirement is [Continue from an exported net](#continue-from-an-exported-net-required-not-built), and it is not built.

## v8.4: the brief, point by point

v8.4 is stacked on v8.3 (`cursor/tank-v8-3-rank-reward-402d`, `6b14f13`) and keeps the v8.3 rank reward. Its main change is that the simulator now plays the game AGX Cool plays. The v8.3 simulator differed from the platform in 19 of the 23 engine rules in [the rule table](#rule-by-rule) and in its shell flight, and the live TEST tip (v8.2 `best.js`, `net_05` at r9640, hash `2e509701829d`) showed the cost: it shot itself off steel, fired most of its shells into walls, and ran out of seat CPU.

The evidence is 32 platform matches in `docs/tank/traces/`:

- the tip's two TEST matches of 2026-10-16, 10:25 and 10:30 HKT (`58ceb87b`, `ee749840`);
- 13 TEST and 17 MAIN jobs from 11:40 to 13:00 HKT the same day, gzipped under `docs/tank/traces/platform/`.

Each match has the platform's replay, every tick's authority state and events. 28 of them also have our seat's `training.jsonl`: every `act` input and the commands the platform applied. Two checkers run the simulator's own code against all of it and report no mismatch (see [How it is checked](#how-it-is-checked)).

What v8.4 does about each point of Jacky's brief:

0. **Simulator equals competition.** `--engine platform`, the default, is the platform executor, call cadence, vision, shell flight and hits, reload, skills, bombs, kill credit, spawns, observation schema, and maps, fitted rule by rule. [Simulator parity](#simulator-parity-the-platform-engine) lists each rule with its source and count, what v8.3 did, and where v8.4 does it.
1. **Ricochet and walls.**
   - Only steel reflects, and only a diagonal shell. A straight shell into steel stops, 894 of 894 times.
   - "Reflect ≤ 3" is three steel contacts: two reflections, and the third contact ends the shell as `bounce_limit` (248 times). `MAX_BOUNCES` stays 2.
   - Sand never reflects. A brick breaks on its second hit and a mound on its first; every brick in the 32 replays fell on its second point of damage.
   - A bounced shell hits its owner. All 72 traced self-hits were bounced shells. The fire guard masks a shot that can come back.
2. **Busy-nothing.** The fire guard masks straight shots into adjacent steel, and every shell that touches no rival costs 0.05. The move mask already forbids a `go` into a wall. Training now also covers the mid-move calls the platform makes.
3. **Suicide bomb.** It is real. The rules page says a bomb deals "2 damage (including to yourself)", and the replays show 6 own-bomb hits, all 2 damage. v8.4 keeps it and raises bomb damage from 1 to 2, as traced.
4. **Size cut.** The trunk is 348 → 128 → 128, 64,151 parameters, 40% of v8.3's 161,047. A CPU smoke `best.js` measures 794,203 bytes and projects 2.31 s of the 10 s seat CPU with load headroom, at the 600 calls a 1200-tick match can make. Any trained weights of that shape project at most 2.99 s. The live tip projects 63 s. "384" was the 348 input features; no layer is 384 wide. See [the size cut](#v84-size-cut-and-the-seat-cpu-budget).
5. **Reward.** The v8.3 rank reward is unchanged, plus the 0.05 wasted-shot charge. No bounce term was needed: with the guard on, the self-hits left are tanks walking into their own shell's path after firing, and the rank reward already charges for those.
6. **Visual inspector.** `tank/v8/viewer/index.html` replays an AGX Cool match, its simulator shadow, or a simulator match on a canvas, side by side and frame by frame. See [Visual inspector](#visual-inspector).

`--engine v8.2 --shell-rules v8.2 --fire-guard off --wasted-shot 0 --hidden 256` trains v8.3 exactly; `--shell-rules v8.2` selects the v8.2 engine on its own. From [What v8.3 changes](#what-v83-changes-and-why) on, this page is the v8.3 guide, updated where v8.4 changes a default.

## What v8.4 changes, and why

| Piece | v8.3 | v8.4 | Why |
| --- | --- | --- | --- |
| Engine (`--engine`) | `v8.2`: one command per tick, decisions only when stopped, unlimited vision, bombs 1 damage, 30-tick skills, one kill credit, fixed spawns | `platform`: the executor, cadence, vision, hits, reload, skills, bombs, kills, spawns, and schema as traced | 19 of 23 engine rules differed from the platform. [Simulator parity](#simulator-parity-the-platform-engine) has each one. |
| Maps (`--map`) | `arena`: the local generator, no interior steel | `platform`: the 32 recorded maps, transposed half the time | The generator never built interior steel (0% against 4.4% on the platform), so a net trained on it never met the steel it shot itself off. |
| Shells (`--shell-rules`) | `v8.2`: brick and mounds reverse a shell, steel kills every shell, own shells pass through their owner, pierce lasts 30 ticks at 1 damage and passes through tanks, shells fly 24 cells | `platform`: diagonals bounce off steel (at most 2 times), straight shells stop on steel, brick and mounds absorb, a bounced shell hits its owner, pierce is the next shell only, at 2 damage, and destroys the block it breaks through, no range limit | The rules page and 32 replays, which `replay_check.py` matches on every shell step. v8.3 nets never saw a steel bounce or a self-hit. |
| Fire mask (`--fire-guard`) | ammo and cooldown | also illegal: a steel dud, or a shot whose path bounces back to the shooter | The bounce is a deterministic function of the map, so a mask removes the self-hit without the net having to learn it from rare penalties. |
| Move mask | terrain, a rival's cell, a bomb | terrain, either end of a rival's move | Platform `go` rejections (143 of 143). Bombs do not block. |
| Wasted shot (`--wasted-shot`) | none | −0.05 per shell that ends without touching a rival tank or shell | Fire into walls was free, and the idle test cannot see it. |
| Trunk (`--hidden`) | 348 → 256 → 256, 161,047 parameters | 348 → 128 → 128, 64,151 | The brief asks for about half the parameters with hidden 128. It fits the 10 s seat CPU with 70% to spare in the worst case. |
| JS forward | dense multiply-adds, with a `finiteNum` call on every weight and input in the loop | typed arrays checked once at load, zero inputs skipped, shortest float32 text | 21.6 → 1.09 ms per `act` on QuickJS for the tip's own weights, with the same 313 recorded platform actions. |
| Rank reward | | unchanged | None of the reports points at a rank term. |

`train.py` prints `tank v8.4` and the new settings on its second line. `summary.json` records `cut: v8.4`, `engine`, `map`, `shell_rules`, `fire_guard`, and `wasted_shot`. Seat rows, `round.md`, and `reward-terms` add `shots`, `wasted_shots`, and `self_hits`.

## Simulator parity: the platform engine

### Sources

- **Rules page.** agx.cool/docs/tank is rendered on the client. Its text is the `rules_markdown` record for `rsi-tank-3.1` in the site bundle `https://agx.cool/assets/index-Bwz3KOrf.js`, record sha256 `184cc0bfa73ce9c3aae310880385b4617f5d675fcadc72ec75d090524a3b5340`. The same bundle carries an `rsi-tank-3.0` record (`3ccfe8a1cac66fc9a950c1ba4d18f0b62bbe76d39490ca348fb0233fce2fcf2d`). Its game rules are identical; only the compute budget differs (see [the size cut](#v84-size-cut-and-the-seat-cpu-budget)). Every job record names the simulation `rsi-tank-3.0` under the `rsi-tank-3.1` rules.
- **Platform JS.** The bundle has the kit, the rules text, and the replay viewer (`assets/CnVgEk9g.js`), which reads a `bounces` count and a `kind` for every shell. The game engine itself runs on the server and is not in the bundle.
- **Replays.** 32 `replay.json` files (`agent-tournament.replay.v2`) from the job API (`GET /jobs/{id}/replay.json`, read only). Each is the authority state of every tick, plus events: each shot, ricochet, block (with the tile, or `bounce_limit`), hit, clash, terrain damage, explosion, kill, pickup, and rejection.
- **Training files.** 28 `training.jsonl` files (`GET /jobs/{id}/training.jsonl`), one per match except four MAIN jobs whose export was empty. Each line is one `act` call of our seat: the raw observation and the commands the platform applied.
- **Older traces.** The 157 overnight matches on `cursor/overnight-2026-10-15-traces-5911` (`58f5003`) are observations only. They gave the first shell geometry, below.

### How it is checked

```bash
python3 -m tank.v8.platform_check docs/tank/traces   # executor, cadence, vision, hits, reload, skills, bombs, kills, spawns, schema
python3 -m tank.v8.replay_check docs/tank/traces     # every shell step, block, and terrain event
```

Both search the directory recursively, read `.gz`, and exit 1 on any mismatch. `platform_check` runs `Match(engine="platform")` on each replay's own state: it replays our seat's recorded commands through the executor, steps every shell against every tank, and so on. It prints one count per check, and all are agreements. `replay_check` steps every shell through `ricochet.step` on the replay's map, updated as blocks break. `PlatformReplayTests` and `PlatformEngineTests` pin the counts.

The [viewer](#visual-inspector)'s shadow is the third check. It plays a whole match in the simulator, with our seat on its recorded commands and the rivals fed from the replay. On both TEST matches it differs from the platform on 0 of 1,200 and 0 of 1,100 frames.

### Rule by rule

DOCS is the rules page, TRACE the 32 replays and 28 training files. Counts are agreements; there are no disagreements.

| Rule | Platform (source, count) | v8.3 simulator | v8.4 (`sim.py`, `engine="platform"`) |
| --- | --- | --- | --- |
| Tick | 1 tick = 0.1 s, 1200 ticks, 3 lives, 3 hp (DOCS, job config) | same | same |
| Call cadence | `act` is called when the queue is empty and at least 2 ticks after the last call, mid-move included (DOCS; TRACE 4,853 calls) | only when the queue is empty and the tank is stopped, so never mid-move | `seats_to_act` |
| Empty or faulted reply | queues nothing; the next call is 2 ticks later (TRACE 1,775 stopped, 10 mid-move) | queued a `wait` | `finish` |
| Commands per tick | one hull command (go, turn, wait) and one turret command (aim, fire, skill, bomb) per tick in queue order; a turret command runs while moving; a rejected command is consumed (DOCS; TRACE 19,835 ticks of position, hull, and turret) | one command per tick, none while sliding | `_execute_platform` |
| Order in a tick | turret commands in seat order (TRACE 385 of 385 multi-shot ticks), then the gos starting from seat `tick % 4` (25 of 25 two-into-one-cell ticks), against the tick-start cells (13 of 13) | each tank's command in seat order, against the current cells | `_execute_platform_tick` |
| What blocks a `go` | terrain, a rival's cell, either end of a rival's move; not a bomb (TRACE 143 of 143 `blocked_tank`, 14 bomb crossings; 22,958 gos of every seat) | terrain, a rival's destination, a bomb | `go_block`; the move mask (`blocked_cell`) agrees |
| Move into a wall | rejected `blocked_terrain` and consumed; the hull is used for the tick (DOCS; TRACE executor) | same | `_start_go` |
| Shot origin | the cell that holds the hull's center at the start of the fire tick; the shell's first step is on the fire tick (TRACE 4,742 of 4,742 shots) | the cell next to `me.cell`; no shell if that cell is solid | `_fire_platform` |
| Fire into adjacent steel | a straight shell stops at once: a round and the 5-tick cooldown are spent (TRACE 112 of 4,742 shots) | same cost, no shell | `_fire_platform`; masked by the fire guard |
| Shell against tank | a hull within half a cell of the shell's half-step point is hit there (TRACE 77 of 77); else a hull inside the end cell (1,260 of 1,260); 47,151 shell-tank steps | a tank whose cell is the shell's cell | `_shell_meets`, `_move_shells_platform` |
| Shell against shell | rival shells meeting at the half step cancel (283 of 290; the other 7 hit a tank first), then flying rival shells ending in one cell (240 of 240); a stopping shell does not (0 of 12); a cancelled shell does no block damage; own shells never cancel (TRACE 16,802 ticks) | any two shells in one cell, own included; a head-on swap never cancels | `_move_shells_platform`, `_clash` |
| Vision | rivals within 8 cells (Euclidean, cell to cell) with a clear line; grass and cloak hide past 1 cell (DOCS; TRACE 11,830 rival sightings); own shells always, others in range and sight (3,458); rival bombs in range and sight, not on grass (406) | rivals at any range with a clear line; every shell and bomb | `_can_see_platform`, `_sees_shell`, `_sees_bomb` |
| Reload | one round per 12 ticks; a shot does not restart a running reload; an ammo crate fills 4 and clears it (DOCS; TRACE 104,122 tank-ticks) | every shot restarts the reload | `spend_round`, `_collect` |
| Skill durations | shield 30, boost 40, cloak 40, pierce 60 (DOCS; TRACE boosted moves end 40 ticks after the skill, 52 of 52 shots within 59 ticks of pierce were pierce) | 30 each | `_skill_platform`; features scale by 40, 40, 60 |
| Skill cooldowns | shield 120, boost 100, pierce 110, cloak 140, repair 150 (DOCS; TRACE the shortest gap per skill is exactly that, over 365, 87, 42, 33, and 6 gaps); the cooldown keeps counting while dead (222 respawns) | 120 each, cleared at respawn | `SKILL_CD`, `_decrement`, `_revive` |
| Bombs | 2 damage to every tank in a cross of reach 2, the owner included; solids stop an arm and brick and mounds take 1; fuse 20; one at a time; cooldown 40 after it explodes (DOCS; TRACE 115 explosions, 419 hits, 6 on the owner) | 1 damage; placed at the hull's exact position; a bomb blocks a `go` | `BOMB_DAMAGE`, `blast`, `_place_bomb` |
| Bomb cell | the tank's cell, or while moving the cell the move started from (TRACE 115 of 115, 55 mid-move) | the hull's position | `_place_bomb` |
| Kill credit | every rival that hits on the killing tick gets the kill; damage resolves at the end of the tick; an own shell or bomb credits nobody (DOCS; TRACE 297 kills, 3 with two killers, 16 to nobody) | the first killing hit only, at once | `hurt`, `_resolve_deaths` |
| Spawns | seat `s` spawns at `(s + k) % 4`, `k` drawn per match (TRACE 32 of 32 rosters); hull and turret per spawn (128 of 128) | fixed `(s + 2) % 4` | `spawn_shift`, `_make_tank` |
| Observation schema | `map` on the first call and on the next call after terrain changes (DOCS; TRACE 6,713 observations); `me.skill` is null on the first call (28 of 28); events `[type, a, b]` (722) | `map` on every call | `observation` |
| Loadout | read from the first reply only; `first` is never set again, so a respawn does not re-pick (DOCS; TRACE 28 files) | same | same; the `greeted` flag is never reset |
| Score | `3 × kills + 2 × stars + 2 × lives` (DOCS; TRACE 128 of 128 seats) | same | same |
| Maps | 32 recorded maps: 4.4% of interior cells steel, 12.6% brick (TRACE) | the local generator: 0% interior steel, 8.5% brick | `--map platform` (`arena.load_map`, `platform_maps.json`) |

v8.3 matched the platform on 4 of these 23 rules (tick, move into a wall, loadout, score) and differed on the other 19. The shell flight rules (ricochet, sand, self-hits, pierce, range) are in [Shell rules](#shell-rules-platform-traces-and-the-simulator), and v8.3 got every one in [its table](#what-the-v82-simulator-got-wrong-and-what-v84-changes) wrong. All are fixed under `--engine platform`. The v8.2 engine keeps every v8.3 behavior so `--engine v8.2` replays v8.3.

### The brief's items, answered

| Item | Verdict | Evidence |
| --- | --- | --- |
| Which tiles reflect | Steel only (black on the board), and the steel border. Only a diagonal shell reflects. | DOCS; 962 replay ricochets, all diagonal with steel among the three cells ahead |
| "Inclined angle" | There are 8 headings, so a shell is straight or diagonal. Straight into steel stops; a diagonal reflects by the [geometry table](#diagonal-geometry-from-the-traces). | DOCS; 894 of 894 straight steel stops |
| "Reflect ≤ 3" | Three steel contacts: two reflections, then the third contact ends the shell as `bounce_limit`. Enforced as `MAX_BOUNCES = 2`. | DOCS "at most 2 times"; 248 `bounce_limit` stops |
| Sand | Brick (2 durability) breaks on its second hit, a mound (1) on its first. Neither reflects; the shell is gone. | DOCS; 1,191 shells absorbed, 1,263 of 1,263 terrain events predicted; 412 bricks fell from 1 left, and the 12 that fell from 2 took 2 that tick (9 pierce shells, 2 pairs of shells, 1 pair of bombs) |
| Self-hit after a bounce | Yes. An own shell hits its owner only after it has bounced. | 72 self-hits: 67 by a shell that bounced on an earlier tick, 5 point-blank on the fire tick; 0 unbounced |
| Pierce against normal | The next shell within 60 ticks: 2 damage, stops on the first tank, one break-through that destroys the block (both sides in a squeeze). Bounces off steel like a normal shell. | DOCS; 12 of 12 pierce hits dealt 2 and ended the shell, 19 break-throughs, 26 pierce ricochets |
| Fire and move into walls | A `go` into a wall is rejected and consumed. A straight shot into adjacent steel is a dud that spends a round. | DOCS; 112 duds in 4,742 shots |
| Skill and loadout on the first call only | Yes. No respawn repack. | DOCS; 28 of 28 first calls |
| Map and observation schema | `map` only when it changes; `me.skill` null on the first call. | DOCS; 6,713 observations |
| Tick timing | `act` at least 2 ticks apart, mid-move included; one hull and one turret command a tick. | DOCS; 4,853 calls, 19,835 ticks |
| Score | `3 × kills + 2 × stars + 2 × lives` | DOCS; 128 of 128 |
| Lives and hp | 3 lives, 3 hp, respawn after 30 ticks with 20 ticks of immunity | DOCS; job config; 12 of 12 hits on a guarded tank absorbed |
| Suicide bomb | **Real.** A bomb deals 2 to its owner, and the self-kill credits nobody. Kept, at 2 damage. | DOCS "2 damage (including to yourself)", "destroying yourself gives nobody a kill"; 6 own-bomb hits of 2 |

### UNVERIFIED

Implemented as described and not contradicted by any trace, but not pinned by one either:

- **Supply waves.** The ammo and repair sites and timing are the v3 model. The shadow takes pickups from the replay instead of predicting them.
- **Boost turn.** The page says a boosted turn does not use the hull. No trace separates it.
- **Cloak duration.** 40 is the page's. The vision check fits 39 to 41.
- **Own bombs in view.** Shown to their owner; no traced seat placed one.
- **Rejection names.** `bomb_cooldown` has never been traced. For fire, the cooldown is checked before ammo; one `no_ammo` appears in 370 fire rejections.
- **Repair.** "+1 HP at once (150)" is the page's. The nets cannot pick it (`LOADOUTS` is the v8 lock); 6 traced repair gaps are rivals'.
- **End-cell clash.** A shell cancelled in an end-cell clash does no block damage. The half-step case is traced (1 of 1); the end-cell case is assumed the same.
- **Rival commands.** Rivals' replies are not in any trace, so rival executor details (rejections, queue order) rest on our seat's 19,835 ticks and every seat's 22,958 gos.
- **Platform CPU factor.** `PLATFORM_QUICKJS_FACTOR` comes from two matches of one file.
- **Shuttling.** Why the tip shuttled mid-move (see [busy-nothing](#3-charge-the-wasted-shell---wasted-shot)) is not settled. v8.4 now trains on mid-move calls.

## Shell rules: platform, traces, and the simulator

The page, verbatim:

> `s` steel (indestructible; diagonal shells bounce off it), `b` brick (2 durability), `m` earth mound (1 durability), `g` grass (concealment), `w` water (blocks tanks, not shells).
>
> Shells travel 1 cell per tick (√2 cells diagonally) and deal 1 damage (2 for piercing shells).
>
> A shell that hits brick or an earth mound deals 1 durability damage and disappears; a piercing shell can break through one block and keep flying. Diagonal shells bounce off steel (at most 2 times); straight shots are stopped by steel. Two shells from different owners that collide cancel each other.
>
> Pierce (pierce): within 60 ticks, your next shell deals 2 damage and can break through (110).

### The answers

| Question | Answer | Source |
| --- | --- | --- |
| Which tiles reflect a shell? | Steel `s` only (black on the board), and the map edge, which is a steel ring. Only diagonal shells reflect. All 962 replay ricochets are diagonal with steel among the three cells ahead; none is off brick or mound alone. | DOCS, TRACE, REPLAY |
| Which absorb or break? | Brick `b` (2 durability) and mound `m` (1), the sand-colored breakables. The shell takes 1 durability and is gone. It never reflects: all 1,191 replay shells that met brick or mound stopped there. Water and grass do not stop shells. | DOCS, TRACE, REPLAY |
| Does the angle matter? | There are only 8 headings, so the only angles are straight and diagonal. A straight shell into steel stops (894 of 894 in the replays). A diagonal one bounces, and where it goes depends on which of the three cells ahead are solid (next table). | DOCS, TRACE, REPLAY |
| Can an own shell hit its owner after a bounce? | Yes, and only after a bounce. The replays have 72 self-hits: 67 by a shell that had bounced on an earlier tick and 5 point-blank, a diagonal that reversed off adjacent steel on its fire tick. No unbounced own shell ever hit its owner. Clashes are only between shells of different owners. | TRACE, REPLAY |
| Pierce against normal? | Pierce is the next shell after the skill, within 60 ticks. It deals 2 damage to a tank and stops there. It bounces off steel like a normal diagonal and stops on steel straight on. Its one break-through destroys the block, a full brick included, and the next brick or mound stops it and takes 1. | DOCS, REPLAY (19 break-throughs, 26 ricochets, 12 hits) |
| Is there a range limit? | No. Replay shells flew 25 to 32 cells before steel or the bounce cap stopped them. A third steel contact is blocked as `bounce_limit` (248 times). | REPLAY |

### Diagonal geometry, from the traces

A shell at cell `(x, y)` heading `(dx, dy)`. `A` is the diagonal cell ahead. `X = (x + dx, y)` and `Y = (x, y + dy)` are the two side cells. "Solid" is `s`, `b`, or `m`. Counts are traced shell steps of the 157 overnight matches whose next observation shows the outcome. A shell that is simply not seen again (out of view, into a tank, or stopped) is not counted as either outcome. That happens to about a third of shells in plain straight flight too (547 of 1603 diagonal steps), so it is visibility, not a rule.

| A | X, Y | Outcome | Traced |
| --- | --- | --- | --- |
| any (straight shell, next cell steel) | | stops | 306 of 306 |
| any (straight shell, next cell brick or mound) | | absorbed, the tile takes 1 | 27 brick, 19 mound |
| brick or mound | any | absorbed on A | 25 of 25, none reflected |
| steel | both open (a convex corner) | reverses, stays in its cell this tick | 52 |
| steel | X solid, Y open (a wall along x) | `dx` mirrors, the shell moves to Y | 37 with X steel, 3 with X brick or mound |
| steel | Y solid, X open | `dy` mirrors, the shell moves to X | 35 with Y steel, 4 with Y brick or mound |
| steel or open | both solid, steel among A, X, Y | reverses in place | 32 |
| open | at most one solid | flies on to A, no deflection | 267 of 268 |
| open | both brick or mound | gone, and each side loses 1 durability | 1, and 53 in the replays |

`tank/v8/ricochet.py` is that table. The replays then confirmed it on every shell step, with the bounce count the observations could not show.

### The replay check: 32 platform replays

`python3 -m tank.v8.replay_check docs/tank/traces` steps every shell of every replay through `ricochet.step` on the replay's own map (updated as blocks break), with the simulator's pierce break-through and block damage. It compares the result with the platform's next tick: the shell's cell, heading, and bounce count, or the event that ended it.

| | 10:25 HKT (`58ceb87b`) | 10:30 HKT (`ee749840`) | All 32 |
| --- | ---: | ---: | ---: |
| shell steps matched (cell, heading, bounces) | 948 | 753 | 21,823 |
| blocks matched (tile, or `bounce_limit`) | 132 | 84 | 2,333 |
| ricochets, all diagonal, all with steel among A, X, Y | 48 | 44 | 962 |
| straight shells stopped by steel | 72 | 30 | 894 |
| shells absorbed by brick or mound | 46 | 48 | 1,191 |
| third steel contact, blocked as `bounce_limit` | 14 | 6 | 248 |
| terrain events predicted (tile and durability) | 47 of 47 | 52 of 52 | 1,263 of 1,263 |
| hits, all in the shell's cell or at its half step | 42 | 40 | 1,348 |
| self-hits, all by a shell that bounced | 7 | 8 | 72 |
| mismatches | 0 | 0 | 0 |

What that settles:

- **Steel reflects, sand does not.** No shell ever reflected off brick or mound, whatever the angle. A straight shell into steel stops; it never reflects. A diagonal into steel reflects as the geometry table says, on all 962.
- **Sand breaks on the second hit.** Each shell that stops on a brick or mound takes 1 durability off it. A brick goes 2 → 1 → gone, a mound 1 → gone. Two shells (or two bombs) on one brick in one tick take it from 2 to gone together; `replay_check` sums the tick's damage per block.
- **Squeezes.** A diagonal squeezed between two breakable side cells is gone, and both sides lose 1 (53 times; `ricochet.squeeze_sides`). A brick or mound next to steel is never damaged by a shell that bounces off that steel.
- **Own shells.** 67 self-hits came from a shell that had bounced on an earlier tick. The other 5 were point-blank: a diagonal fired into adjacent steel reverses inside the shooter's cell on its fire tick (for example `ee749840` seat 3 at t410, t504, t514, t555, t563). No shell that had not bounced hit its owner. All 524 clash events were between shells of different owners.
- **Pierce.** 12 pierce hits, each 2 damage, and each ended the shell. 19 break-throughs: the block is destroyed, a full brick included (8 times), and the shell flies on into that cell. After it, a pierce shell is a normal shell: the next brick or mound stopped it and took 1 (14 times). The one pierce squeeze (`cf343b16` t39) destroyed both sides and flew on.
- **Range.** None. Every shell ended on a block, a hit, a clash, or the bounce cap.

The job records also name the runner, `rsi-quickjs-2`, and the forfeits: our seat `budget_exhausted` at tick 785 (171 calls) and tick 663 (142 calls). See [the size cut](#v84-size-cut-and-the-seat-cpu-budget).

### A shell fired mid-move

The platform calls `act` while a tank is moving (55% of traced decisions), and `me.cell` is then the destination. A shell leaves from the cell that holds the hull's center at the start of the fire tick: the cell being left until the hull is halfway, the destination after that (4,742 of 4,742 replay shots). The platform engine decides mid-move and fires from that cell (`_fire_platform` uses the tick-start cell).

The fire guard does the same. Fire waits a tick behind an aim, and the hull keeps sliding meanwhile, so a moving tank's shot can leave from either side of the boundary. `_shot_cells` (`actions.py`, and `shotCells` in the JS) returns both candidates, and the guard masks the shot if either path comes back. A stopped tank fires from `me.cell`.

### What the v8.2 simulator got wrong, and what v8.4 changes

`Match(shell_rules="platform")` (the default for `--reward rank`) fixes these. `shell_rules="v8.2"` keeps the old code path, bit for bit.

| v8.2 behavior | Where | Platform, as v8.4 plays it |
| --- | --- | --- |
| Brick and mounds reverse a shell, up to 2 times | `sim.py` `_shell_terrain` | absorbed, the tile takes 1 (`_advance_platform`) |
| Steel kills every shell | `_shell_terrain` | a diagonal bounces per the table (`ricochet.step`); a straight shell stops |
| A diagonal squeeze between two solid sides kills the shell | `_advance_shell` | reverses when steel is among A, X, Y; gone between two breakables, and both lose 1 (`ricochet.squeeze_sides`) |
| Own shells pass through their owner | `_resolve_shell` | a shell that has bounced hits its owner; the death is noted `own_shell` and counts as a suicide |
| Two own shells in one cell cancel | `_clash` | only shells of different owners cancel |
| The shell spawns on the adjacent cell, and a solid adjacent cell spawns nothing | `_fire` | the shell starts in the shooter's cell and runs one step on the fire tick, so a diagonal into an adjacent steel corner reverses into the shooter (`_fire_platform`) |
| Pierce lasts 30 ticks, 1 damage, through any number of tanks | `_fire`, `_resolve_shell` | the next shell only, 2 damage (`PIERCE_DAMAGE`), stops on the first tank; it breaks through one brick or mound and destroys it, a full brick included (`_advance_platform`) |
| A shell flies at most 24 cells (`SHELL_RANGE`) | `_move_shells` | no range under platform shells; a shell ends on a block, a hit, a clash, or the bounce cap |

`ShellRuleTests` pins every row against the traced and replayed geometry, plus self-hits, the clash rule, pierce, and the wasted-shot accounting.

## Bounce-safe firing: the v8.4 paradigm

v8.4 keeps the v8.3 rank reward as it is and changes three things around it.

### 1. Train on the platform's game

`--engine platform` and `--shell-rules platform` are the defaults under `--reward rank`, on the recorded maps. Without them the net cannot learn anything about steel. In the v8.2 simulator a shell into steel just vanishes, and the generated maps have no interior steel to bounce off. With them, a self-hit costs what it costs on the platform: hull hp (`hp_lost`), and a life and the forfeit when it kills (`taken_out`).

### 2. Mask the shots that come back: `--fire-guard`

A self-hit is a deterministic function of the map, the shooter's cell, and the aim. So it is masked, not left to the reward. Fire is illegal when either:

- **a dud:** steel stops the shell on its first cell (straight into adjacent steel); or
- **a bounce-back:** on the current map, after at least one bounce, the shell's path enters a cell it can leave from, the tank's cell, or the cell this decision's move heads to.

The path is `ricochet.trace` over `GUARD_STEPS` (63) cells, three crossings of the map, since a platform shell has no range and ends by its third steel contact at the latest. It applies the 2-bounce cap on static terrain. A pierce shot (`me.pierce`) breaks through the first brick or mound, or both sides of a squeeze, as on the platform. It ignores tanks and other shells, so it is conservative: it also blocks a shot that would hit a rival before it came back.

The guard depends on the move and the aim. The trainer draws the heads in the order move, aim, fire, util. After move and aim are drawn, `guarded_fire(obs, move, aim)` replaces the fire mask. The fire logits do not see move and aim, only the legal set does. The transition stores the mask that was applied, so the PPO log-prob is exact: `FireGuardTests` recomputes every stored transition's log-prob from the stored masks.

The exported `best.js` carries `const FIRE_GUARD = true;` and runs the same guard in JS (`shellStep`, `fireHazard`, `guardedFire` in `js_policy.js`). The guard runs after the greedy move and aim, and again in `commandsFromHeads`. The JS guard is checked against Python on 40 random maps, every move and aim, and moving tanks. Frozen v5, v6, and the teachers are not masked.

Effect, on untrained 348 → 128 → 128 nets on the platform engine and maps: the same 3 rounds and seeds each way (1 warm, 2 full), 24 net seat-matches, 1200 ticks.

| | Shots per seat | Wasted per seat | Self-hits per seat | Own-shell or own-bomb deaths, 9 matches |
| --- | ---: | ---: | ---: | ---: |
| guard off | 95.5 | 87.7 | 4.87 | 30 |
| guard on | 90.9 | 81.3 | 0.46 | 4 |

The guard removes 91% of self-hits and costs about five shots in 96. With the guard off, 87 of the 117 self-hits were shots the guard masks, 29 were walk-ins, and 1 had a path the static map did not predict (a block broke under it). With the guard on, all 11 were walk-ins: the tank moved into its own shell's predicted path after the shot left.

On the replays, `replay_check` runs the guard on every shot each seat fired, on the map of its fire tick. It would have masked 564 of the 4,742 shots (11.9%): all 112 steel duds and 70 of the 72 self-hits. The cost is the conservative part: 147 of the 1,276 rival hits came from shots the guard would have masked, since it ignores tanks in the path. That is the price of a mask that needs no tank prediction. A net trained under it learns to take the shots that stay legal.

### 3. Charge the wasted shell: `--wasted-shot`

Each shell that ends without touching a rival tank (a hit, shield absorbs included) or cancelling a rival shell costs `--wasted-shot` (0.05 under rank, 0 otherwise). The charge is paid at the window close, as the `wasted` term. That includes duds, shells absorbed by walls, shells stopped by the bounce cap, and own-shell self-hits.

This is the busy-nothing fix. The tip's two TEST matches show it (`replay_check`, per shell, until the seat ran out of budget):

| Match | Shots | On a rival | Straight into adjacent steel (dud) | Other steel | Brick or mound | `bounce_limit` | Own hull |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 10:25, seat 0 | 71 | 0 | 37 | 21 | 7 | 3 | 3 |
| 10:30, seat 3 | 61 | 2 | 0 | 26 | 19 | 5 | 8 |

One more 10:30 shell ended in a clash. Over all 32 replays, all seats, the 4,742 shots ended: 1,276 on a rival, 1,050 in a clash, 782 on steel after flying, 112 as duds, 935 on brick, 256 on a mound, 248 at the bounce cap, 72 on their owner, and 11 still flying at the end. The idle test (`window_idle`) asks whether a seat came within 3 cells of a star or a rival and whether it made progress. It does not look at shells at all. A seat that fires into walls next to a rival is engaged, so it is never idle. Under v8.3 a shell into a wall cost nothing. 0.05 is a fortieth of a star. An untrained net wastes about 80 shells in a 1200-tick match (−4.0). A net that fires only with a line on a rival wastes a few. A shot that lands pays +3 for a kill or saves the rival's hp, so the charge cannot outweigh a real chance to hit.

### Moving into walls

"Moving into walls" is already masked. The move head's N, E, S, and W are legal only onto an open cell: not steel, brick, mound, or water, and not a rival's cell or either end of a rival's move. That holds in both `masks` and the JS `legalMasks`. The JS caches `map`, because the platform sends it only on the first call and after terrain changes. So a v8.x net cannot command a `go` into a wall. It cannot turn toward one without moving either, because each move direction is a turn plus a `go`. On the platform such a `go` would be rejected and still use the hull for the tick.

The TEST traces agree: every one of the tip's `go` commands moved it (163 of 163 and 114 of 114). What looks like moving into walls is the tank shuttling beside them. In the 10:25 match 119 of its 162 consecutive moves reversed the previous one, and it covered 20 cells in 780 ticks, mostly `(1, 8)` and `(1, 9)` against the west steel wall. In the 10:30 match it was 101 of 115 moves, over 7 cells. 95% and 80% of its calls came mid-move, where `me.cell` is already the destination. The v8.3 simulator never called a tank mid-move, so the tip had never trained on those inputs. The platform engine does: training now sees `moving = 1`, fractional positions, and the destination `me.cell` on every mid-move call. Whether that alone stops the shuttling is **UNVERIFIED** until a trained v8.4 net plays.

### Rank reward: kept

The rank terms, the bridge, ρ, the value scale, and the place table are unchanged. The two new costs are inside it: a self-hit is `hp_lost` and `taken_out` in official points, and `wasted` is a small explicit term on its own line. No bounce or wall term was added. The mask already removes the shots a static map can predict, and the walk-ins it leaves are paid as `hp_lost` and `taken_out`. A dodge mask that also blocks walking into one's own shell path would be the next step if trained nets still walk in; its benefit is **UNVERIFIED**. `--wasted-shot 0 --fire-guard off` leaves only the engine and shell rules changed.

## v8.4 size cut and the seat CPU budget

### What the platform allows

From the same rules record:

> Each strategy source 4MiB, initialization 2 seconds, each callback 200ms, JS heap 128MiB … cumulative CPU per seat 10 seconds … CPU time under load on a shared machine may be about 1.5 times its idle-machine value; strategies should leave ample headroom.

`act` is called at least 2 ticks apart over 1200 ticks, so a seat gets at most 600 calls (`MAX_ACTS`). Across the 32 replays the 128 seats were called 78 to 578 times (mean 274), so 600 is a ceiling. The `rsi-tank-3.0` record allowed **30** CPU seconds per seat. rsi-tank-3.1 allows 10.

The TEST job records show the overrun. Both name the runner `rsi-quickjs-2`, and both forfeit the tip's seat for `budget_exhausted` (category `timeout_budget`): at tick 785 after 171 calls (`58ceb87b`), and at tick 663 after 142 calls (`ee749840`). The seat was charged 10 s for init and those calls, about 58 and 70 ms a call. Every later call is a fault, and the seat waits out the match.

### Calibration: the platform against this machine

`budget.py --calibrate` runs a module on QuickJS (the `quickjs` 1.19.4 pip package) over exactly the calls it answered in a trace, and divides the platform's 10 s by that. It refuses a file whose sha256 is not the trace's `source_hash`, and a trace whose seat did not run out of budget. The tip is on the v8.2 hold branch:

```bash
git show origin/cursor/tank-v8-2-best-tip-hold-6e1a:tank/runscript.js > /tmp/tip.js   # sha256 2e509701829d…
python3 -m tank.v8.budget --calibrate /tmp/tip.js
```

```text
58ceb87b (2e509701829d): 171 calls to tick 785, init 85 ms, act 21.55 ms, 3.77 s here, 58.5 ms/call there: x2.65
ee749840 (2e509701829d): 142 calls to tick 663, init 87 ms, act 21.62 ms, 3.16 s here, 70.4 ms/call there: x3.17
PLATFORM_QUICKJS_FACTOR is 3.2
```

So the platform charged 2.7 to 3.2 times this machine's QuickJS for the same file and the same inputs. The seat ran out during the next call, so each factor is slightly high, which is the safe side. `PLATFORM_QUICKJS_FACTOR` is 3.2, the larger one. The projection is

```text
seat CPU = (init + mean act × 600) × 3.2 × 1.5
```

on QuickJS, against 10 s. The 1.5 is the page's load headroom on top of the measured factor. Init (×4.8 against 2 s) and the slowest single call (×4.8 against 200 ms) are checked the same way. The factor is two matches of one file. **UNVERIFIED** beyond that: how much the runner's load moves it.

### The trunk: 348 → 128 → 128

The input is 348 features (`feature_dim()`). There is no 384 anywhere in the net, so "384" was the input width. The trunk is two ReLU layers. fc1 reads the 348 features, and its width is the number of channels. v8.3 had fc1 and fc2 both 256, and so the "256 channels" of the earlier note was fc1 at 256. v8.4 cuts both to 128, as briefed:

```text
348 features → fc1 128, ReLU → fc2 128, ReLU → move 5, aim 8, fire 2, util 3, loadout 4, value 1
```

Parameters are `h1·(348 + 1) + h2·(h1 + 1) + 23·(h2 + 1)`: 44,672 + 16,512 + 2,967 = **64,151**, 40% of v8.3's 161,047 (89,344 + 65,792 + 5,911). The brief asked for about half. `--hidden 160,128` is 79,415, the closest to exactly half, and also fits (table below). `--hidden 128` is the default, `--hidden 256` the v8.3 square trunk, and `--hidden H1,H2` any other (`model.param_count` gives its size). The input stays 348: cutting features would change what the net sees and the encoder parity, and would save little, since the runtime skips the zeros that make up most of the 348 on any call. Whether 128 units learn as well as 256 is **UNVERIFIED**; no trained comparison exists yet.

### Measured

`python3 -m tank.v8.budget` loads a module the way the platform does and times every `act` call, in CPU milliseconds. The calls are the 313 the tip answered in the TEST traces (`--sim-obs N` uses simulator observations instead). It runs QuickJS, Node, and Node `--jitless`, projects on QuickJS as above, and exits 1 if any limit fails. Each trunk is timed twice:

- **Fresh** is the Gaussian init, with about half the units on.
- **Saturated** sets biases that turn every fc1 and fc2 unit on for every call. Zero skipping makes that the most any trained weights of that shape can cost on these inputs.

QuickJS, 313 recorded calls, on this branch's head:

| Module | Params | Source | Init | Mean act | Slowest act | Platform, 600 calls (×3.2) | With load (×4.8) | Fits |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| tip `2e509701829d` as shipped (v8.2 runtime) | 161,047 | 3.327 MiB | 89 ms | 21.80 ms | 24.2 ms | 42.1 s | 63.2 s | no |
| 256 → 256 fresh | 161,047 | 1.867 MiB | 79 ms | 1.81 ms | 18.0 ms | 3.72 s | 5.58 s | yes |
| 256 → 256 saturated | 161,047 | 1.837 MiB | 74 ms | 2.71 ms | 19.0 ms | 5.44 s | 8.16 s | yes, 18% spare |
| 256 → 128 fresh | 125,207 | 1.457 MiB | 64 ms | 1.26 ms | 15.6 ms | 2.63 s | 3.94 s | yes |
| 256 → 128 saturated | 125,207 | 1.442 MiB | 63 ms | 1.74 ms | 14.4 ms | 3.53 s | 5.30 s | yes |
| 160 → 128 fresh | 79,415 | 0.930 MiB | 39 ms | 0.86 ms | 9.1 ms | 1.78 s | 2.67 s | yes |
| 160 → 128 saturated | 79,415 | 0.921 MiB | 37 ms | 1.19 ms | 9.4 ms | 2.40 s | 3.61 s | yes |
| **128 → 128 fresh (default)** | 64,151 | 0.755 MiB | 35 ms | 0.74 ms | 7.4 ms | **1.54 s** | **2.31 s** | yes |
| **128 → 128 saturated** | 64,151 | 0.748 MiB | 30 ms | 0.99 ms | 7.5 ms | 2.00 s | **2.99 s** | yes, 70% spare |
| CPU smoke `best.js`, 128 → 128 | 64,151 | 794,203 bytes (0.757 MiB) | 31 ms | 0.75 ms | 7.4 ms | 1.54 s | 2.31 s | yes |

The `best.js` row is a 1-warm, 2-full-round CPU run on the platform engine (`OMP_NUM_THREADS=1 python3 -m tank.v8.train --full --star-warmup 1 --rounds 2 --eval-every 0 --device cpu`). It ships `net_05` (weights `95e4ba178535d3ff…`, file sha256 `fb12d18910f3…`), and its parity was 0 on the features and 2.8e-16 on the forward pass. torch's CPU thread count changes the PPO sums, so without `OMP_NUM_THREADS=1` the same command gives other weights (794,269 bytes, 2.34 s with load, on 4 threads).

Headroom for a full 1200-tick match, at the default trunk:

- **Whole match.** At the 600-call ceiling a fresh net projects 2.31 s of the 10 s with load. Any trained weights project at most 2.99 s, so 70% of the budget is spare. At the most calls any traced seat got (578), the worst case is 2.9 s.
- **Per call.** A call costs about 0.74 ms here, 2.4 ms on the platform at ×3.2, and 3.6 ms with load.
- **Single-call and init limits.** The slowest call is the first one, which builds the layers: 7.4 ms here, 36 ms with ×4.8, against 200 ms. Init is 35 ms, 168 ms with ×4.8, against 2 s.

Node on the default trunk is about 0.47 ms a call, and `--jitless` about 1.1 ms. Trained trunks are sparser than fresh ones: the tip turns on 41.7 of 256 fc1 units and 17.3 of 256 fc2 units a call, against about half for a fresh net. So a trained 128 → 128 should land at or under its fresh 2.31 s. 256 → 256 also fits on the new runtime, but only with 18% to spare in the worst case.

### The runtime

The runtime is what makes any 256-wide trunk fit, and it is unchanged by the trunk cut. The v8.2 and v8.3 forward pass called `finiteNum` on every weight and every input inside the multiply loop, on plain JS arrays parsed from long decimal text. The v8.4 runtime (`js_policy.js`) builds `Float64Array` layers once, on the first call, and checks shapes and finiteness there. Then `linear` collects the nonzero entries of its input once and multiplies only those columns. On the recorded calls the input has 76.3 of 348 nonzero on average, at most 102: one-hot tiles, empty slots, zeroed effects. After ReLU about half a fresh layer is zero, and more of a trained one. Only the sums are checked (`s - s !== 0` catches NaN and ±Infinity). Each skipped term is `w × 0 = 0` with a finite `w`, so the sums and the actions are the dense ones.

Measured when the runtime landed, the tip's own weights cost 21.6 ms a call on the v8.2 runtime, 5.1 ms on the v8.4 runtime without zero skipping, and 1.09 ms with it. Re-exported, they reproduce all 313 actions the platform recorded (171 and 142). Fresh and saturated nets pick identical actions with and without the skipping on every recorded call (`BudgetTests`). The weights are written as the shortest decimal that rounds back to the same float32 (`float32_decimal` in `export_js.py`), which nearly halves the file.

### Parity and init, unchanged in kind

- **Parity gate.** JS `encodeObs` matches `encode_obs` within 1e-9, and JS `forwardNet` matches a float64 PyTorch forward within 1e-5, including the loadout head. `PARITY FAIL` still exits non-zero.
  - The gate now renders one module per engine and checks each engine's observations in its own module, since `--engine v8.2` encodes skill times by 30.
  - JS `legalMasks` is checked against Python `masks` on both engines.
  - The compact weights are exact: every printed value parses back to the same float32 (`RuntimeTests`).
  - The fire guard has its own parity test.
  - `hidden` is stored as `[h1, h2]`, or as one number for a square trunk, as v8.3 wrote it.
- **Bad weights.** A NaN or infinite weight still loads, and `act` returns `wait`. A layer whose shape does not match returns `wait`.
- **Init.** The init is the same Gaussian rule: He normal in the trunk (`sqrt(2/348)` on fc1, `sqrt(2/128)` on fc2), `N(0, 0.01²)` heads, zero biases. See [Weight initialization](#weight-initialization).

`python3 -m tank.v8.budget --module path/to/best.js` measures any export, including the live tip, and exits 1 if any limit fails.

## Visual inspector

`tank/v8/viewer/index.html` draws a match the way AGX Cool shows one:

- **Board.** Sand floor, black-grey steel, red-brown brick that shows its hits left, mound, grass, and water.
- **Tanks.** Seat-colored, with hull, turret, hp, and shield.
- **Shells.** Heading, bounce count, and pierce, with trails.
- **Other pieces.** Bombs with their fuse, stars, ammo, and repair.
- **Event marks.** Ricochets (✦), clashes (✕), and hits (◯).

Each pane has the tick's event log under the board. Two traces play side by side on one clock.

From the repo root:

```bash
python3 -m http.server -d tank/v8/viewer 8000
# open http://localhost:8000/
```

The dropdown lists `tank/v8/viewer/data/index.json`. The committed entries are the two TEST matches of 2026-10-16 as AGX Cool replays, each paired with its simulator shadow, and one simulator match. Pick a pair to see the platform on the left and the simulator on the right.

To add more:

```bash
python3 -m tank.v8.viewer_export pair docs/tank/traces/<...>_replay.json      # replay + shadow, side by side
python3 -m tank.v8.viewer_export replay docs/tank/traces/<...>_replay.json    # the platform replay only
python3 -m tank.v8.viewer_export shadow docs/tank/traces/<...>_replay.json    # the simulator shadow only (--free: no resync)
python3 -m tank.v8.viewer_export sim --seed 7 --policy v6,v5,hunter,edge      # a simulator match; a seat can be a best.js path, random, or wait
```

Each command writes `tank/v8/viewer/data/<name>.json.gz` and adds it to `index.json`. `replay` and `pair` read `.json` or `.json.gz`, so the 30 gzipped jobs under `docs/tank/traces/platform/` work as they are. "Open files…", or dropping files on the page, also works: one or two viewer files, or an agx.cool `replay.json`, which the page converts itself. Opening `index.html` from disk without the server hides the dropdown, but opening and dropping files still work.

**The shadow.** Our seat runs the commands its `training.jsonl` recorded. The rivals, their shots and bombs, and the pickups are fed from the replay, and drawn with a dashed hull. Everything else is simulated: our tank, every shell, and every block. Each frame lists what differs from the platform's frame of the same tick. The timeline marks those ticks red, and the simulator is put back on the platform state after each one. On both TEST matches the shadow differs on 0 of 1,200 and 0 of 1,100 frames. Every one of its 379 and 361 calls lands on the platform's tick, with the platform's shell and bomb ids and the same events every tick.

**Keys.**

| Key | Action |
| --- | --- |
| Space | play or pause |
| ← / → | step one tick (Shift: ten) |
| Home / End | first or last tick |
| N / P | next or previous mark: a difference, else a clash, hit, or kill |
| `[` / `]` | slower or faster, 5 to 160 ticks a second |
| T | shell trails on or off |

You can also click the timeline, or type a tick into the box and press Enter.

To see a self-hit, pick `58ceb87b: AGX Cool | simulator shadow` (the 10:25 match) and go to tick 617: the tip's diagonal shot bounces off steel and comes back into its own hull, on the platform and in the shadow alike.

## Checks

```bash
python3 -m unittest tank.v8.tests.test_v8                    # all v8 tests; one prints an expected "PARITY FAIL" line
python3 -m tank.v8.platform_check docs/tank/traces           # platform engine vs 32 replays and 28 training files
python3 -m tank.v8.replay_check docs/tank/traces             # shell flight vs 32 replays
python3 -m tank.v8.budget --module tank/v8/exports/best.js   # seat CPU budget of an export
```


## What v8.3 changes, and why

| Piece | v8.2 (`--reward default`) | v8.3 (`--reward rank`) | Why |
| --- | --- | --- | --- |
| Death | taken-out curve, −50 at `t = 0` down to 0 at `T` | `−(2 + ρ × ticks_out / 50)`: the life plus the farming forfeited | A mid-match death cost about 18 stars. On the platform, winners die as often as losers. |
| Being taken out | same curve as any other death | `ticks_out` is every tick left in the match | An early elimination forfeits every star the seat could still farm. This is the time element Jacky asked for. |
| Place | `+50 / 0 / −40 / −60` on (score, kills, stars, lives, deaths) | `+9 / +3 / −3 / −9` on the official standings, ties shared | One step is 3 stars, under the typical platform point gap. It is zero-sum. |
| Eliminated seat's discount | the place is shrunk by `γ^(T − t_elim)` | the clock stops at elimination | v8.2 made a bad place hurt less the earlier the seat was out. |
| Warm breadcrumb | paid per survived window, so each respawn paid the walk again | a potential; a dead seat counts at its spawn | A death refunded the walk. |
| Star denied | −0.25 per rival star | −0.25 / stars_per_wave per rival star | A 5-site warm wave charged 5× the full-phase cost. |
| Stars in the simulator | a wave every 50 ticks whether or not a star is live; up to 5 stacked, spawning under parked tanks; picked up while moving | one live star, on a free site only, picked up while stationary | Platform traces never show more than 1 live star. |
| Standings | score, kills, stars, lives, deaths | score, lives, alive hp, damage dealt, elimination tick | That is the platform's order. |
| Warm to full | one switch at round 51: star +8 → +2, wave 5 → 1, center off, bombs on, teachers mixed | a 200-round linear bridge | v8.2's mean net return fell from −20 to −123 at the switch, with 3.5 own-bomb suicides a match. |
| Forfeit rate ρ | none | 1.0 through warm and the bridge, then an EMA of the league's points per live window, clamped to [0.5, 2] | The price of time out of play follows what a live seat actually earns. |
| Critic value scale | return / 50 | return / 10 | Rank returns are about a fifth of v8.2's. At /50 the critic's explained variance stayed between −0.3 and −1.05 for 300 rounds. |
| Log | per-net means | every seat, every term, every round | So Jacky can read the reward a round actually paid. |

Each row is explained below. The evidence is the 157 platform matches in the overnight traces and a 300-round A/B of both rewards on this branch.

## Rules review: what decides the place

The rules below are from the platform's tank page (agx.cool/docs/tank, "Objectives and placing"):

- Score is `3 × kills + 2 × stars + 2 × remaining lives`. A seat starts at 6 (three lives).
- The center is checked every 50 ticks. A star spawns only if no star is on the field.
- A destroyed tank respawns at its spawn after 30 ticks and is invulnerable for 20. A seat with no lives left is eliminated.
- Movement is 3 ticks per cell (2 while boosting).
- The match ends when one seat is left or at tick 1200.
- Seats are ranked by score, then remaining lives, HP, total damage dealt, and elimination time. Complete ties share a place.

The platform data is on branch `cursor/overnight-2026-10-15-traces-5911` (commit `58f5003`):

- `docs/tank/OVERNIGHT_2026-10-15.md` is the summary.
- `docs/tank/traces/2026-10-15_overnight_jobs.jsonl` is the job list.
- `docs/tank/traces/2026-10-15_overnight_*_training.jsonl` holds the per-tick observations of 157 matches.

Across all 157 matches, live stars per observation were 0 on 19028 observations and 1 on 10379. The platform never had two live stars.

Our seat by final place, over all 157 matches:

| Place | Matches | Points | Stars | Kills | Lives left | Deaths |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 54 | 31.50 | 9.59 | 3.35 | 1.13 | 1.87 |
| 2 | 27 | 18.59 | 5.52 | 1.70 | 1.22 | 1.78 |
| 3 | 33 | 14.30 | 3.85 | 1.52 | 1.03 | 1.97 |
| 4 | 43 | 8.28 | 2.02 | 0.70 | 1.07 | 1.93 |

All four seats, in the 20 matches observed to tick 1190 or later:

| Place | Points | Lives left | Points from stars and kills |
| --- | ---: | ---: | ---: |
| 1 | 33.45 | 1.55 | 30.35 |
| 2 | 17.60 | 1.05 | 15.50 |
| 3 | 9.60 | 0.80 | 8.00 |
| 4 | 6.05 | 1.35 | 3.35 |

What that says:

1. **Stars and kills decide the place.** First place took 4.75× the stars and 4.8× the kills of fourth. Deaths are flat across places (1.78–1.97), and so are lives left (1.03–1.22). A life is worth 2 points, the same as a star, but places are not separated by lives.
2. **Place follows points.** In 20 of 20 full-view matches the place order is the points order. Only 3 had any point tie, so the tiebreaks rarely matter.
3. **A live seat earns points at a rate.** First place earns 30.35 / 24 = 1.26 points of stars and kills per 50-tick window. The mean seat earns 57.2 / 96 = 0.60.
4. **A seat out of play earns nothing.** A seat taken out at tick `t` gives up `(1200 − t) / 50` windows of that rate. This is Jacky's observation: a seat can lead the scoreboard when it is eliminated and still finish last, because the others keep farming.
5. **Adjacent places are 15.85, 8.0, and 3.55 points apart** (1st to 2nd, 2nd to 3rd, 3rd to 4th).

### How the v8.2 reward lines up with that

| v8.2 term | Value | Against the rank | Verdict |
| --- | --- | --- | --- |
| Dense star, kill | +2, +3 | Exactly the official points. | Aligned, but swamped (see scale below). |
| Dense hp_lost | −0.5 per hull hp | Not in the score. HP is the third tiebreak, and lost hp is the step before a death. | Small and harmless. Kept. |
| Taken-out | −50 at `t = 0`, −36.55 at `t = 600`, −22.75 at `t = 900`, 0 at `T` | A death officially costs 2 points plus the time out of play. A mid-match respawn is out for about 78 ticks (30 respawn + 16 cells × 3 ticks back to the center), about 1.6 windows. | **Conflicts.** A mid-match death costs 18 stars. The platform's winners die 1.87 times a match. The curve also makes a final death near `T` almost free (−0.10 at `T − 1`), though it still costs the life's 2 points. |
| Place | `+50 / 0 / −40 / −60`, tie-shared | One step is 20–50 points, 10–25 stars. The platform's gaps are 3.5–16 points. | **Conflicts.** Place outweighs the stars and kills that earn it. The tiebreak key is not the platform's. Deaths are counted twice: once in taken-out and again through the lives in the score. |
| Discount on an eliminated seat | the open transition decays `γ^(T − t)` to match end | An earlier elimination should hurt more. | **Inverted.** The place lands at weight 0.30 for a seat out at `t = 0`, 0.41 at `t = 300`, 0.55 at `t = 600`, and 0.74 at `t = 900`. |
| Idle | −0.5 per idle window, at most −12 | Right sign. | Too weak next to taken-out. Twenty-four idle windows cost less than one death, so idling beats any risk. |
| Star denied | −0.25 per rival star | Right sign in full rounds. | Warm waves fill 5 sites, so the same miss cost up to 5× as much per wave. |
| Warm star | +8 | Above the official +2 on purpose. | Fine for warm, but v8.2 drops it to +2 in one round. |
| Warm breadcrumb | +0.5 per cell toward `(10, 10)` in a survived window | It should pay the walk in once. | **Exploitable.** A death resets the mark, so after each respawn the same walk pays +8 again. Only taken-out stopped the loop. |

**Scale mismatch between warm and full.** Baseline run on `952d907` (seed 20261015, 50 warm + 60 full rounds, `python3 -m tank.v8.train --full --rounds 60 --reward default`):

- Warm rounds: the mean net return is +3.8 to +20 of dense and −20 in total. There were 538 kills and deaths and 0 suicides over 50 rounds.
- Full rounds 50–60: taken-out is −49.5 to −73.6, place −26 to −37.5, dense −0.9 to −2.3, and the total −85 to −118. There are 1–3 own-bomb suicides per match.
- The A/B below shows the same switch. The mean net return goes from −20.4 on warm rounds to −122.8 on full rounds 1–100. Own-bomb suicides go from 0 to 3.5 a match on full rounds 1–25.
- The critic is fit on warm returns. At round 51 it suddenly sees returns 6× larger and of a different composition, so its advantages there are mostly error.

**Advantage normalisation.** Each net's advantages are normalized over its one match per round. That makes the reward's absolute scale irrelevant, but its composition is what the policy follows. Under v8.2, a match's return varies mostly with the death count and the place, which spread by tens of points. A star (+2) is a few percent of that spread. After normalisation, a star's advantage is noise, and what is left is "do not die". The cheapest way not to die is not to move. That is the passive, non-farming net seen at round 100. Bombs make it worse. They were masked for 50 rounds, so at round 51 a near-uniform util head bombs itself, each suicide costs about −40, and the gradient learns to do nothing.

**Hacks checked:**

- **Star farming against kills.** Both rewards pay +2 a star and +3 a kill, the official values, and a kill also costs the victim. There is no exploit. The ratio is the game's.
- **Idling.** Under v8.2 this is the dominant strategy, for the reason above. Under rank, 24 idle windows (−12) cost more than two mid-match deaths (−7.12). A seat that farms at even the mean platform rate (0.6 a window, 14 points a match) beats a seat that hides.
- **Suicide and bomb.** v8.2 made a late final death almost free (−4.6 at `t = 1150`). Rank makes a suicide cost its life (2) plus the respawn trip or the rest of the match. A late bomb that takes a rival with it pays +3 − 2 − ε, the same as the official points.
- **Breadcrumb.** Fixed with a potential (below).
- **Place parking.** A four-way tie of idle seats at 6 shares `+9 + 3 − 3 − 9 = 0`. Nobody is paid for a camp, and each still pays its idle windows.

## The rank reward

`--reward rank` is the training default. Every term is per seat, in official points. `W = 50`. `T` is the scheduled match length (1200, or 100 in smoke). `ρ` is the [forfeit rate](#forfeit-rate).

| Term | When | Value |
| --- | --- | --- |
| Stars | each window close | `+2 × Δstars` (+8 on warm rounds, 8 → 2 across the bridge) |
| Kills | each window close | `+3 × Δkills` |
| hp_lost | each window close | `−0.5 × hull hp lost` (shield absorbs excluded) |
| Taken out | each death at tick `t` | `−(2 + ρ × ticks_out / 50)`. `ticks_out = min(78, T − t)` while lives are left, and `T − t` for the final death |
| Place | match end | `+9 / +3 / −3 / −9` on official points, seats tied on points share the mean (v8.5, `--place-key points`). v8.4: on the official standings, full ties shared |
| Idle | each idle window | `−0.5` (`--idle-penalty`), the same idle test as v8.2 |
| Star denied | each window close | `−0.25 / stars_per_wave` per star a rival picked up while this seat had lives (`--star-denied`) |
| Center (the breadcrumb) | each tick the distance changes, every phase | `coef × (d_before − d_after)`, `d` the walking cells to the nearest live star, else star site, a dead seat counted at its spawn. Coef 0.5 warm, 0.5 → 0.1 over the bridge, then 0.1 (v8.5, `--breadcrumb star`). v8.4: each window close, warm and bridge only, Manhattan distance to `(10, 10)` |

The log prints these as the `taken_out` term (the forfeit) and `dense` (stars + kills + hp_lost + center), so the v8.2 term names still line up.

### Death: the time element

A death costs the life on the scoreboard (2) and the points a live seat would have earned while this one is out of play. A death with lives left is out for the respawn trip. That is 30 ticks dead plus 16 cells × 3 ticks to walk from a corner spawn back to the center star, 78 ticks in all, capped at the ticks left. The final death is out for every tick left. At `ρ = 1`:

| Death | Rank | v8.2 taken-out |
| --- | ---: | ---: |
| With lives left, any time before `T − 78` | −3.56 | −36.55 at `t = 600` |
| Final, `t = 0` | −26.00 | −50.00 |
| Final, `t = 300` | −20.00 | −44.92 |
| Final, `t = 600` | −14.00 | −36.55 |
| Final, `t = 900` | −8.00 | −22.75 |
| Final, `t = 1150` | −3.00 | −4.62 |
| Final, `t = 1200` | −2.00 | 0 |

A mid-match death is now 1.8 stars, not 18. Being taken out at `t = 300` is 10 stars, the farming the seat can no longer do. A seat that loses all three lives with the last at `t = 300` pays −27.12 (two mid deaths and the final one). A first-place seat farms about 22.7 points in those 900 ticks (18 windows at 1.26). The later the elimination, the cheaper it is, because less of the match is forfeited. v8.2's curve depended only on the tick, so a first death and a final death at the same tick cost the same.

`ρ = 1.0` sits between the platform's mean seat (0.60 points a window) and its winner (1.26). It is the earning rate of a seat that plays for first. At `ρ = 0.5` the final death at `t = 300` is −11 and a mid death −2.78. At `ρ = 2` they are −38 and −5.12.

### Place

`+9 / +3 / −3 / −9` is linear, like the platform's per-match rating, and zero-sum, so it does not shift every return negative. One step is 6 points: 3 stars or 2 kills. The platform's adjacent gaps are 15.85, 8.0, and 3.55 points. A step under the typical gap pays the rank without outweighing the points that earn it.

v8.5 ranks the reward on points alone, and seats tied on points share the mean of the places they cover (see [Place on points](#place-on-points-ties-shared)). v8.3 and v8.4 ranked it on the official key `(points, lives, alive hp, damage dealt, elimination tick)`, where a seat that is never eliminated sorts after every elimination tick and only full ties share. The printed `P` and the held league keep that official key under every cut.

### The clock stops at elimination

PPO here sums `γ^k × r` over the ticks between two decisions (γ = 0.999 per tick). An eliminated seat makes no more decisions, so its last transition stays open until the match ends and keeps discounting. Under v8.2 the place paid at `T` reached a seat eliminated at `t = 300` at weight `0.999^900 = 0.41`. That is backwards: the earlier the elimination, the less the bad place hurt. In rank mode the open transition stops discounting once the seat has no lives (`stops_clock`), so the place lands at full weight. The forfeit itself is paid at the death tick.

### Warm breadcrumb as a potential

v8.1's center breadcrumb pays the walk inward, which matters because a corner's 5×5 view does not show the center. Rank mode makes it a potential: each window pays `coef × (d_start − d_end)`, and a dead seat stands at its spawn distance (16). A death therefore returns the walk, and a match sums to `coef × (16 − final distance)` however often the seat dies. At the warm coefficient 0.5 the most a match can pay is +8, one warm star. In v8.4 the bridge takes the coefficient to 0.

v8.5 keeps the potential and the dead-at-spawn rule. It changes the distance to the walking path to the nearest live star, pays it per tick, and keeps it at 0.1 after the bridge (see [The star-path breadcrumb](#the-star-path-breadcrumb)).

### Star denied per wave

Warm waves fill 5 sites, so rivals pick up to 5 stars per wave. A flat −0.25 per rival star charged a warm seat up to five times the full-phase price for the same missed wave. Rank mode charges `0.25 / stars_per_wave`: 0.05 a star on 5-site warm waves, 0.25 on the 1-star full game. A wave's worth of rival stars costs the same −0.25 in every phase.

### Platform rules in the simulator

Rank mode plays the platform's rules, so the stars the reward pays are the stars the game has:

- **One live star.** A star spawns at the 50-tick check only when fewer than `stars_per_wave` are live: 1 in the full game, up to 5 on warm rounds. It spawns only on a free site, one with no live tank, bomb, or pickup on it. v8.2 spawned a star every 50 ticks on any site without a pickup, so stars stacked up to 5 and appeared under tanks parked on the sites. That is how v5 farmed 19–23 stars a match in the PR #40 training run, against 9.59 for platform winners.
- **Stationary pickup.** A tank picks up only when it is not moving. A slide through a star does not take it.
- **Official standings,** as in [Place](#place). `damage dealt` counts every hit on a rival, shield absorbs included. The platform only says "total damage dealt".
- **Platform engine and shells (v8.4).** The executor, cadence, vision, hits, skills, bombs, kills, spawns, and schema of [Simulator parity](#simulator-parity-the-platform-engine), the shells of [Shell rules](#shell-rules-platform-traces-and-the-simulator), and the recorded maps. `--shell-rules v8.2` turns all of this off (it selects `--engine v8.2` and `--map arena`) and leaves the rest of rank mode alone.

`--reward default`, `locked`, `place_only`, and `place_jacky` keep the v8.2 engine, shells, and generated maps unless `--shell-rules platform` is passed.

## Warm to full: the bridge

v8.2 switched five things at once at round 51: the star term (+8 → +2), the wave (5 → 1), the breadcrumb (on → off), net bombs (off → on), and the seating (teacher table → mixed). v8.3 anneals all five across the first `--bridge` full rounds (200 by default with `--reward rank` and a curriculum, 0 otherwise). v8.6 anneals the first four and keeps skill tables for the seating. `--league v85` still anneals the seating. Full round `r` is `p = (r − 1) / B` of the way to the full game:

| Full round | p | Star coef | Stars per wave | Center coef, v8.6 and v8.5 | Center coef, v8.4 | Net bomb | Seating, v8.6 | Seating, v8.5 |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- | --- |
| 1 | 0 | 8 | 5 | 0.5 | 0.5 | off | skill tables | teacher table |
| 51 | 0.25 | 6.5 | 4 | 0.4 | 0.375 | legal on 25% of net seats | skill tables | mixed on 25% of rounds |
| 101 | 0.5 | 5 | 3 | 0.3 | 0.25 | 50% | skill tables | 50% |
| 151 | 0.75 | 3.5 | 2 | 0.2 | 0.125 | 75% | skill tables | 75% |
| 201 and on | 1 | 2 | 1 | 0.1 | 0 | on | skill tables | mixed |

The center coefficient is `0.5 × (1 − p) + f × p`, with `f` the `--breadcrumb-full` value: 0.1 under v8.6 and v8.5, 0 under v8.4. v8.6 records `mix = p` and does not use it. v8.5 draws the mixed seating with probability `p`.

- Full round 1 is exactly the warm round-50 game, and round `B + 1` is exactly the full game.
- The wave is `5 − 4p` rounded half up, stepping to 4, 3, 2, and 1 at full rounds 27, 77, 127, and 177.
- Bombs come in per net seat per match with probability `p`. A net learns the bomb on some of its matches while its other matches still pay stars.
- Under v8.5 a round is mixed with probability `p`. Under v8.6 every round is skill tables.
- The learning rate and entropy schedules do not change; the cosine still spans all 10000.
- Bridge rounds are held-checked like any full round. The held league always plays the full game.
- `--bridge 0` switches at round 51 the way v8.2 did.

## Forfeit rate

`ρ` is the points a live seat earns per 50-tick window. It starts at `--forfeit-rate` (1.0) and stays fixed through the curriculum and the bridge. Warm waves inflate the league's star rate, and pricing deaths with curriculum stars would make them too expensive. After the bridge, each full round updates it:

```text
measured = 50 × Σ (2 × stars + 3 × kills) / Σ live ticks     over all 12 seats this round
ρ ← clamp(ρ + 0.05 × (measured − ρ), 0.5, 2.0)
```

`--forfeit-ema` is the 0.05. Its half-life is about 14 rounds. As the league gets better at farming, a tick out of play is worth more, and the price of a death follows it. The floor 0.5 sits near the platform's mean seat (0.60), so a league that stops farming does not make deaths free. The ceiling 2.0 keeps a farm-heavy table from making one death worth a whole place. The value used each round is on the round's start line, and the measured rate and the next value are printed after the round.

The floor binds early. In the A/B below (rank, value scale 10), the league measured 0.67 points per live window during the bridge and 0.47 over the 200 rounds after it, because the eight young nets farm almost nothing. ρ reached the floor 43 rounds after the bridge and averaged 0.54 over the 200 rounds after it. At 0.5 a mid-match death costs −2.78 and an elimination at `t = 300` costs −11. That elimination still costs four times a mid-match death (5.6 times at ρ = 1). The gap comes from `ticks_out`, which ρ only scales. ρ rises when the league farms more. Holding ρ at 1.0 (`--forfeit-ema 0`) made the nets more cautious and also more passive, so the EMA stays the default (see the A/B).

## Critic value scale

PPO fits the critic to `return / --value-scale`. The value head starts at std 0.01, so its untrained output varies by about 0.04 across states (see [Weight initialization](#weight-initialization)). v8.2 returns run from about −20 to −150, so at `/50` the targets are of order 1 and that starting noise is small. Rank returns are about a fifth as large (net means of −8 to −22 a match on full rounds, against −98 to −123 under v8.2). At `/50` the targets shrink to about 0.2–0.4. The critic's starting noise is then a large share of the target spread. The value loss, which is an MSE on those targets, is about eight times smaller, so the critic learns more slowly against the normalized policy loss.

The 300-round A/B shows it. On warm round 1, rank at `/50` had a critic explained variance of −0.61. The rollouts of that round are identical at `/10`, and there it is −0.02; v8.2 at `/50` is also −0.02 on its own round 1. Rank at `/50` then stayed between −0.3 and −1.05 for the whole run. A negative explained variance means the critic adds noise to every advantage. At `/10` the critic averages −0.14 over the bridge, −0.04 over the next 100 rounds, and +0.09 to +0.13 over full rounds 201–300, and the nets play better (A/B below). `--reward rank` therefore defaults to `--value-scale 10`, which puts its targets in the same range as v8.2's at 50. The critic does not take over the trunk the way Review 1 found at raw returns. On round 1 the mean gradient norm is 2.8 at `/10`, against 1.0 for rank at `/50` and 2.0 for v8.2 at `/50`. The v8.2 modes keep 50. The init itself is unchanged.

## A/B: 300 full rounds on each reward

There were four runs: CPU, seed 20261015, 50 warm rounds then `--rounds 300`, held check every 20 rounds, and `OMP_NUM_THREADS=2` so two could share the sandbox. The rank arms use `--bridge 100`, which leaves 200 rounds of the full game. There is one seed per arm, so a few points either way is noise.

```bash
# v8.2, on 952d907. The v8.3 branch with --reward default (v8.4: add --hidden 256) plays the same rounds bit for bit:
# 2 warm + 2 full rounds give identical boards, rewards, PPO lines, and weight hash 9d16465f52da104e.
python3 -m tank.v8.train --full --rounds 300 --device cpu --sample-every 100 --out /tmp/ab/base
python3 -m tank.v8.train --full --rounds 300 --bridge 100 --value-scale 50 --device cpu --sample-every 100 --out /tmp/ab/rank
python3 -m tank.v8.train --full --rounds 300 --bridge 100 --device cpu --sample-every 100 --out /tmp/ab/rank_vs10
python3 -m tank.v8.train --full --rounds 300 --bridge 100 --forfeit-ema 0 --device cpu --sample-every 100 --out /tmp/ab/rank_vs10_rho1
```

Nets 0–7, mean per net per match, from the boards and `reward-terms` lines of each log. "Eliminated" is the share of net seats with no lives left at the end. Suicides are own-bomb deaths per match, all seats. EV is the critic's explained variance.

| Arm | Full rounds | Score | Kills | Stars | Deaths | Eliminated | Suicides | Idle windows | EV | Return |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| v8.2 | 1–100 | 3.38 | 0.53 | 0.24 | 2.35 | 57.8% | 2.82 | 10.6 | +0.33 | −122.8 |
| v8.2 | 101–200 | 4.38 | 0.55 | 0.22 | 1.85 | 42.8% | 1.32 | 11.7 | +0.17 | −105.6 |
| v8.2 | 201–300 | 5.23 | 0.80 | 0.12 | 1.69 | 36.0% | 0.28 | 11.8 | +0.06 | −97.8 |
| rank, `/50` | 1–100 (bridge) | 5.26 | 0.47 | 0.69 | 1.76 | 41.2% | 2.11 | 9.4 | −0.73 | −12.2 |
| rank, `/50` | 101–200 | 2.68 | 0.43 | 0.06 | 2.36 | 64.4% | 2.88 | 10.6 | −0.83 | −22.4 |
| rank, `/50` | 201–300 | 3.98 | 0.55 | 0.06 | 1.90 | 45.8% | 1.61 | 11.7 | −0.41 | −18.8 |
| **rank, `/10`** | 1–100 (bridge) | 6.53 | 0.65 | 1.01 | 1.73 | 34.9% | 1.46 | 8.3 | −0.14 | −8.1 |
| **rank, `/10`** | 101–200 | 4.38 | 0.67 | 0.10 | 1.91 | 41.5% | 0.87 | 10.7 | −0.04 | −18.5 |
| **rank, `/10`** | 201–300 | 4.79 | 0.90 | 0.08 | 2.03 | 50.5% | 1.06 | 9.5 | +0.09 | −17.5 |
| rank, `/10`, ρ = 1 | 101–200 | 4.14 | 0.52 | 0.08 | 1.78 | 37.4% | 0.90 | 11.4 | −0.01 | −20.9 |
| rank, `/10`, ρ = 1 | 201–300 | 4.41 | 0.39 | 0.03 | 1.42 | 27.4% | 0.73 | 13.6 | +0.13 | −19.7 |

Warm rounds 1–50 are the same game in every arm: nets at 8.3–8.7 points, 0.5 kills, and 1 star a match, with no suicides (bombs are masked).

What it shows:

1. **The cliff is gone.** Under v8.2 the mean net return goes from −20.4 on warm rounds to −122.8 on full rounds 1–100, and own-bomb suicides go from 0 to 3.5 a match on full rounds 1–25. Under rank `/10` it goes +3.6, then −8.1 over the bridge, then −18.5. Suicides rise to 1.8–1.9 a match while bombs phase in (full rounds 26–75) and settle near 1 once they are fully on.
2. **At the same experience of the full game, rank `/10` is ahead.** v8.2's first 100 full-game rounds are full rounds 1–100. A rank arm's are 101–200, after the bridge. There, rank `/10` scores 4.38 against 3.38, kills 0.67 against 0.53, is eliminated 41.5% against 57.8%, and has 0.87 suicides against 2.82. Over the next 100 it scores 4.79 against 4.38 and kills 0.90 against 0.55.
3. **At the same round number, v8.2 is slightly ahead on score** (5.23 against 4.79 over 201–300) and well ahead on suicides (0.28 against 1.06). By then v8.2 has had twice as many full-game rounds. This short run's cosine also spans only 300 rounds, so the rank arms play the full game at a lower learning rate (`7.7e-4` down to `1e-4`) than v8.2 did over its first 200 (`1e-3` down to `3.3e-4`). In the 10000-round run the bridge is 2% of the budget.
4. **Value scale 50 was the problem in the first rank cut.** Same reward, same seed: `/50` falls to 2.68 points and 64% eliminated after the bridge, with a critic at −0.83. `/10` holds 4.38 and 41.5%. See [Critic value scale](#critic-value-scale).
5. **Holding ρ at 1.0** cut deaths (1.42 against 2.03) and eliminations (27% against 50%) over rounds 201–300. It also cut kills (0.39 against 0.90), raised idle windows (13.6 against 9.5), and lowered score (4.41 against 4.79). That is the passive net Jacky is trying to train out, so the EMA stays the default. `--forfeit-ema 0` is there if a long run shows nets throwing lives away.
6. **Nets still do not take the full-game star from v5 and v6.** In every arm the nets take 0.03–0.24 stars a match in the full game, while the teachers take 7.3–8.9. The bridge's first 25 rounds under rank `/10` had nets at 1.8 stars a match on 5-site waves, and that fades as the wave drops to one. Under rank the reward pays a star at its official value, a third of a place step and more than half a mid-match death. Under v8.2 a star was an eighteenth of one mid-match death. Contesting a single star against a farmer is what the 10000 rounds are for. 300 rounds do not show it.

The held tips (6 matches a check) are too noisy to rank the arms, and the rank arms' held places use the official standings while v8.2's use its own key. For the record:

| Arm | Tip net, round | H | Place | Score | Kills |
| --- | --- | ---: | ---: | ---: | ---: |
| v8.2 | 5, 160 | 0.233 | 1.00 | 10.3 | 1.67 |
| rank `/50` | 4, 20 | 0.067 | 0.67 | 6.0 | 2.00 |
| rank `/10` | 4, 60 | 0.367 | 1.33 | 12.3 | 2.33 |
| rank `/10`, ρ = 1 | 4, 280 | 0.167 | 1.33 | 14.3 | 3.00 |

Every arm's export passed parity (forward error under 3e-15). Each `best.js` is 3,515,976 to 3,517,681 bytes (3.35 MiB), under the 4 MiB cap. Every rank arm logs 13 `seat-reward` lines on each of its 350 rounds (4550 lines).

## Why v8.2: the PR #40 run

This is the v8.2 history. v8.3 keeps the curriculum, the seating, and the held score it introduced. The live PR #40 run is the same league and the same reward as the measurements below. Two failures in that run are why v8.2 exists.

**Farmers vacuum the stars, and the nets never learn to take them.** Frozen v5 is a star-farm and v6 is the same loop with low-hp discipline. In the CUDA run that PR #40 is built on, v5 finished matches at 19–23 stars. Twenty stars is 40 official points. A kill-taking net in that same log (net 3, cloak, 4–6 kills) scores 12–18 from kills. The dense term pays the picker +2 and, under the PR #40 reward, charges every other living seat −0.25. At a table where v5 farms 20 stars, each other seat pays about −5 and the +2 never fires for them. The first 10 full-length rounds on this reward (seed 20261015, untrained nets) already show the credit missing: mean dense −2.6, star-denied −2.7 to −3.1, idle −6.5, about 12.6 idle windows out of 24. Round 10 of that log is `dense=-2.25 star_denied=-3.10 idle=-6.30 idle_windows=12.6`. The nets are paying for stars they do not pick up, and they are standing still. A short exposure to v5/v6 plus `+2` per star does not teach the star signal. That is why the opening rounds are a star curriculum, and why seats 8 and 9 are no longer two more free nets sitting in that same vacuum. The warm-50 revise lengthens that curriculum from 20 rounds to 50. Twenty rounds was too short for the walk into the center to stick.

**Place-only selection shipped a passive net.** The same CUDA run ended `rounds_ran=105 stop=patience best_round=55`. The held key was mean place, then mean score only as a tiebreak, so any place gap beat any number of kills. The round-55 checkpoint that won had no kill-taking. The kill-taking nets were not kept. v8.2 still has no early stop, and it stops treating place as a lexicographic key.

## Star curriculum, bridge, then the full game

Total play is 50 curriculum rounds plus 10000 full rounds. The 10000 is `--rounds`, and its first 200 are the bridge. The cosine and the entropy anneal span those 10000, not the curriculum.

| Phase | Rounds | League | Stars | Dense star term | Center breadcrumb | Net bombs |
| --- | --- | --- | --- | --- | --- | --- |
| Curriculum | 50 (`--star-warmup`) | Three skill tables. One of each loadout. No teacher (`--farmers 0`). | up to 5 live each wave | +8 | +0.5 per cell closed on the walking path to the nearest live star (v8.4: Manhattan to (10, 10)). Walking back out cancels it. | off for every net |
| Bridge | full rounds 1–200 (`--bridge`) | The same skill tables. Seating does not anneal. | 5 → 1 | +8 → +2 | 0.5 → 0.1 (v8.4: → 0) | legal on a growing share of net seats |
| Full | full rounds 201–10000 | The same skill tables. Still no teacher. | 1 live star | +2 | 0.1 a cell (v8.4: off) | on |

v8.6 warm rounds and full rounds use the same seating. Three copies of each skill are shuffled, table `t` takes copy `t`, and the seats inside the table are shuffled. Edge (12), hunter (13), v5 (14), and v6 (15) are not in those tables. `--farmers 1` replaces one shield net (seat 0, 4, or 8, rotating with the round) with v5 and leaves the other eleven nets. Held-league greedy rounds use the skill tables with `--farmers 0`, so the score is on the same population. The three scripted v5/v6 tables are eval probes only: `[0, 14, 15, 1]`, `[1, 14, 15, 2]`, `[2, 14, 15, 3]`. They are not training tables, and they still enter H.

`--league v85` is the previous seating. Warm rounds put edge, hunter, v5, and v6 (ids 8–11) on one table and nets 0–7 on the other two. Full rounds call `mixed_partition`, which shuffles all 12 seats so the teachers sit with the nets. The bridge draws that mix with probability `p`. Held-league greedy rounds use the same shuffle.

Warm rounds also take the bomb away from trainable nets. Early nets were placing a bomb and dying on it before they learned to walk, close on the center, or pick up a star, so the curriculum was spent on respawns. During `phase == "warm"` the util head's bomb index is illegal for every net. A teacher, if one is seated, keeps the normal bomb rules. Full rounds and the held league do not use this mask.

A wave is still every 50 ticks. During the curriculum each wave tops the field up to five live stars on free sites, so one net cannot take the only star. The +8 is four times the normal +2 and larger than one kill's dense +3, so a star the net actually touches is visible in the return. Under rank it is above a place step (6); under v8.2 it was under one (20). After round 50 the [bridge](#warm-to-full-the-bridge) takes the reward, the wave size, the seating, and the bomb mask to the full-phase rules over 200 rounds. With `--bridge 0` (and on every v8.2 mode) they switch at once, as in v8.2. Curriculum rounds are logged `warm N/50` with `farmers=none seating=skill-tables net_bomb=off`. They are not held-checked and they do not write a top file. `--league v85` still logs `farmers=edge,hunter,v5,v6 seating=teacher-table`. A curriculum checkpoint would be whoever touched stars in the warm-up league, which is not the league that ships.

`--star-warmup 0` skips the curriculum. The 20-round linear learning-rate warmup (`--warmup`, which stays 20) then happens inside the 10000 instead.

### v8.1 lesson: the center breadcrumb

Jacky's v8.1 reading of the same failure: a net can learn that a star pays and still not know where the star is. The tile view in the feature vector is 5×5 (`MAP_RADIUS` 2). A corner spawn at `(2, 2)` does not see cell `(10, 10)`. The pickup slots do list a live star as a relative offset, but that is not a path, and the PR #40 rounds still left the nets idling in the corners while v5 farmed the center. Once a net is near the center, the star is in view and the pickup itself is easy.

The curriculum therefore pays the walk, not only the pickup. On each full 50-tick window the seat survives,

```text
dense += 0.5 × (Manhattan_to_(10,10)_at_window_start − Manhattan_now)
```

`(10, 10)` is the floored map center and the center star site. A corner spawn is 16 Manhattan cells away, so a one-way walk is `0.5 × 16 = +8`, the same as one heavy star. That is under a v8.2 place step (20) and above a rank place step (6), so under rank the walk in is worth more than one place on a warm table. The term is signed. Walking back to the corner subtracts the same amount, so a shuttle does not farm it. Under v8.2 a window with a death in it pays no center term, so a respawn teleport is not charged, and the walk back in pays again. Rank mode charges it: a dead seat counts at its spawn distance, so the breadcrumb is a potential and a match sums to `0.5 × (16 − final distance)` however often the seat dies (see [Warm breadcrumb as a potential](#warm-breadcrumb-as-a-potential)). Chebyshev would have been the wrong distance: from `(2, 2)`, one step east stays at Chebyshev 8, so the first move toward center would have paid nothing. In v8.4 the bridge takes the coefficient from 0.5 to 0, and the full game does not use this term. `--star-warmup-center 0` turns it off and leaves the +8 star and the five sites.

Manhattan was the wrong distance too, which the v8.4 run showed. From 208 of the 256 platform spawns, a Manhattan-greedy walk to (10, 10) reaches a cell where every closer step is a wall. v8.5's `--breadcrumb star` uses the walking distance on the current terrain, toward the nearest live star rather than the center, and keeps 0.1 of it for the whole run (see [The star-path breadcrumb](#the-star-path-breadcrumb)).

## Rounds, schedule, and checkpoints

One full round seats three skill tables, plays the three matches lockstep for up to 1200 ticks, and runs one PPO update per net. A warm round uses the same kind of table. `--league v85` is the old shape: a full round shuffles all 12 seats, and a warm round uses two net tables plus one teacher table.

| Piece | Full run | What it does |
| --- | --- | --- |
| Curriculum | 50 rounds, then the budget | Higher star reward, 5 stars a wave, no net bombs. Skill tables. No teacher. |
| Rounds | exactly `--rounds` (10000) after that | Skill tables. Net bombs legal. No patience stop, no `--min-rounds` floor, no frozen-place stop. |
| Bridge | the first `--bridge` (200) of those rounds | Star coef, wave, breadcrumb, and net bombs move linearly from the curriculum to the full game. Seating stays the skill tables (v8.5 still anneals seating). Held-checked like any full round. |
| Forfeit rate | fixed at 1.0 through the bridge, then one EMA step per full round | Printed on each start line and on the `forfeit-rate` line. |
| Learning rate | curriculum ramps to `1e-3`, then cosine to `1e-4` on full round 10000 | The ramp is the 50 curriculum rounds. |
| Entropy bonus | `0.01` through the curriculum, then linear to `0.001` on full round 10000 | Explore while the stars are easy, quieter policy at the end of the 10k. |
| Held league | every `--eval-every` full rounds (20) | 3 greedy skill tables (v8.5: 3 mixed shuffles) plus 3 scripted v5/v6 tables. |
| Per-net top 3 | every held check | `checkpoints/net_XX/top1.pt`, `top2.pt`, `top3.pt`. That net only. |
| Tip | the best top1 across nets | `checkpoints/tip.json`. `best.js` loads that one file. |
| `checkpoints/last` | every held check, and at the end | Current weights, one file per net. Not the tip. |

The held score, lower better, is

```text
H = mean_place − 0.05 × mean_score − 0.15 × mean_kills
```

`mean_place` is tie-shared (0 is first). A four-way tie is 1.5. Under rank the held league plays the platform rules, so places follow the official standings. `mean_score` is official points `3×kills + 2×stars + 2×lives`. `mean_kills` is the mean kills per held match. Twenty official points equal one place. Each kill also adds 0.15 place on top of the 3 points already inside the score (those 3 points are another 0.15), so one kill is about 0.30 place and six kills are about 1.8 places.

That is enough to overturn the round-55 shape and not enough to overturn a real place-and-score lead:

| Seat | place | score | kills | H |
| --- | ---: | ---: | ---: | ---: |
| Passive, the round-55 shape | 0.83 | 6 | 0 | 0.530 |
| Killer, worse place | 1.33 | 21 | 5 | −0.470 |
| Place and score lead | 0.40 | 22 | 2 | −1.000 |
| Kills only, far back | 1.80 | 15 | 5 | 0.300 |
| Idle, star-avoiding | 1.20 | 6 | 0 | 0.900 |
| Same place, stars taken | 1.20 | 16 | 0 | 0.400 |

The killer beats the passive seat. The place-and-score lead still beats the kill-only seat. At the same place, taking stars beats leaving them, so the score does not reward star-avoidance. A gate that required beating v5 on score was rejected: v5 at 20 stars is about 40 points and 6 kills are 18, so the gate would refuse every kill-taking checkpoint that had not also farmed stars. `vs_teacher_place` is logged on the held line and stored on the checkpoint. It is not a gate.

Each check rewrites that net's own top 3 if the new score is among its best three. A file under `checkpoints/net_03/` is net 3's weights only. There is no `checkpoints/best` directory and no `rNNNN` pack of every net. `tip.json` names the rank-1 file with the lowest H. Ties break by lower place, then higher score, then higher kills, then lower net id, then the earlier round.

The first full check (round 20) always fills top1. Later checks log `since_best=N` when the global tip does not improve. That number never stops the run.

`--patience`, `--min-rounds`, and `--frozen-place-ceiling` were removed. Passing one exits at startup.

`--skip-eval` turns off the held league (nothing is saved as a top file, and the export uses the last weights). `--eval-every 0` turns off only the periodic checks. Smoke is 2 rounds, shorter than 20, so it does not write a top file and exports its last weights.

## The v8.2 reward (`--reward default`)

Training uses [the rank reward](#the-rank-reward). This section is the v8.2 reward, kept as `--reward default` on the v8.2 simulator so a v8.2 run can be reproduced. It never uses the bridge. `--reward default` is the PR #39 reward plus two small shaping terms and tie-shared place. Every term below is the full-phase reward, per seat. `T` is the scheduled match length (1200, or 100 in smoke). The 50 curriculum rounds are the exception: the dense star coefficient is +8 instead of +2, every wave fills all five star sites, and the [center breadcrumb](#v81-lesson-the-center-breadcrumb) is on. Nets cannot place a bomb. Farmers play on the teacher table. Idle, star-denied, taken-out, and place stay as in this table. After the curriculum the table is the reward for all 10000 rounds, bombs are legal, seating is mixed, and the center term is off.

| Term | When | Value |
| --- | --- | --- |
| Dense | every 50-tick window, and on the tick the match ends | `+2×Δstars + 3×Δkills − 0.5×hp_lost` (hull damage only, shield absorbs excluded, no life charge) |
| Taken-out | each death at tick `t` | `−50 × (1 − e^{2(t/T − 1)}) / (1 − e^{−2})`, from −50 at `t = 0` to 0 at `t = T` |
| Place | on the tick the match ends | `+50 / 0 / −40 / −60`; seats tied on (score, kills, stars, lives, deaths) share the mean of their places' bonuses |
| Idle | each full 50-tick window that is idle | `−0.5` (`--idle-penalty`) |
| Star denied | each star a rival picks up while this seat still has lives | `−0.25` (`--star-denied`), paid when the window closes |

A window is idle only when all of these hold: the seat was alive on every tick of the window, it never came within 3 cells (Chebyshev) of a live star or a living rival, and it picked up no star, took no kill, and dealt no hull damage. A window with a death or a respawn in it is never idle; the death already pays taken-out. The short last window of a match that ends early is never idle. Firing at walls does not clear it.

Magnitudes, measured on the first 10 full-length rounds (`--full --rounds 10`, untrained nets with the [Gaussian init](#weight-initialization), seed 20261015, mean per net seat per match):

| Term | Mean | Range over rounds 1–10 | Ceiling per match |
| --- | ---: | ---: | ---: |
| taken-out | −79.5 | −71 to −91 | −150 (three deaths at t = 0) |
| place | −24 | −20 to −25 | −60 |
| idle | −6.5 | −5.5 to −7.7 | −12 (24 windows) |
| star denied | −2.7 | −1.0 to −3.4 | −6 (24 stars) |
| dense | −2.6 | −1.7 to −3.6 | |

Under PyTorch's old uniform init, the same 10 rounds gave −80, −25, −6.5, −2.9, and −2.5, so the init change did not move the reward scale.

Both shaping terms stay under one tenth of the return and well under the smallest place step (20 points, 3rd to 4th). A seat that survives while idling is still far ahead of one that dies. In round 10, net 7 was idle for 14 windows, died once, and finished at −15. Net 1 in the same match died three times and finished at −169. Idle can nudge survivors toward stars and rivals. It cannot make dying worth it.

The [rules review](#how-the-v82-reward-lines-up-with-that) explains why that last claim is the problem: under v8.2, dying is so expensive that idling is the safe policy.

Other modes:

- `--reward rank` is [the v8.3 training default](#the-rank-reward).
- `--reward locked` is the PR #39 reward, term for term: dense, taken-out, and the place table with the seat-index tiebreak. No idle, no star-denied.
- `--reward place_only` is the `+50 / 0 / −40 / −60` table only.
- `--reward place_jacky` is `+100 / −20 / −80 / −100` only.

`--idle-penalty 0` or `--star-denied 0` turns off that one term and keeps the rest of the reward, in `default` and in `rank`. `python3 -m tank.v8.calibrate` prints the split for a scripted kill and a scripted chip in every mode. The v8.2 numbers are unchanged: default kill −110.27, chip −14.0, locked kill −109.77. Rank adds a line of death prices at ρ = 1 and prints a kill total of −14.56 for seat 0 (forfeit −3.56, dense −1.50, place −9, idle −0.5). Its chip total is −10.50, because the chipped seat is last on alive hp under the official standings. The reasoning for each magnitude, and what was rejected, is in `docs/tank/v8/REVIEW_OPUS.md` (Review 2).

## Reading the log

Every line goes to the console and to `tank/v8/exports/logs/train_YYYYMMDD_HHMMSSZ.txt` (UTC). The first line names that file. The second line lists the settings. For v8.7 check `tank v8.7`, `reward=rank engine=platform map=platform shell_rules=platform fire_guard=on wasted_shot=0.05 league=v86 farmers=0 star_warmup=0 rounds=10000 ticks=1200 hidden=128 features=348 smoke=False early_stop=off eval_every=20`, and further on `lr=1.000e-03 lr_end=1.000e-04 warmup=20 … star_warmup_center=0.5 breadcrumb=star breadcrumb_full=0.1 place_key=points … idle_penalty=0.5 star_denied=0.25 forfeit_rate=1 forfeit_ema=0.05 bridge=0 curriculum=stages stage_rounds=1000,5000,4000 stage_rewarm=50 value_scale=10`. The next line is the skill map, `0=shield` through `11=cloak`. A round line adds `stage=A 12/1000 star_sites=all` (or B, or C). Stage C is `star_coef=2 stars_per_wave=1`. The end of a stage prints `stage A final  round 1000  …/checkpoints/stageA`. `--curriculum v86` is the previous banner: `tank v8.6`, `star_warmup=50`, `bridge=200`.

The examples further down this section are earlier cuts (the bridge, the v8.5 farmers, the v8.4 round). They are not a v8.7 round. A v8.7 round keeps `farmers=none seating=skill-tables` and names its stage.

Under v8.6 a round start reads `farmers=none seating=skill-tables`. After the bridge, `center_coef=0.1`, not 0. `reward-terms` prints `n=12`, one seat per net. In `seat-reward`, `who` is `net N shield` (or boost, pierce, cloak), `center` is the star-path breadcrumb, and `place` is paid on points, so `P` (official standings) and the `place` column can disagree on a points tie. Four seats on 6 points print P1 to P4 and `+0.00` each. To check that the nets contest the star, watch three things after the bridge:

- the `s` count on the board (every training table is four nets, one of each skill; v5 and v6 are not seated);
- `idle_windows` on `reward-terms`;
- whether the nets' `center` is positive. A seat that ends nearer the star than it spawned is positive.

The round printed below is a v8.3/v8.4-shaped full round (eight nets, teachers at 8–11, `center_coef=0`, `seating=mixed`). It is not a v8.6 round. It is here because the stars column shows what a farmer does to the reward: v5 and v6 print `+46.00`, and the board shows `s23` (`2 × 23`). A v8.6 training round does not contain bots 12–15.

The round below is from the v8.3 A/B, on the v8.2 engine, so it has no `wasted` column. A v8.4 round adds `wasted=` to `reward-terms` with `shots=`, `wasted_shots=`, and `self_hits=` (means per net seat), and a `wasted` column before `total` in `seat-reward`. Full round 1 of a v8.4 CPU run (1 warm round first, untrained nets) reads:

```text
round 1/2 end  2.49s  transitions=2934  lr=1.000e-03  entropy=0.0100
  reward-terms net-seat mean  dense=+9.88 taken_out=-4.00 place=+0.00 idle=-5.62 star_denied=-0.13 wasted=-4.05 total=-3.94 idle_windows=11.2 shots=92.1 wasted_shots=81.0 self_hits=0.38 n=8
```

`self_hits` should stay near 0 with the guard on. `wasted_shots` over `shots` is the share of shells that touched nothing. Expect it near 0.9 early and falling as the nets learn to fire on a line. `warmup=20` is the ramp used only when `--star-warmup 0`. With the curriculum on, those 50 rounds are the ramp.

Curriculum rounds print `warm N/50`. Full rounds print `round N/10000`. This is a real full-phase round under rank, full round 201 of the 300-round A/B below (`--bridge 100`, so it is the second round after the bridge). The PPO line is the eight trainable nets:

```text
round 201/300 start  lr=3.223e-04  entropy=0.0040  star_coef=2 stars_per_wave=1 center_coef=0 bench=none seating=mixed net_bomb=on forfeit_rate=0.5180
round 201/300 end  2.57s  transitions=2215  lr=3.223e-04  entropy=0.0040
  m1  11/shield P1 52 (k0 s23 L3 d0) | 6/pierce P2 15 (k3 s0 L3 d0) | 1/boost P4 0 (k0 s0 L0 d3) | 8/pierce P3 6 (k0 s0 L3 d0)
  m1 tally  kills=3 deaths=3 suicides=0
  m2  0/shield P3 3 (k1 s0 L0 d3) | 3/cloak P2 5 (k1 s1 L0 d3) | 9/boost P1 19 (k5 s0 L2 d1) | 5/pierce P4 0 (k0 s0 L0 d3)
  m2 tally  kills=7 deaths=10 suicides=3
  m3  4/pierce P4 0 (k0 s0 L0 d3) | 7/shield P3 6 (k2 s0 L0 d3) | 2/pierce P2 8 (k2 s0 L1 d2) | 10/shield P1 58 (k2 s23 L3 d0)
  m3 tally  kills=6 deaths=8 suicides=2
  ppo  0:-0.044 1:0.043 2:0.101 3:-0.086 4:2.459 5:0.132 6:-0.698 7:0.059
  reward-terms net-seat mean  dense=-0.50 taken_out=-9.42 place=-3.00 idle=-4.00 star_denied=-2.53 total=-19.45 idle_windows=8.0 n=8
  seat-reward bot who          seat  P    stars    kills  hp_lost taken_out    place     idle   denied   center    total
  seat-reward   0 net 0 locked m2s0 P3    +0.00    +3.00    -4.50    -10.31    -3.00    -5.00    +0.00    +0.00   -19.81
  seat-reward   1 net 1 locked m1s2 P4    +0.00    +0.00    -4.50    -16.93    -9.00    -1.00    -1.25    +0.00   -32.68
  seat-reward   2 net 2 locked m3s2 P2    +0.00    +6.00    -4.00     -5.62    +3.00    -1.50    -5.75    +0.00    -7.87
  seat-reward   3 net 3 locked m2s1 P2    +2.00    +3.00    -5.00     -9.72    +3.00    -2.50    +0.00    +0.00    -9.22
  seat-reward   4 net 4 free   m3s0 P4    +0.00    +0.00    -5.00    -15.28    -9.00    -2.00    -2.00    +0.00   -33.28
  seat-reward   5 net 5 free   m2s3 P4    +0.00    +0.00    -4.50     -8.66    -9.00    -8.50    -0.25    +0.00   -30.91
  seat-reward   6 net 6 free   m1s1 P2    +0.00    +9.00    -1.00     +0.00    +3.00   -10.00    -5.75    +0.00    -4.75
  seat-reward   7 net 7 free   m3s1 P3    +0.00    +6.00    -4.50     -8.84    -3.00    -1.50    -5.25    +0.00   -17.09
  seat-reward   8 edge         m1s3 P3    +0.00    +0.00    +0.00     +0.00    -3.00   -12.00    -5.75    +0.00   -20.75
  seat-reward   9 hunter       m2s2 P1    +0.00   +15.00    -1.50     -2.81    +9.00    -5.50    -0.25    +0.00   +13.94
  seat-reward  10 v5           m3s3 P1   +46.00    +6.00    +0.00     +0.00    +9.00    +0.00    +0.00    +0.00   +61.00
  seat-reward  11 v6           m1s0 P1   +46.00    +0.00    +0.00     +0.00    +9.00    +0.00    +0.00    +0.00   +55.00
  ppo-diag mean/max  kl=0.0134/0.0240 clipfrac=0.1938/0.4386 ev=0.1220/0.7088 v_loss=0.0436/0.0917 gnorm=3.6043/13.8406 H=1.7980/2.4258 kl_stop=0 nonfinite=0
  forfeit-rate used=0.5180 league=0.6162 next=0.5229
```

`n` on the `reward-terms` line is the number of trainable-net seats in the round. A v8.6 round prints `n=12`. A `--league v85` round prints `n=8`.

- `warm N/50 start` is a curriculum round: `star_coef=8`, `stars_per_wave=5`, `center_coef=0.5`, `farmers=none`, `seating=skill-tables`, `net_bomb=off`, and under rank `forfeit_rate=1.0000`. Round 1 of the curriculum is `lr=2.000e-05`. Round 50 is `lr=1.000e-03`. Entropy stays `0.0100`. These rounds are not held-checked. `center_coef` is the breadcrumb. v8.6 does not print `bench=`. `--league v85` prints `farmers=edge,hunter,v5,v6` and `seating=teacher-table` on a warm round, `seating=mixed` on a full round.
- A bridge round adds `bridge=r/B p=…` and prints its interpolated values, for example `round 60/300 start  … star_coef=4.46 stars_per_wave=3 center_coef=0.205 farmers=none seating=skill-tables net_bomb=p0.590 forfeit_rate=1.0000 bridge=60/100 p=0.590`. `net_bomb=p0.590` means each net seat's match had bombs legal with probability 0.59. Under v8.6 `seating` stays `skill-tables` while `p` moves. Under v8.5 `seating` is what that round drew (`mixed` or `teacher-table`).
- `forfeit_rate=` on the start line is the ρ this round's deaths are priced at.
- `round N/10000 end` gives the wall time of that full round. On the review sandbox a 1200-tick round on the platform engine is about 2.5 s. Multiply by 10050 and add about 500 held checks at about 6.5 s each for the whole cut, about 8 hours.
- Each `mN` cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`. Under v8.6 bots 0–11 are locked nets: shield 0/4/8, boost 1/5/9, pierce 2/6/10, cloak 3/7/11. Under v8.5 bots 0–3 are locked nets, 4–7 are free nets, 8 is edge (pierce), 9 is hunter (boost), 10 is v5, 11 is v6. `P1` is first. Under rank the order is the official standings (points, lives, alive hp, damage dealt, later elimination, then seat index). Under the v8.2 modes it is score, kills, stars, lives, fewer deaths, then seat index. The reward shares a full tie; the printed `P` does not.
- `mN tally` sums kills, deaths, and suicides (own bombs, and under platform shells own bounced shells). `deaths == suicides` with `kills=0` means the nets are killing themselves. That should fall over the first hundred full rounds. With the fire guard on they are rare from the start: 4 in 9 matches of untrained nets, against 30 with it off (see [the guard](#2-mask-the-shots-that-come-back---fire-guard)).
- `reward-terms` is the mean undiscounted return per net seat this round, split by term, and the mean number of idle windows (out of 24). Under rank `taken_out` is the forfeit, and no term should dominate the way taken-out did under v8.2. Stars, kills, and place should carry the return as the nets learn. If `idle` ever rivals `place`, or `idle_windows` stays near 24, lower `--idle-penalty`. Under v8.6 every table is four nets, so `star_denied` is another net taking the star. `--league v85` warm rounds have no v5 on the net tables, and a full round mixes the farmers back in. During the curriculum a star the net picks up pays +8.
- `seat-reward` is one line per seated bot, all 12, every warm and full round, sorted by bot id. Under v8.6 `who` is `net N shield` (or `boost`, `pierce`, `cloak`). Under v8.5 it is `net N locked`, `net N free`, `edge`, `hunter`, `v5`, or `v6`. `seat` is `m<match>s<seat>`, and `P` is the printed place. The term columns are that seat's undiscounted reward for the match:
  - `stars`, `kills`, and `hp_lost` are the dense parts;
  - `taken_out` is the forfeit under rank and the taken-out curve under v8.2;
  - `place`, `idle`, and `denied` (star denied) are as named;
  - `center` is the breadcrumb. Under v8.5 it is the star path at 0.1 a cell after the bridge. Under v8.4 it is the warm Manhattan breadcrumb, 0 once the bridge is over.

  `total` is the sum. For a net it is exactly what that net's PPO transitions receive, summed at γ = 1 (`RankRewardTests.test_logged_seat_totals_equal_the_reward_fed_to_ppo` checks this for rank and for v8.2). Teachers take no PPO step, but their lines show what the same reward would have paid them, so the nets' returns can be read against the farmers'. The block costs 13 lines per round.
- `forfeit-rate` (rank only) prints the ρ the round `used`, the `league` rate it measured (points from stars and kills per live 50 ticks over all 12 seats), and the ρ the `next` round will use. During stages A and B, and during the v8.6 warm rounds and bridge, `next` equals `used`. The EMA moves during stage C, and after the v8.6 bridge.
- `ppo-diag` is the update. `kl` above about 0.03 or `clipfrac` above 0.3 for long stretches means the steps are too big. `ev` (explained variance of the critic) starts near 0 (−0.06 to +0.02 over the first 10 rounds) and should climb above 0 over the first tens of rounds. If it sits well below 0, the critic is adding noise to the advantages. `gnorm` is the pre-clip norm of the last PPO step, before the 0.5 clip. Over the first 10 rounds it is 1.7–6.2 mean and up to 18 max. Under the old init it was 0.5–1.3 mean over rounds 1–5. The He trunk's activations are about five times larger, and they scale the head-weight gradients. A mean that climbs into the tens and stays there points at the value scale. `kl_stop` and `nonfinite` should be 0 on the full run. Smoke is the exception: its cap is 2 and it skips the curriculum, so smoke round 1 steps at the peak `1e-3` and can print `kl_stop` above 0. The full run's first step is the curriculum step `2e-5`.

Every 20 full rounds the held league prints progress and one result line. The first check is full round 20. Curriculum rounds do not print this:

```text
held round 20 improved  net=02 checkpoint=-0.470 mean_place=1.330 mean_score=21.000 mean_kills=5.000 vs_teacher_place=1.500  tip tank/v8/exports/checkpoints/net_02/top1.pt
held round 40 no improvement  net=02 checkpoint=-0.200 mean_place=1.400 mean_score=18.000 mean_kills=3.000 vs_teacher_place=1.600  best_round=20 since_best=20
```

`checkpoint` is H for the best net this check. `mean_place` is tie-shared, 0 is first. `vs_teacher_place` is that net's mean place on matches that include a teacher (edge, hunter, v5, or v6). `vs_v5_v6_place` is still stored on the checkpoint for the farmer tables. `since_best` counts full rounds since the global tip last improved. It never stops the run. Each check still rewrites every net's own top 3 when that net's H is among its best three, even when the tip line says `no improvement`.

The end of the run prints `training done  warmup_ran=0/0  rounds_ran=10000/10000`, `stage A final`, `stage B final`, and `stage C final` at rounds 1000, 6000, and 10000, then `restored individual top1 checkpoints; tip net_XX round R` when a held check improved, the final held league, `export net i/12` (v8.5: `i/8`), `parity done feature=… forward=…`, and one line with the shipped net, its loadout, its hash, `warmup_ran=0 rounds_ran=10000 stop=rounds best_round=R`. `--curriculum v86` prints `warmup_ran=50/50` instead and does not write stage directories. The process exits non-zero on `PARITY FAIL`.

`best.js` is the tip net, the rank-1 file with the lowest H. The final held league is played after each net has been restored from its own `top1.pt`, so those twelve files (eight under `--league v85`) can come from different rounds. That league is written into `summary.json`. It does not pick a different file for `best.js`.

`tank/v8/exports/summary.json` records `cut` (`v8.7`, or `v8.6` with `--curriculum v86`, or `v8.5` with `--league v85`), `curriculum`, `stage_rounds`, `stage_rewarm`, `stages`, `stage_finals`, `league`, `farmers`, `skill_map`, `teacher_ids`, `teachers_in_training`, `breadcrumb`, `breadcrumb_full`, `place_key`, `engine`, `map`, `shell_rules`, `fire_guard`, `wasted_shot`, `star_warmup_ran`, `rounds_ran`, `best_round`, `rounds_since_best`, `stop_reason` (always `rounds`), `early_stop` (false), `reward`, `idle_penalty`, `star_denied`, `forfeit_rate` (the starting ρ), `forfeit_ema`, `forfeit_rate_final`, `bridge`, `checkpoint_formula`, `tip`, `last_checkpoint`, the schedule, the final held report per net, the export hashes, and both parity numbers.

## Knobs

PPO is factored across move, aim, fire, and util. Under v8.6 every seat is locked, so the loadout head is not trained. Under `--league v85` the loadout head is trained once per match for the four free nets (seats 4–7); its advantage is the match's discounted Monte Carlo return minus the value head on the pre-choice features, and seats 8–11 are teachers and take no PPO step. Illegal logits are −1e9. γ = 0.999 per tick inside a decision interval. GAE λ = 0.95 per decision. Clip 0.2. Four epochs per round, each split into `--minibatches` shuffled minibatches, with advantages normalized over the whole round. Value loss weight 0.5 on targets divided by `--value-scale`. Gradient clip 0.5. A step with a non-finite loss or grad norm is dropped.

| Flag | Full default | Smoke default | Role |
| --- | --- | --- | --- |
| `--curriculum` | `stages` on `--full` rank with `--league v86`, else `v86` | `v86` | `stages`: the v8.7 A/B/C plan. `v86`: 50 warm rounds, then the bridge. |
| `--stage-rounds` | `1000,5000,4000` | unused | Round counts for stages A, B, and C. A shorter `--rounds` stops inside the stage it reaches. |
| `--stage-rewarm` | 50 | unused | Linear re-warm rounds at the start of each stage, for the learning rate and the entropy. |
| `--star-warmup` | 0 on `stages`, 50 on `v86` | 0 | v8.6 curriculum rounds before `--rounds`. Stage A replaces them, so the staged default is 0. |
| `--star-warmup-coef` | 8 | 8 | Stage A star coefficient, and the v8.6 curriculum coefficient. Stage B is the midpoint on the way to 2. Stage C is 2. |
| `--star-warmup-wave` | 5 | 5 | v8.6 curriculum wave. The staged waves are locked at 5, 3, and 1. |
| `--star-warmup-center` | 0.5 | 0.5 | Stage A breadcrumb per cell. Stage B is the midpoint with `--breadcrumb-full`. Stage C is `--breadcrumb-full`. |
| `--breadcrumb` | `star` with `rank`, else `center` | same | `star`: walking cells on the current terrain to the nearest live star, else star site, paid each tick (v8.5). `center`: Manhattan cells to (10, 10), paid each window (v8.4). |
| `--breadcrumb-full` | 0.1 with `rank`, else 0 | same | Breadcrumb per cell in stage C, and after the v8.6 bridge. `0` is v8.4. Must be finite and ≥ 0. |
| `--place-key` | `points` with `rank`, else `standings` | same | `points`: the place reward ranks on official points, seats tied on points share (v8.5). `standings`: the mode's own standings (v8.4). Logs and the held league use the standings either way. |
| `--league` | `v86` | `v86` | `v86`: twelve locked nets, three of each loadout, skill tables, teachers benched. `v85`: the v8.5 roster (eight nets, teachers at 8–11, mixed full rounds). |
| `--farmers` | 0 | 0 | v8.6 only, and only 0 or 1. `0` seats no teacher. `1` replaces one rotating shield net (seats 0, 4, 8) with v5. v6, edge, and hunter stay out. `--league v85` rejects any value other than 0. |
| `--rounds` | 10000 | 2 | Staged rounds, or full-phase rounds after the v8.6 curriculum. The run trains all of them. |
| `--ticks` | 1200 | 100 | Match length. |
| `--hidden` | `128` | `128` | Trunk widths fc1,fc2 on the 348 features; one width is a square trunk. `128` is 64,151 parameters (0.76 MiB, worst case 2.99 s of the 10 s with load). `256` is v8.3 (1.84 MiB, worst case 8.2 s). Check any other trunk with `python3 -m tank.v8.budget --hidden H1,H2`. |
| `--reward` | `rank` | `rank` | `rank`, `default` (v8.2), `locked`, `place_only`, `place_jacky`. Rank plays the platform's star, pickup, and standings rules, and defaults to the platform engine; the others keep the v8.2 simulator. |
| `--shell-rules` | `platform` with `rank`, else `v8.2` | same | `platform`: steel ricochet, brick and mounds absorb, own-shell self-hits, 2-damage pierce. `v8.2`: the v8.2 and v8.3 shells. |
| `--engine` | `platform` with platform shells, else `v8.2` | same | `platform`: the AGX executor, cadence, vision, hits, reload, skills, bombs, kills, spawns, and schema ([Simulator parity](#simulator-parity-the-platform-engine)). `v8.2`: the v8.3 simulator. The platform engine needs platform shells. |
| `--map` | `platform` on the platform engine, else `arena` | same | `platform`: the 32 recorded AGX maps, transposed half the time. `arena`: the local generator. `iron`: one fixed map. |
| `--fire-guard` | `on` with platform shells, else `off` | same | Masks fire that is a steel dud or can bounce back onto the shooter. Also writes `FIRE_GUARD` into the export. |
| `--wasted-shot` | 0.05 with `rank`, else 0 | same | Charge per shell that touches no rival tank or shell. `0` disables. Must be finite and ≥ 0. |
| `--forfeit-rate` | 1.0 | 1.0 | Starting ρ, points per 50 live ticks a death forfeits. Rank only. Must be in [0.5, 2]. |
| `--forfeit-ema` | 0.05 | 0.05 | EMA step of ρ toward the league rate during stage C, and after the v8.6 bridge. `0` keeps ρ fixed. Must be in [0, 1]. |
| `--bridge` | 0 on `stages`; 200 on `v86` rank with a warm-up, else 0 | 0 | v8.6 rounds that anneal the curriculum into the full game. The staged run does not use it. |
| `--idle-penalty` | 0.5 | 0.5 | Charge per idle window, `rank` and `default`. `0` disables. |
| `--star-denied` | 0.25 | 0.25 | Charge per rival star in `default`; per wave (÷ stars per wave) in `rank`. `0` disables. |
| `--lr` | `1e-3` | `1e-3` | Adam peak. |
| `--lr-end` | `1e-4` | `1e-4` | Learning rate on the last full round. |
| `--warmup` | 20 | skipped (2 rounds) | v8.6 linear ramp inside the 10000, used only when `--star-warmup 0`. The staged run uses `--stage-rewarm` instead. The flag stays 20. |
| `--entropy` | 0.01 | 0.01 | Entropy peak. Stage A holds it through the re-warm. Later stages re-warm part of the way back toward it. |
| `--entropy-end` | 0.001 | 0.001 | Entropy floor at the end of each stage, and on the last v8.6 round. |
| `--gamma` | 0.999 | 0.999 | Per-tick discount. |
| `--lam` | 0.95 | 0.95 | GAE λ. |
| `--clip` | 0.2 | 0.2 | PPO clip. |
| `--epochs` | 4 | 4 | PPO epochs per round. |
| `--minibatches` | 2 | 2 | Shuffled minibatches per epoch. |
| `--target-kl` | 0.02 | 0.02 | A net stops its remaining PPO steps for the round past 1.5× this approx-KL. `0` disables. |
| `--value-scale` | 10 with `rank`, 50 otherwise | same | Critic target is return / this. The reward is unchanged. See [Critic value scale](#critic-value-scale). |
| `--eval-every` | 20 | 20 | Held-league period, full phase only. `0` disables periodic checks. |
| `--eval-rounds` | 3 | 1 | Greedy partitions inside each held league. |
| `--scripted-tables` | 3 | 1 | v5/v6 tables inside each held league. |
| `--sample-every` | staged | staged | Jacky 2026-10-21. Omit the flag: at most one sample per 100 rounds through round 1000, then one sample per 1000 rounds. `0` writes nothing. A positive N is a flat override. The old default of 20 is not the default. |
| `--device` | `auto` | `auto` | `cuda` when present, else `cpu`. |
| `--seed` | 20261015 | 20261015 | |
| `--out` | `tank/v8/exports` | same | Exports, checkpoints, samples, logs. |
| `--log` | `{out}/logs/train_YYYYMMDD_HHMMSSZ.txt` | same | Console tee, UTC. |

`--full` and `--smoke` pick the round, tick, eval-round, scripted-table, and star-warmup defaults. Passing any of those flags overrides the default. CPU with no flags is smoke.

### Learning-rate and entropy formulas

Peak `η = 1e-3`, floor `η_min = 1e-4`. The floor is 10× under the peak, the same ratio as the old `3e-4` to `3e-5`. A floor of `3e-5` would be a 33× drop from `1e-3`, which this cut does not use.

v8.7 (`--curriculum stages`) does not use one cosine across the 10000. Each stage re-warms and then cosines, as written in [Learning rate and entropy](#learning-rate-and-entropy). The formulas below are `--curriculum v86`, and smoke.

On `--curriculum v86` the 50 curriculum rounds are the linear ramp, and the 10000 is a pure cosine:

- Curriculum round `t` of 50: `η_t = η · t / 50`. Round 1 is `2e-5`. Round 50 is `1e-3`. Entropy stays `0.01`.
- Full round `t` of `C = 10000`: `p = (t − 1) / (C − 1)` and `η_t = η_min + ½ (η − η_min)(1 + cos(π p))`. Round 1 of the full phase is `1e-3`. Round 10000 is `1e-4`. Entropy is `0.01 + (0.001 − 0.01) · p`, so full round 1 is still `0.01` and round 10000 is `0.001`.

`--star-warmup 0` puts a 20-round ramp inside the 10000 (`--warmup` stays 20). For `t ≤ 20`, `η_t = η · t / 20`. For `t > 20`, `p = (t − 20) / (C − 20)` and the cosine above applies. Entropy still anneals across all 10000, including those first 20.

Smoke (`C = 2`, warmup 20, `C ≤ W`) skips the ramp: `p = (t − 1)/(C − 1)`. Round 1 is `1e-3` and round 2 is `1e-4`. Entropy is `0.01` then `0.001`. That first full-size step is why a smoke log can show `kl_stop` above 0. `--warmup 0` is pure cosine on any cap.

## Weight initialization

v8.4 keeps the init rule and changes only the widths, so each layer's std still follows its `fan_in`. `DecisionNet` (`tank/v8/model.py`) draws every weight matrix from a zero-mean Gaussian when it is built, and sets every bias to 0. No weight matrix starts at zero. On the v8.4 trunk, 348 → 128 → 128:

| Layer | Shape | Weight std | Measured std (seed 20261015) |
| --- | --- | --- | --- |
| `fc1` | 128 × 348 | `sqrt(2/348)` = 0.0758 | 0.0756 |
| `fc2` | 128 × 128 | `sqrt(2/128)` = 0.1250 | 0.1251 |
| `move`, `aim`, `fire`, `util`, `loadout` | 5, 8, 2, 3, 4 × 128 | 0.01 | 0.0095–0.0108 (0.0100 pooled) |
| `value` | 1 × 128 | 0.01 | 0.0102 |
| every bias | | 0 | 0 |

`InitTests` runs every check below on 256 → 256, 256 → 128, and 128 → 128. The v8.3 table, 256 → 256:

| Layer | Shape | Weight std | Measured std (seed 20261015) | Why |
| --- | --- | --- | --- | --- |
| `fc1` | 256 × 348 | `sqrt(2/348)` = 0.0758 | 0.0760 | He (Kaiming) normal. Feeds a ReLU. |
| `fc2` | 256 × 256 | `sqrt(2/256)` = 0.0884 | 0.0880 | He normal. Feeds a ReLU. |
| `move`, `aim`, `fire`, `util`, `loadout` | 5, 8, 2, 3, 4 × 256 | 0.01 | 0.0094–0.0105 | Small policy head, so every head starts near uniform. |
| `value` | 1 × 256 | 0.01 | 0.0104 (256 draws) | Small critic head, so the untrained critic is close to constant. |
| every bias | | 0 | 0 | |

`fan_in` is the layer's input width. fc1 always reads 348 features. fc2 reads fc1's width, so a run with `--hidden H1,H2` uses `sqrt(2/H1)` there. The six output heads use 0.01 at any width (`POLICY_HEAD_STD` and `VALUE_HEAD_STD`). The rule is the function `init_std` in `model.py`. The training seed is set before the eight nets are built, so the same `--seed` gives the same starting weights. There is no flag for the init.

Audit before this change: no weight matrix or layer was zero-initialized, but none was Gaussian. Every layer used PyTorch's default `nn.Linear` init, uniform on `±1/sqrt(fan_in)` for weights and biases. Its variance is `1/(3·fan_in)`, a sixth of He's `2/fan_in`, so the ReLU trunk shrank its input. On 2400 real observations (feature RMS 0.399), the old init gave hidden RMS 0.167 after fc1 and 0.073 after fc2. The new init gives 0.388 and 0.383. Nothing else in `train.py` writes weights; its only `zero_` call is `opt.zero_grad()`.

The 0.01 policy heads are the usual PPO choice. Early rollouts explore all actions evenly, and the first updates are not pulled by an arbitrary starting preference. Zero head weights would block the first policy gradient into the trunk, because that gradient goes through the head weights. On the same observations, the largest |logit| is under 0.17, and every head's entropy is within 0.1% of uniform:

| Head | Initial entropy | Uniform `ln n` |
| --- | ---: | ---: |
| move | 1.6085 | 1.6094 |
| aim | 2.0782 | 2.0794 |
| fire | 0.6916 | 0.6931 |
| util | 1.0977 | 1.0986 |
| loadout | 1.3859 | 1.3863 |

The value head is small for a different reason. A first pass used LeCun normal, `sqrt(1/256)` = 0.0625. The untrained critic then put out std 0.2–0.3 across states. After `--value-scale 50` that is about 10–15 return points, plus an offset of up to +1.19 (+59 points) at some seeds. GAE puts that noise into every advantage. On the first 10 full-length rounds, explained variance started at −0.59 and was still −0.22 at round 10. On round 1 the value-loss gradient in the trunk was also 8.4 times the policy gradient (0.95 against 0.11). That is the critic-dominated trunk Review 1 fixed with `--value-scale 50`. At 0.01, the critic starts at std 0.04 (about 2 points), and `ev` stays between −0.06 and +0.02 over the first 10 rounds. The trunk's value-to-policy gradient ratio is 1.4 (0.16 against 0.12), close to the old init's 1.5.

The init only decides where training starts. `load_checkpoint`, `load_state`, the float64 copy that the parity gate builds, and the JS export all use saved weights and replace the init, so checkpoints and exports from earlier runs load unchanged. A new run at the same seed starts from different weights than a run before this change.

`InitTests` in `tank/v8/tests/test_v8.py` pins this down:

- every `nn.Linear` is covered, and no weight entry is 0;
- each weight std is within 2% (fc1, fc2) or 20% (heads, value) of the table;
- fc1 and fc2 have Gaussian kurtosis 3 ± 0.2, against 1.8 for a uniform;
- every bias is 0;
- the trunk keeps more than 0.6 of its RMS through each layer;
- every head's initial entropy is at least 0.99 `ln n`;
- the untrained critic's output std is under 0.1;
- the same seed gives the same weight hash.

Under the old default init, the std and trunk-scale checks fail.

## Round samples

Jacky reads these by hand and sends them back for strategy notes. They are not a score.

Jacky 2026-10-21 replaced the flat default of one sample every 20 rounds. That rate writes thousands of dumps on an 80000-round run. Omit `--sample-every` and the built-in schedule is staged:

- Rounds 1–1000: at most one sample per 100 rounds, written on 100, 200, …, 1000.
- After round 1000: one sample per 1000 rounds, written on 2000, 3000, and so on.

`--sample-every 0` writes nothing. A positive `--sample-every N` is a flat override (every N rounds of that phase) and is not the default. The round number is the phase round in the log.

The trainer writes that round under `tank/v8/exports/samples/rNNNN/`:

- `round.md` — the page to read. The header line names the shell rules, the fire guard, and the wasted-shot charge. A reward-terms line (the same means as the console `reward-terms` line), then three matches. Each match opens with the same board line as the console (`1/boost P1 6 (k0 s0 L3 d0)`) and a tally of `kills`, `deaths`, and `suicides`. Then a table: bot, loadout, place, official points, kills, stars, lives, deaths, suicides, shots, wasted shots, self-hits, ending hp, idle windows, and that seat's training return for the match (all reward terms, undiscounted). Then a per-term table with the same columns as the console `seat-reward` block (`| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |`). Then a short highlight list: kills, deaths (an own-bomb death is marked `own_bomb`, an own-shell death `own_shell`), and the first 8 star pickups.
- `round.json` — the same facts, plus the training seed, the reward mode, the shell rules, the fire guard, and shaping magnitudes, the three-match partition, each match seed, each seat's reward split by term (`terms`) and by part (`parts`, named in `part_terms`), the round's `forfeit_rate` and `round_settings` (star coef, wave, center coef, net-bomb probability, mix, bridge p, seating), the PPO line (`skip` when a net had fewer than two transitions), and the round's learning rate and entropy.

`P1` is first. The directory is under `tank/v8/exports/`, which is gitignored. `--sample-every 0` writes nothing. A smoke run of 2 rounds does not reach round 100, so it does not write a sample unless you pass a positive `--sample-every` that divides one of those rounds (for example `--sample-every 1`).

The log line is `sample round N wrote <path>`. The dump is one round's three matches. It does not keep a tick trace. Hits that do not kill are omitted. Star pickups after the first 8 are omitted, and the markdown says so.

## Scoreboard and own-bomb suicides

Official points are `3×kills + 2×stars + 2×lives`. A seat at 6 with an empty board is three lives and nothing else (`k0 s0 L3`). A seat at 0 is fully dead (`k0 s0 L0`). Early nets often print a board like:

```text
m3  1/boost P1 6 (k0 s0 L3 d0) | 4/pierce P3 0 (k0 s0 L0 d3) | 8/pierce P2 6 (k0 s0 L3 d0) | 3/cloak P4 0 (k0 s0 L0 d3)
m3 tally  kills=0 deaths=6 suicides=6
```

That is expected. It is not a missing kill credit.

`_die` is only reached from `hurt` when hull hp hits 0. Kill credit is incremented only when the shooter is a different seat.

- A rival shell that kills credits `killer.kills` and decrements `victim.lives`. Under `--shell-rules v8.2` own shells never resolve against their owner, so a shell cannot be a suicide. Under `platform` (the v8.4 default) a shell that has bounced hits its owner. A death to it is a suicide, marked `own_shell`, with no kill credit, the same as an own bomb.
- A bomb hurts every living tank in the blast, including the owner. If the owner dies, `shooter == victim`: `deaths` and `lives` move, `suicides` increments, and nobody's `kills` moves. A rival caught in that blast is a normal kill for the bomber.
- `shooter is None` is not a production path. That death is marked `unattributed`. It does not count as a suicide.

Each match log line is followed by `mN tally  kills=.. deaths=.. suicides=..`. The line adds `FLAG deaths>kills+suicides` when some death was neither a rival kill nor an own-bomb suicide. A 0-kill wipeout whose tally is `deaths == suicides` is the early-net pathology: the net sat on its own bomb. The same board string and tally are written into `round.md` and `round.json`.

## Match end

A match ends when fewer than two seats still have lives, or when the tick cap is reached. One seat left is the sole survivor. Zero seats left is a same-tick wipe. Either way that tick finalizes the scoreboard: the open dense window closes, and the place bonus is paid, the same as on tick `T`. That short last window is never charged as idle.

Taken-out and the rank forfeit both use the scheduled cap `T` (1200 in a full run and 100 in smoke). An early finish does not rescale those deaths onto the shorter match. Under rank, a seat that is taken out while two others play on pays every scheduled tick left, and the last seat standing is not paid for the ticks the match did not play. A seat that is dead this tick but still has lives left is respawning, and the match continues. Two seats with lives left is still a match.

## Arena and features

Training maps are 21×21. The characters are exactly `. g w s b m`, in that order in the feature one-hot.

- `.` and `g` are passable. `w` blocks hulls, does not block shells, and does not block line of sight. `s`, `b`, and `m` are solid. Out of bounds is steel, and so is any other character.
- The border is steel. `--map platform`, the default on the platform engine, draws one of the 32 recorded AGX maps (`tank/v8/platform_maps.json`) and transposes it half the time. All 32 are 4-fold symmetric with open spawn and star cells, so the transpose is too. `--map arena` is the local generator and `--map iron` the v3 replay's fixed map, both 4-fold symmetric. The generator is not the official Arena RNG, and it never places interior steel (0% of interior cells, against 4.4% on the recorded maps).
- Spawns are `(2, 2)` and its three clockwise rotations, `(18, 2)`, `(18, 18)`, `(2, 18)`. On the platform engine seat `s` uses index `(s + k) % 4`, with `k` drawn once per match (32 of 32 traced rosters). The v8.2 engine keeps `(s + 2) % 4`. The tank stands on the cell center, so the coordinates are `(2.5, 2.5)` and the matching rotations.
- Star sites are the floored center `(10, 10)` plus the axial ring of 3: `(10, 7)`, `(13, 10)`, `(10, 13)`, `(7, 10)`. Under rank, a star spawns at the 50-tick check only while fewer than `stars_per_wave` are live, and only on a site with no live tank, bomb, or pickup on it. The full game keeps one live star, the curriculum up to five, and the bridge steps between them. Pickup needs a stationary tank. Under the v8.2 modes each check adds `stars_per_wave` stars on sites without a pickup, whether or not stars are already live, and a moving tank picks up.
- The network input is 348 floats. The groups, in order, are in [Net inputs](#net-inputs). v8.8 names the same spans as exclusive ends in `feature_ranges()`: tick 0:1, loadout 1:5, self 5:30, rivals 30:69, pickups 69:117, shells 117:159, bombs 159:175, tiles 175:325, board 325:341, events 341:348.

The JS encoder used to leave an unknown tile on the mound channel. It now uses steel, matching `encode_obs`.

Shield absorbs 2 damage for 30 ticks, and that absorb is not hull `hp_lost`. Boost moves at 1/2 cell per tick. Cloak hides a tank past Chebyshev 1 and drops when that tank fires ("firing ends it"). On the platform engine the skills last as the page says: shield 30, boost 40, cloak 40, and pierce 60, with per-skill cooldowns that keep counting while the tank is dead. Pierce arms the next shell only: it deals 2 damage, breaks through one brick or mound and destroys it, and stops on the first tank it hits (12 of 12 traced pierce hits). The v8.2 engine keeps v8.3's 30 ticks for every skill, a 120 cooldown cleared at respawn, and its pierce, which keeps going through brick, mound, and tanks for the whole 30 ticks while steel stops it. Shell flight is in [Shell rules](#shell-rules-platform-traces-and-the-simulator). The reward is in [The rank reward](#the-rank-reward) above.

## Known simulator deviations

v8.4's platform engine closes every gap the v8.3 page listed here: simultaneous kills, skill durations, per-skill cooldowns, cooldowns across a respawn, vision range, call cadence, commands per tick, bomb damage, and shell flight. [Rule by rule](#rule-by-rule) has each one with its trace count. What is left is in [UNVERIFIED](#unverified): implemented as the page says, but not pinned by a trace. One more is a definition, not a rule:

- **Damage dealt.** The official standings use "total damage dealt". The simulator counts every hit on a rival, shield absorbs and spawn-guard hits included.

`--engine v8.2` keeps every v8.3 deviation, so that `--shell-rules v8.2 --fire-guard off --wasted-shot 0 --hidden 256` replays v8.3 bit for bit.

## Net inputs

`encode_obs` is the network input: 348 floats, same order as `feature_names()`. Masks are not concatenated onto it. Each row is one purpose group. Position of a star or a rival sits inside that object's slots, not in a separate coordinate block.

| Range | Purpose | Normalization |
| --- | --- | --- |
| 0–0 | Clock | Match tick / 1200. |
| 1–4 | Loadout | One-hot of shield, boost, pierce, cloak. All zero until a free net has chosen. |
| 5–29 | Own position and status | Position and center offset / map size. Hp, lives, ammo, cooldowns, shield, and other buffs / their caps. |
| 30–68 | Rivals | Up to 3, nearest first. Relative position / map size. Hp and buffs / their caps. Empty slots are 0. |
| 69–116 | Pickups | Up to 8 stars, repairs, and ammo, nearest first. Kind one-hot and relative position / map size. |
| 117–158 | Shells | Up to 6, nearest first. Relative position / map size. Heading is −1, 0, or 1. |
| 159–174 | Bombs | Up to 4, nearest first. Relative position / map size. Fuse / 20. |
| 175–324 | Map tiles | 5×5 one-hot channels (floor, grass, water, solid, brick, mound). Off-map is solid. |
| 325–340 | Scoreboard | This table's four seats. Score / 60, lives / 3, alive, and whether the seat is me. |
| 341–347 | Events | 1 if this observation included that event. |

Action masks are four 0/1 vectors beside that input. Move has 5 (wait is always legal; N/E/S/W only onto an open cell that is not a rival's cell or either end of a rival's move; the v8.2 engine instead blocks a rival's destination and a bomb). Aim has 8, all legal. Fire has 2 (fire needs ammo and a clear cooldown; with `--fire-guard` it is also off for a steel dud or a bounce-back, given the drawn move and aim). Util has 3: none, skill when its cooldown is 0, bomb when its cooldown is 0 and no bomb is already out. Warm rounds force that bomb bit off for nets 0–7. During the bridge each net seat's match keeps it off with probability `1 − p`. Teachers are not masked that way. The stored PPO mask is the one that was applied.

The trunk is 348 → 128 → 128 (v8.3: 348 → 256 → 256), then six heads: move 5, aim 8, fire 2, util 3, loadout 4 (once per match, free nets only), and a scalar value.

## Console log

Every line printed by a training run is also appended to a text file, so an AFK run still has the full record. Stdout and stderr both go to the terminal and to the file. That includes round start and end lines, the leaderboard, held-league progress, sample paths, export and parity lines, and a traceback if the process crashes.

The default file is

```text
tank/v8/exports/logs/train_YYYYMMDD_HHMMSSZ.txt
```

The stamp is UTC. The `Z` is that label. The first line of the run prints the path once:

```text
log file tank/v8/exports/logs/train_20261015_045200Z.txt timezone=UTC started=2026-10-15T04:52:00Z
```

`--log path/to/file.txt` uses that path instead and still appends. `--out` changes the default directory because the default log lives under the export directory. `tank/v8/exports/` is gitignored, and so is `tank/v8/exports/logs/`.

## Source budget

AGX takes one JS file with the weights inlined. Since v8.4 the export writes each float32 weight as the shortest decimal that parses back to the same float32 (`float32_decimal` in `export_js.py`), followed by `tank/v8/js_policy.js`. It is not a packed binary. Measured on an untrained net (the digit count is the same order after training):

| Trunk | Parameters | v8.4 JS size | v8.3 JS size (`json.dumps`) |
| --- | ---: | ---: | ---: |
| **128 → 128 (default)** | 64,151 | 0.755 MiB | 1.342 MiB |
| 256 → 128 | 125,207 | 1.457 MiB | 2.61 MiB |
| 256 → 256 (v8.3) | 161,047 | 1.867 MiB | 3.350 MiB |
| 512 → 512 | 453,143 | 5.247 MiB | 9.43 MiB |

Parameters are `h1·349 + h2·(h1 + 1) + 23·(h2 + 1)` at feature width 348 (two hidden layers, six heads), `H² + 373H + 23` for a square trunk. The 4 MiB source limit is no longer the binding one. The binding limit is the 10 CPU seconds per seat, measured in [the size cut](#v84-size-cut-and-the-seat-cpu-budget). The v8.3 encoding was `json.dumps` of the float32 values widened to float64, which prints up to 17 digits a weight. The live tip is 3,488,475 bytes (3.327 MiB, the "3.49" is MB). A trained 128 → 128 CPU smoke `best.js` is 794,203 bytes (0.757 MiB).

Changing the trunk changes `best.js`. Run `python3 -m tank.v8.budget --module tank/v8/exports/best.js` on the real export before shipping it.

## Why this schedule

The held league decides which file ships, and it decides that per net. A later PPO update on net 3 cannot replace net 3's `top1.pt`, and it never writes into another net's directory. That is what makes it safe to train the whole 10000. Cosine decay keeps the search at `1e-3` after the curriculum and the late updates near `1e-4`. Entropy stays at `0.01` while the stars are easy, then anneals to `0.001` across the 10000. Both finish because the run always reaches its last full round. The 50 curriculum rounds are the linear ramp, so full round 1 is already at the peak and is not a cold `1e-3` step on random weights. Smoke is too short for that ramp, so its first round stays at the peak. The bridge does not touch the schedule. It moves the game and the reward from the curriculum to the full rules while the learning rate is still near the peak, so the nets adapt to the full game with large steps and finish it with small ones.
