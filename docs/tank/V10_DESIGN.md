# Tank v10: design proposal from zero (2026-11-13)

**Status: proposal. Untrained and unimplemented.** No code, weights, runscript, gate or seed-registry entry exists for v10. Nothing here changes or supersedes `docs/tank/MODEL.md`: MAIN is still sc45 version 9 and TEST is still sc51 version 7. Every number marked *estimate* is an estimate, not a benchmark. Every number marked *initial* is a starting value to be tuned on the dev split only.

Inspected: `main@bf7f57c370a27b06306fcccabb8b688919493db5`; trainer and engine upstream `train/tank-v8.12@561ba1df2f5361c3a72d31e7d39b1da27ef4a3e5`; brief zip sha256 `0091c25f343bc7bb9ee0216482ead5b54213bffc0f9fdb62d1f42c0ee077f698`. The simulator findings this design depends on are in `docs/tank/V10_SIM_REVIEW.md`. Probe outputs are in `docs/tank/traces/v10_design_2026-11-13/`.

## 1. Decisions

| Question | Decision |
| --- | --- |
| Method | Reinforcement learning by league self-play (PPO), from random initialization. Not imitation of the top-1 player, and not another scripted controller. |
| What the network decides | It scores a short list of **code-generated options** (where to step, where to aim, whether to fire, skill, bomb). Geometry is computed by code; the network only ranks. |
| Deployed network | One small actor: sparse embedding-sum input, 64 hidden units, about 86k parameters, at most 40k multiply-adds per call. No recurrence in the first version. |
| Memory | An explicit belief state kept by code between calls (last-seen rivals, respawn clocks, pickup clocks, terrain). |
| Training-only network | A larger critic that sees the full simulator state of all four seats. It is never exported. |
| Objective | The match place, as pairwise utility in [−1, 1]. Dense signal comes only from a potential built on the official score. No behaviour-shaping terms. |
| Opponents | Current and past selves, plus the scripted bots as anchors. Later, optional clones of live players as sparring partners. |
| Front end | **One JavaScript implementation** of observation → belief → options → commands, run by Node during training and by QuickJS when deployed. |
| Loadout | A learned input, not assumed. The final loadout is whichever measures best on validation. |
| Simulator | Fix the demonstrated mismatches first. Randomize the rule variants that cannot be verified. |
| Hardware use | CPU processes simulate; the RTX 4080 trains the critic and the actor in large batches. |

## 2. What constrains the design

**Deployment.** `act(observation)` in QuickJS, at most 600 calls per seat, 10 s cumulative CPU per seat including init, 200 ms per call, 4 MiB of source, no clock. A budget overrun forfeits the seat. The repository's scale from local QuickJS to the platform is ×3.2, times 1.5 for load, and the ×3.2 rests on two matches (review U1). I therefore budget **half** of the 10 s at 600 calls under ×4.8: at most about 1.7 ms per call on local QuickJS, everything included.

Measured here (pip `quickjs`, random weights, arithmetic only): 26–33 ns per multiply-add. A 26k-multiply-add network costs 0.68 ms per call; a 44k one costs 1.44 ms. A 21×21 BFS costs 0.09 ms. So the network must stay in the tens of thousands of multiply-adds. A grid convolution over 21×21 does not fit: one 3×3 layer with 16 channels in and out is already about a million.

**Simulator.** It has demonstrated observation and pickup mismatches and several rules that contradict the official text (review section 3). A learner will find every one of them. Section 7 makes the fixes a precondition.

**Evaluation.** The offline pool is much weaker than the live tables: sc45 places 1.38 offline and 2.46 live (review 3.6). Offline place against that pool cannot be the success measure.

**Hardware.** One RTX 4080. The actor is too small to need it. The simulator is single-threaded Python. So training speed is set by CPU simulation and by how large a critic the GPU is asked to train, not by actor inference.

**Top-1 observations.** They are used as follows, and no further.

| Observation in the study | Use here |
| --- | --- |
| Boost on 60 of 60 seats | A hypothesis to test in the loadout ablation. Not a prior: the simulator currently makes boost stronger than the text says (review T1). |
| About 569 decisions per seat | The CPU budget is sized for the 600-call maximum. No claim that polling causes rank. |
| 2,704 legal fires without line of sight; aim with no visible rival on about 48% of aims | The action space must be able to express both. That costs nothing. No claim of benefit. |
| 1,035 illegal fires and 943 skill commands while not ready | Not copied. The official text says a rejected command still consumes its slot. Illegal options are masked. |
| Mixed rates on pad-seeking, star routes, fire-now | Descriptive. They are not targets, labels or rewards. They are reused only as sanity statistics if a top-1 clone is ever built as a sparring partner. |
| `map` re-sent 1,426 times | Terrain changes often. The belief state must update terrain and invalidate route caches. |
| "0% exact-action coverage" | A statement about hand-written rules. It says nothing about learnability and is not used. |

## 3. The agent

### 3.1 One front end in JavaScript

`tank/v10/agent.js` (to be written on a `train/tank-v10` branch) holds everything between the observation and the commands: parsing, the belief state, feature and option generation, the forward pass, and command compilation. Training runs this same file under Node through the existing bridge pattern (`tank/scripted/bridge.js`); deployment runs it under QuickJS.

Why: the v8 line kept a Python feature extractor and a JS twin and needed a 1e-9 parity gate between them. With one implementation, "what was trained" and "what is shipped" cannot drift. It also forces the policy to read the official observation JSON and nothing else. The existing bridge already plays four JS bots at 0.30 s per match in one process on the review VM, so the cost is acceptable (*to be measured with the v10 front end*).

During training the JS side samples the action and returns the feature rows, the option rows, the chosen indices and their log-probabilities. Python never recomputes features.

### 3.2 Canonical frame

The map has 4-fold rotational symmetry and the spawn corner is `(seat + seed % 4) % 4`. All coordinates and directions are rotated so that the own spawn is corner 0, and rivals are indexed by spawn corner relative to it. One policy then serves all four seats, and every match gives four equivalent views.

### 3.3 Belief state (code, not learned)

Kept in closure state and updated on every call:

- terrain, from `map` whenever it is sent;
- per rival: last seen tick, cell, hp, hull, turret, effects; loadout once an effect reveals it; a respawn clock started when `board` shows a life lost;
- star clock (`tick % 50`) and crate clock (`tick % 150`), with the visibility phase the exports show (review D3, D4);
- own cooldowns and effects;
- recent `hit_taken` events with their shooter.

Why code and not a recurrent network: these are exact bookkeeping facts, cheap to compute, testable against official exports, and identical in training and deployment. A recurrent state adds multiply-adds, backpropagation through 600 steps, and a hidden vector that can drift. A small GRU is an ablation (section 9), not the baseline.

### 3.4 Inputs

- **Sparse rows (about 1,120, about 110 active).** A 9×9 window around the own destination cell: one of 7 terrain classes per cell, plus overlays for star, ammo crate, repair crate, bomb, visible rival, remembered rival. Own categorical state as one-hot rows: hull, turret, loadout, hp, lives, ammo, move progress, skill and bomb state.
- **Dense values (about 80).** Clocks (match time left, star phase, crate phase). `board` for all four seats: points, lives, alive. Own rank and point gaps. Three rival slots: visible flag, relative position, route distance, hp, effects, age of the last sighting, whether its turret line covers my cell. Pickup summaries: route distance to the star and to each crate kind, and the margin against the nearest rival's route. Shell threat: earliest impact time on my current and destination cells.

Sparse rows are summed, not multiplied, so 1,120 rows cost only the 110 that are active. That is how a wide view of the map fits the CPU budget.

### 3.5 Options and commands

Each call the code builds at most 24 options, each with 24 features, in two groups.

**Hull (at most 12).** Wait; step in each of the 4 directions (compiled to the needed turns and a `go`); and labelled steps: toward the star, toward the nearest ammo crate, toward the nearest repair crate, toward the nearest visible or remembered rival, away from the nearest threat, toward the nearest cell out of every visible rival's line, and out of the line of an incoming shell. A labelled step is the first step of a turn-aware shortest route. Features per option: turns needed, blocked or not, terrain at the target cell, earliest shell impact there, bomb-cross danger there, change in route distance to the star, to each crate kind and to each rival, exposure to rival lines, route length and race margin for the label.

**Turret (at most 12 after pruning).** Hold; fire along the current direction; for a direction d, aim only; for a direction d, aim then fire. Features per direction, from an exact ray walk with up to two ricochets: what the shell reaches first (which rival slot, a remembered rival's cell, brick, mound, nothing), distance in ticks, whether a moving target is led, risk of hitting myself after a bounce, ammo, fire cooldown.

**Utility.** Two binary choices from the context: use the skill, place a bomb.

Fire, skill and bomb are masked when the official state would reject them. Firing with no line of sight and aiming at nothing remain available.

The baseline plans one step per call, so calls stay close to the 2-tick minimum. Longer queues in quiet states are an ablation. Turret commands are queued ahead of the hull command: by the official text a hull command at the head of the queue blocks the whole scan while the tank is still moving, and a turret command does not.

Why options and not primitive commands with a flat output: route distance, ricochet lines and shell timing are exact in code and expensive to learn in a 64-unit network. Scoring options also lets one small scorer generalize across maps, because option features do not depend on absolute position. And a random policy over labelled steps reaches stars and crates far more often than a random walk, which matters when starting from zero.

### 3.6 Network

```
h0   = relu(b0 + sum(E[active rows]) + Wd · dense)        64
h1   = relu(b1 + W1 · h0)                                 64
c_h  = Wh · h1,  c_t = Wt · h1 + e(chosen hull option)     24 each
g(option)     = relu(c + Wo · option_features)             24, per option
score(option) = w · g(option)                              e(option) = g(option)
skill, bomb logits = Wu · h1
```

The turret context receives the chosen hull option, so aim can depend on the step taken. About 86k parameters, of which 72k are the sparse table. Nominal cost at most 40k multiply-adds per call with 24 options. Measured cost of this shape with 14 options and random weights: 0.68 ms per call on local QuickJS, 2.0 s projected at 600 calls and ×4.8, 3.1 s with four BFS and the parse (`quickjs_cost_h64.json`). The real figure depends on option count and feature code and is a gate (section 11).

Weights ship as base64 float32 inside the source: about 0.5 MB (*estimate*), against a 4 MiB limit.

### 3.7 Initialization

From scratch. Sparse rows `N(0, 0.1²)` so that 110 active rows give unit-scale pre-activations. Dense layers orthogonal with gain √2. The final scoring vectors are scaled by 0.01, so the first policy is uniform over legal options. Skill and bomb biases start at −2.2 (about 10% use). No weights, features or parameters are taken from sc45, v8 or any earlier model.

### 3.8 Runtime safety

- `act` is wrapped in one try/catch that returns an empty legal packet. An exception would otherwise forfeit the seat.
- The option cap bounds the worst call. There is no clock, so there is no dynamic governor: the guarantee is static, half the seat budget at the maximum 600 calls.

## 4. The critic (training only)

Input: the full simulator state. 21×21 planes for terrain, pickups, bombs, shells and all four tanks, plus per-seat vectors (hp, lives, ammo, cooldowns, effects, score parts, loadout) and the clocks. A residual network, 4 blocks × 32 channels (*initial*), with one value per seat and the mean subtracted, because the utility is zero-sum. Auxiliary heads predict each seat's final place distribution and final points.

Why: four players and hidden rivals make returns noisy. A critic that sees everything lowers the variance of the advantage without giving the actor any information it will not have live. This is also the part of the system that uses the GPU. Its size is set by measurement (section 10).

## 5. Learning

**Algorithm.** PPO with clipped objective. On-policy data only; no replay buffer for the actor.

**Objective.** The ladder updates on place and opponent strength. The utility of a match for seat i is

```
u_i = (1/3) · Σ_{j≠i} sign(rank_j − rank_i)        1, 1/3, −1/3, −1 for places 1..4; ties count 0
```

using the official standing keys. It is zero-sum across seats.

**Reward.** Only a potential on the official score `P = 3·kills + 2·stars + 2·lives`:

```
Φ(s) = (1/3) · Σ_{j≠i} tanh((P_i − P_j) / 4)       Φ(terminal) = u_i
r_t  = Φ(s_{t+1}) − Φ(s_t)                           γ = 1, time left is an input
```

The rewards telescope to exactly `u_i`, so shaping cannot change what is optimal. A star, a kill or a lost life moves Φ on the tick it happens, which gives a dense signal in the game's own units. There are no terms for approaching, aiming, dodging, wasting shots or idling. The v8 reward sheets are not reused.

**Advantage.** GAE with λ = 0.98 per tick (*initial*), raised to the number of ticks between two decisions of the same seat. Dead time has no decisions and is bridged the same way.

**Initial hyperparameters.** 262,144 decisions per iteration; 3 epochs; minibatch 16,384; Adam, learning rate 3e-4 with a KL target of 0.01; clip 0.2; entropy coefficient 0.01 decaying to 0.002, per head; value loss Huber. Tuned on the dev split only.

**Loadout.** A 5-way categorical drawn at match start and fed to the actor as an input. It has an entropy floor until Stage 2 ends so all five keep being played. The deployed loadout is chosen by paired validation, not by the categorical.

**Why this and not the alternatives.**

- *Imitating the top-1 player.* The data is 34k decisions of one player against one field. Imitation caps at the teacher, inherits whatever is specific to its opponents, and the task brief rules it out as the objective. Its rows are still useful as engine tests and, optionally, as one sparring clone.
- *More scripted controllers with parameter search.* That is the current line. It has produced offline S+ results that did not move the live rating, and its parameter space is small.
- *The v8 shape: a flat network over primitive commands with shaped rewards.* It has to learn geometry it could be given, and its shaped terms defined the behaviour more than the score did.
- *Evolution strategies on the actor.* No critic is needed, but with tens of thousands of parameters and a noisy 4-player outcome it uses per-match signal only. PPO uses per-step credit.
- *A large actor distilled into a small one.* Kept as the fallback if the small actor cannot fit (Stage 1). Training the small actor directly avoids a distillation gap and a GPU inference server.
- *Search at run time.* Not affordable in 10 s of QuickJS.

## 6. Opponents and data

**League (initial table mixture).**

| Share | Table |
| --- | --- |
| 50% | Four seats of the current policy. All four contribute data. |
| 25% | One or two current seats against past snapshots, sampled to favour the snapshots the learner loses to. |
| 20% | One or two current seats against scripted anchors through the bridge: sc45, sc51, sc35, sc1, v5–v7, the controller family, rusher, hunter, sniper. |
| 5% | One current seat against three anchors of one kind, to keep "farming a passive table" in view. |

A snapshot joins the pool every fixed number of iterations. `ambusher` and `edge` stay out of training, as they already do in `tank/scripted/pool.py`.

**Sparring clones (optional, Stage 4).** Section 13 of the official rules allows exporting any seat's `training.jsonl` to study opponents. Clones of several high-rated live players, trained on such exports as large GPU networks, could be added as opponents. They are approximations of unknown quality: they are accepted only on held-out likelihood and on outcome statistics, they are never the training target, and downloading the exports is a data action for Jacky and PA to approve.

**What official data is used for.** Engine tests; front-end tests (the JS must run on every real observation without an exception); pool calibration; optional clones. The actor never trains on official rows.

## 7. Simulator prerequisites

Nothing is trained until these hold. The list and its evidence are in `V10_SIM_REVIEW.md` section 8.

1. The demonstrated mismatches (D1–D5, coordinate rounding, and `_map` kept out of every policy input) are fixed, each with a regression test built from official rows.
2. Each text discrepancy (T1–T9) is implemented behind a named flag that defaults to the official text.
3. **Rule randomization.** Any flag that cannot be verified from a trace is sampled per match: the official-text behaviour with probability 0.8, the legacy behaviour with 0.2 (*initial*). A policy trained this way cannot rely on either reading. Validation reports place per variant; a candidate whose place moves by more than 0.05 between variants is rule-sensitive and is not promoted.
4. A map generator that follows the documented thresholds and clearing rules, checked against the recorded maps in distribution. Training uses generated maps only.
5. **Exploit counters** logged every iteration: learner kills on tanks within 3 ticks of respawn; ticks spent on a rival's spawn cell; pickups taken on the first tick they are visible; boosted ticks with more than one turn; bombs placed. A counter that climbs while place improves is investigated before the run continues.
6. The replay differential check is restored on a hashed corpus and extended to per-seat observations.

## 8. Validation splits and leakage controls

All splits are new. Nothing below reuses a consumed stream or an earlier holdout as if it were untouched.

| Axis | Train | Dev (tuning, reusable) | Validation (checkpoint choice) | Test (once per preregistered candidate) |
| --- | --- | --- | --- | --- |
| Match seeds | A namespace of its own | New stream, to be registered | New stream, to be registered | New stream, to be registered and consumed |
| Maps | Generated only | Generated, dev seeds | 16 of the 32 recorded maps | The other 16, the 4 maps from the exports (where not already among the 32), and maps from replays fetched after the lock |
| Opponents | League and anchors | Same | Same, plus `ambusher` and `edge` | Held-out set: `ambusher`, `edge`, one league agent from an independent training seed, and any clones built from post-lock exports |
| Rule flags | Randomized | Randomized | Each variant reported | Each variant reported |

- The 32 recorded maps are split by the parity of their rank in sorted sha256 of the map text. The split, the stream bases and the held-out opponent hashes go into one lock file committed before the first v10 match. Streams are added to `docs/tank/SEED_REGISTRY.json` at that time; this proposal reserves none.
- Recorded maps are never trained on. The live game does not repeat maps, so memorizing them has no value and would hide a generalization gap.
- Hyperparameters see dev only. Checkpoints are chosen on validation only. Test is run once per candidate under a preregistration in the existing `docs/tank/EVALUATION.md` form, with the same paired estimator: one seed is one table played in 4 rotations, candidate and reference in the same seat.
- **Top-1 rows.** The 12 holdout jobs of the earlier study have been looked at and are treated as seen. Any model fitted to top-1 rows gets a new job-level split by a creation-time cutoff written in the lock file, with the later jobs as holdout.
- **Pool calibration.** Before an offline place is read as strength, the evaluation mixture must put the anchors with known live records in their live order and bring sc45's mean place within 0.3 of its live 2.46 (*initial tolerance*). Until it does, offline results are reported as "against the pool" only.
- **Live.** The only real test. A v10 candidate would enter through the TEST slot under a rule locked before the window, as the repository already does. That is a decision for Jacky and PA.
- Every run is reported, including failed ones. No best-of-N without a selection split.

Expected sample sizes (*estimate*): the paired per-seed standard deviation was 0.33 for sc51 against sc45, two nearly identical bots. A learned policy will differ more; assuming 0.7, a standard error of 0.02 needs about 1,200 seeds, or 4,800 matches per arm. At 0.30 s per match that is under half an hour per arm on one core.

## 9. Stages, ablations and stop criteria

Each stage has a budget and a gate. A stage that misses its gate stops and is written up. Budgets are not extended without a new preregistration.

**Stage 0. Simulator and plumbing (no GPU).** Section 7 items 1–6; the JS front end; the Node training bridge; the QuickJS budget harness; the host benchmark of section 10.
Gate G0: zero mismatches of the D-class probes on every own-seat export available; front end runs on every official observation with no exception; CPU gate of section 11 passes with random weights; benchmark recorded.

**Stage 1. Can it represent and can it learn (at most 10⁸ decisions, about 2 GPU-hours, *estimate*).**
- Capacity probe: fit the actor by supervised learning to sc45's decisions generated in the simulator, then play it. Gate: paired place against sc45 within +0.15 on dev. A miss means the options or features cannot express competent play; fix them, or move to the distillation fallback, before any RL.
- Learning probe from scratch: Gate: mean place below 2.3 in tables of one learner and three `controller` bots, 200 dev seeds, within 5×10⁷ decisions. A miss stops the run for diagnosis.
- The capacity-probe weights are discarded. They do not initialize Stage 2.

**Stage 2. Main run (at most 2×10⁹ decisions or 48 GPU-hours, whichever comes first, *estimate of sufficiency: unknown*).**
Gate G2, on validation, at two checkpoints at least 10% of the run apart: paired place against sc45 with one-sided 95% upper bound below 0 on the calibrated mixture; the same comparison on tables of held-out opponents with upper bound below +0.05; rule-variant spread within 0.05; exploit counters flat; CPU gate passes on the exported file.
Stop early if validation place has not improved over three consecutive evaluations spanning 3×10⁸ decisions.

**Stage 3. Ablations.** One factor each, preregistered, same budget per arm (*initial* 3×10⁸ decisions, about 7 hours each on the estimates of section 10), judged on validation:

| Ablation | Question |
| --- | --- |
| Full-state critic vs actor-input critic | Is the privileged critic worth its GPU time? |
| Option scoring vs flat primitive heads | Is the option representation the reason it learns? |
| Score potential vs terminal place only | Is the potential needed, and does it bias anything? |
| Belief features off; small GRU (32 units) on | Is hand-kept memory enough? |
| Self-play only; anchors only; full league | What does each opponent source contribute against held-out opponents? |
| Loadout fixed to each of the five | Which loadout, measured rather than assumed? |
| One-step plans vs longer queues in quiet states | Does polling rate matter for place, and what does it cost in CPU? |
| Rule randomization on vs text-only | Does robustness to rule variants cost place? |
| Scratch vs sc45-kickstarted | Only if Stage 1's learning probe fails. Declared now so it is not a post-hoc rescue. |

**Stage 4. Confirm and hand over.** One preregistered test-split run of the chosen checkpoint against sc45. Then the export checks of section 11. Then a written handover to PA with the proposed TEST-slot rule. v10 work stops there until Jacky decides.

**Failure signs that end the line, not just a stage.** The small actor cannot fit sc45 even after the distillation fallback. Validation gains exist only under one rule variant. Gains against the pool vanish against held-out opponents twice.

## 10. One RTX 4080: assumptions and how to measure them

Assumptions (*none measured on the target host*): 16 GB of GPU memory; a desktop CPU with 8–16 cores; 32 GB of RAM. I do not know the host's CPU.

Where time goes (*estimates*):

- **Rollouts, CPU.** On the review VM the raw engine runs about 15,000 ticks/s per core, and four JS bots through the bridge run about 2,500 ticks/s per process. With about 1.3–1.5 decisions per tick across four seats, that suggests 2,500–3,500 learner decisions per second per process, and 30,000–40,000 on 12 processes.
- **Learner, GPU.** The actor is trivial. The critic at 4 blocks × 32 channels is about 33M multiply-adds per sample forward; 262,144 samples × 3 epochs should take on the order of 10–20 s. A 6-block, 64-channel critic would be about 6× that and would make the GPU the bottleneck.
- **Net.** An iteration of 262,144 decisions is then 7–9 s of rollouts plus 10–20 s of learning: 9,000–15,000 decisions per second, or 0.8–1.3×10⁹ per day. Stage 2's caps (2×10⁹ decisions, 48 GPU-hours) are then about the same size. On these figures the learner is more than half of an iteration, so the sizing rule below would already shrink the critic or its epochs. That is why it is measured first.

How to measure, before Stage 1, into one `bench.json` on the train branch:

1. decisions per second per process at 1, 2, 4, 8, … processes up to the core count, with the real front end;
2. the share of wall time in engine, observation building, bridge, and JS;
3. critic samples per second at minibatch 4,096, 16,384, 65,536, with mixed precision, and peak GPU memory;
4. wall time of one full iteration split into rollout and learner.

Sizing rule: choose the largest critic for which the learner takes at most half of an iteration. If rollouts are below 10,000 decisions per second in total, profile observation building first (36% of raw engine time on the review VM) before considering a compiled engine. A compiled port is not part of this plan; if it is ever done it needs a differential fuzz against the Python engine with zero mismatches over at least 10⁶ ticks.

## 11. Train, evaluate, export, run officially

1. **Train** on `train/tank-v10`, source in `tank/v10/`, per `docs/RULES.md` rules 7–9. Logs every 100 rounds, version on the first line.
2. **Evaluate** with the existing paired estimator on the splits of section 8.
3. **Export.** The deployed file is `agent.js` with the weights embedded and sampling switched to the deployment rule. The deployment rule (argmax, or sampling at a temperature through the seat's seeded `Math.random`) is chosen on validation.
4. **Export gates**, all recorded as JSON:
   - same actions as the training-time front end on at least 20,000 recorded observations, including every official export observation available (the code is shared, so this checks the weight encoding and the QuickJS/Node difference);
   - under pip `quickjs`, over at least 24 matches: projected seat CPU at 600 calls × 4.8 at most 5.0 s; slowest call × 4.8 at most 50 ms; init × 4.8 at most 1.0 s; source at most 2 MiB; no throws;
   - a fault-injection run (truncated observations, missing keys) returns a legal packet every time.
5. **Official runtime.** Nothing is submitted by this plan. If Stage 4 passes, PA and Jacky decide on a TEST tip under a rule locked before the window. MAIN changes only through the repository's existing tip rules.

## 12. Uncertainties

| Uncertainty | Why it matters | What the plan does about it |
| --- | --- | --- |
| Simulator against the live engine | A learner exploits errors | Fixes first, rule randomization, exploit counters, per-variant reporting |
| Strength of the live field above 3,000 | The pool is far weaker | Pool calibration; league self-play; optional clones; the TEST slot as the real test |
| Whether a 64-unit option scorer has enough capacity | It is sized by CPU, not by need | Stage 1 capacity probe; distillation fallback |
| Whether learning from zero gets off the ground | No shaping beyond the score | Stage 1 learning probe; kickstart ablation declared in advance |
| Platform CPU factor | A forfeit is last place | Half-budget margin; optional approved TEST probe |
| Four-player free-for-all | Self-play has no convergence guarantee; kingmaking exists | League diversity; held-out opponents; no claim of equilibrium |
| The live field changes | A fixed pool goes stale | Calibration is repeated before each confirmatory run |
| Sample budget | 2×10⁹ decisions may be too few or far too many | Gates at fixed budgets; stop rules |

## 13. Next steps, in order

1. Jacky and PA accept, change or reject this proposal.
2. If accepted: open `train/tank-v10`; do Stage 0 (simulator fixes with tests, flags, generator, front end, bridge, budget harness, host benchmark).
3. Write and commit the lock file of section 8 and register the seed streams.
4. Stage 1 probes, then Stage 2 only if both pass.

Not done here, by instruction: no implementation, no training, no seed reservation, no submission.
