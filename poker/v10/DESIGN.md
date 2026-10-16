# poker-v10 design

Not the tip. The engine, features, trunk, and size map are continuous-v1 (`poker/v9nn/DESIGN.md`). This file is the part that changed: who sits, how credit is assigned, and which snapshots are allowed into the frozen pool.

## Table

rsi-poker-4.1 / poker-4-cash. Blinds 50/100, no ante, 6 seats (BTN / SB / BB / UTG / HJ / CO), stack **10,000 reset every hand**. Chip delta is zero-sum. Logged mbb/hand = delta / 100 × 1000 = delta / 10. The optimizer sees delta / `--reward-scale` (default 1000).

All-in is legal whenever the actor still has chips, including `canRaise: false`. The raise class is on only when a sized total exists in `[minRaiseTo, maxRaiseTo - 1]`.

## Continuous raise head

Unchanged from continuous-v1, and it is the only raise head on the learnable nets.

Classes: fold, check/call, raise, all-in. Given raise, latent `z` maps to a legal street total. `z = 0` is 1× pot inside that interval (preflop unopened: 350). Greedy and the exported `act` use `z = μ`. Training samples

```
π_b(class) = (1-ε) softmax(logits / T) + ε uniform(legal)
z ~ (1-ε) N(μ, σ T) + ε N(0, 1.5)     # only if the class is raise
log π_b = log π_b(class) + 1[raise] log π_b(z)
```

Illegal class probabilities are multiplied by the mask and renormalized, so they are exactly 0 before the multinomial. `latent_to_chips` clamps into `[minRaiseTo, maxRaiseTo - 1]`. Either failure aborts the run.

The discrete 0.5 / 1 / 2 pot buckets are not sampled by a learnable net. They exist only inside `FrozenDiscreteActor`, to turn a 6-logit TEST v1 checkpoint into a legal street total:

```
t = int(curbet + frac * (pot + toCall));  t = max(t, minRaiseTo);  legal if t < maxRaiseTo
```

`curbet` is `me.bet + toCall` on a spot where `canRaise` is true.

Params stay **98,567** (value head included) and the export stays **98,310** weights. Same 120 → 256 → 256 trunk.

## Who sits

A **pair** is the unit of seating.

- 6 learnable slots: net 0..5, each exactly once.
- 6 frozen slots: drawn with replacement from the pool, weights below.
- Shuffle the 12 slots. First 6 are table A, second 6 are table B. Both play lockstep with the other pairs in the iteration.

A table is not always 3 learnable and 3 frozen. Across the pair the per-bot count is exact.

Frozen pool, when the files exist:

| Id | Source |
| --- | --- |
| `h1v7` | Python port of the agx version 7 rule chart (H1-v7). Always available unless `--no-rule`. |
| `v8` | `net1_h1440000` `.pt` if present, else the export `.js` (weights rounded to 6 significant digits). |
| `discrete_v1` | `net4_h14000` 6-way `.pt` if present. |
| `best:<file>` | Up to 3 eligible snapshots of this run, highest greedy self-play mbb. Empty until something passes the spike gate. |

Frozen nets play greedy. The rule bot is deterministic. Only learnable seats are stored for the update.

## Counters

`--hands` is table-hands, rounded down to an even number so the run ends on a pair boundary.

| Quantity | Formula | Full budget |
| --- | --- | --- |
| table-hands | `--hands` | 20,000,000 |
| pairs | table-hands / 2 | 10,000,000 |
| seat-hands per learnable bot | table-hands / 2 | 10,000,000 |
| learnable seat-hands | 6 × table-hands / 2 | 60,000,000 |
| frozen seat-hands | 6 × table-hands / 2 | 60,000,000 |

“6 bots × 10M seat-hands” is 60M learnable seat-hands. Divided by 3 learnable seats per table on average, that is 20M table-hands. The per-bot figure does not depend on the 3-and-3 split: each bot is seated once per pair, so seat-hands per bot = table-hands / 2 exactly.

Annealing (learning rate, entropy, temperature, ε) uses `table_hands / --hands`. A 400-hand smoke is not a prefix of the 20M schedule.

## PFSP

For each frozen id, every learnable seat that shared a table with it adds one sample (two copies of the same id count once):

```
loss_rate = fraction of those samples with chip delta < 0
mean_mbb  = mean of delta/10
raw       = pfsp_floor + loss_rate + max(0, -mean_mbb) / pfsp_mbb_scale
weight    = raw ** pfsp_power          # unseen (0 hands) uses weight 1
```

Defaults: floor 0.05, power 1, mbb scale 100. An opponent the learners lose to, or that they lose mbb against, is drawn more often. Sampling is with replacement, so one hard opponent can fill several of the six frozen seats.

## GAE(λ) and clipped PPO

A learnable seat’s decisions in one hand are `t = 0 .. T-1`. Reward is 0 until the last decision, which receives `delta / reward_scale`. The value after the hand is 0.

```
δ_t = r_t + γ V_{t+1} - V_t
A_t = δ_t + (γ λ) δ_{t+1} + ...          # V_T = 0
R_t = A_t + V_t
```

Defaults: γ = 1 (the episode is the hand; the score is the terminal chip delta), λ = 0.95. Advantages are standardized inside each net’s update. The behavior log-prob stored at sample time is `log π_old`. The new log-prob uses the current weights and the temperature and ε that sample was drawn with.

```
ratio = exp(clamp(log π - log π_old, -20, 20))
L_clip = -mean( min(ratio A, clip(ratio, 1-ε, 1+ε) A) )
L = L_clip + vcoef (V - R)^2 - ent_coef H
```

The log-ratio clamp is a numeric guard. ε ≈ 0.2 is the PPO clip. `H` is the masked class entropy plus half the Gaussian size entropy, with the class probability of raising detached so the bonus does not pay the net just for opening the raise class. Defaults match continuous-v1’s scale: AdamW 3e-4 → 3e-5, entropy coef 0.02 → 0.002, temperature 1.3 → 1.0, ε 0.15 → 0.01, value coef 0.5, grad clip 1, `--ppo-epochs 3`.

## Pick gate

Best-3 per net is ranked by greedy fixed-deal self-play mbb (argmax class, `z = μ`, ε = 0), same family of score as the +223 at 5k trap.

A score is **flagged** and not written into `snapshots/` (and therefore not loaded as a frozen opponent) when:

- `table_hands < --spike-min-hands` (default 50,000), or
- `mbb > --spike-mbb` (default 80) and `table_hands < --spike-mature-hands` (default 200,000).

The flag, the score, and the baseline means are appended to `flagged_spikes` inside `best3.json`. The same eval also reports greedy mbb of learnable seats vs v8, vs H1-v7, and vs discrete v1. Those baseline numbers are printed. They are not the sort key.

`latest.pt` is a resume file (`arch=poker-v10`). It is not a tip. `gaussian_net0.pt` / `export_net0.pt` exist so `--check` can run before any snapshot is eligible.
