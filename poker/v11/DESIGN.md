# poker-v11 design

Not the tip. MAIN v10 (`net3_h505000`) stays live. This file is the train paradigm on `train/poker-v11`.

## v11 in one paragraph

v11 keeps the v10 learner and the v10 reward term for term (GRU H = 128, R1–R3, aux, terminal chip delta, γ = 1, λ = 0.95, PPO clip 0.2, explore schedule, `fold_dist_abort`). It changes what is **around** the loop, per [docs/poker/PLAN_v11_pretrain_2026-10-31.md](../../docs/poker/PLAN_v11_pretrain_2026-10-31.md) (on the docs branch, PR #109):

| ID | Change | Where |
| --- | --- | --- |
| V11-M1 | `poker/v11`, `arch=poker-v11`; a v10 `latest.pt` does not resume | `train.py` |
| V11-M2 | Snapshots are picked by a duplicate panel paired against MAIN v10, ranked by confirm LCB90 (section *Pick: duplicate panel*) | `panel_eval.py`, `train.py::panel_eval` |
| V11-M3 | MAIN v10 `v10_live` pinned in the frozen pool; `best:` refreshes from the confirmed league | `train.py`, `frozen/` |
| V11-M4 | mbb = delta × 10 (v10 logged delta / 10); `--pfsp-mbb-scale` 100 → 10,000, so PFSP weights are unchanged | `reward_xform.py`, `league.py` |
| V11-M5 | Premium (QQ+/AK) first-action folds = 0 on the **composite** panels, or no `best:` entry. Diagnostic folds are reported and do not veto. Not a tip | `panel_eval.py::split_fold_gates` |
| V11-M6 | `train.log` (first line names the version), `eval.csv` every 1,000 hands, `panel.csv` | `train.py` |
| V11-M7 | `--adv-norm running`; pilot arms in `pilot_m7.sbatch`, read with `pilot_compare.py` | `train.py`, `pilot_*` |
| V11-O1 | `--init-from v10mix` (opt-in, pilot arm A3 only) | `train.py`, `init/` |

The optimizer sees the same reward as v10. Every v11 change is in selection, the pool, sample size, or logging. The v10 sections below are kept and edited where v11 differs.

## Amendment B (train code, no tip)

Pointer only. The locked INTENT is the parent `docs/poker/INTENT_v11.md` plus Amendment B §5b (Jacky GO 2026-11-04; DIG #113 @ `d38db85`; REVIEW #115). Docs land is separate. This tree:

- Pool `best:` admits a confirm with 0 composite premium folds even when `discrete_v1x5` (or other diag-only) folds are above 0. One composite-panel fold rejects. The tip fold check is the same composite count and does not export.
- Composite is the plain mean of h1v7x5, v8x5, v10x5, mixed5, and esc5x5. No war-weights. `v10x5` is not dropped on a fresh Spearman of 0.40 at n=4.
- Escalator PFSP floor is 0.20, cap 1.50, `--pfsp-power` 1, `--pfsp-mbb-scale` 10000. The floor does not pin a raw weight that is already above 0.20.
- Soft size/SPR is not implemented. `--reward-cap-bb`, `--spr-jam-cap-bb`, and `--heat-fold-bias` stay 0. `--size-aux-coef` stays 0.03.
- Do not `RESUME=1` a pilot 2M `latest.pt` into `--hands 20000000`. A longer run is a fresh `--out`.
- `f111a25` double-appended `panel.csv` / `eval.csv`. Readers dedupe (`panel_eval.dedupe_appended_csv`) or use `db56e74` before any re-rank. Do not invent snapshot paths for nets that were only inside `latest.pt`.

## v10 background

## Why / what

**Why.** PR #91 stopped a foldbot with heat, explore floors, and `fold_dist_abort`, and left the GAE geometry that made fold safest: mild fold value, a heat nudge toward fold/call, and a heavy clamp on continues.

**What.** One GRU layer (H = 128) plus GELU replaces the ReLU MLP. Ordinary fold is −0.02 GAE, a free-check fold is −0.20, a check is +0.01, and raise/call credit is the raw chip delta through GAE. Clamps default off. Heat defaults off. `fold_dist_abort` and the explore floors stay. The JS tip recomputes the decision sequence from the hand history. Old MLP checkpoints do not load.

The earlier anti-war note [docs/poker/DESIGN_v10_anti_allin_war.md](../../docs/poker/DESIGN_v10_anti_allin_war.md) is historical and is not in this branch. Thresholds below are train config, not a posted tip.

## Table

rsi-poker-4.1 / poker-4-cash. Blinds 50/100, no ante, 6 seats (BTN / SB / BB / UTG / HJ / CO), stack **10,000 reset every hand**. Chip delta is zero-sum. Logged mbb/hand = delta / 100 × 1000 = **delta × 10** (platform mbb; v10 wrote delta / 10, 100× too small). The optimizer sees delta / `--reward-scale` (default 1000).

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

Learnable trunk is one `nn.GRU` (120 → 128, `num_layers=1`), then `Linear(128→128)` and `GELU`, then the heads. Params are **113,415** with the value head. The export inlines the GRU, the projection, and the policy/size heads, and leaves the value head out. A Gaussian init export measured **1163 KiB** (source cap 4096 KiB) and act mean 0.159 ms / worst 6.677 ms on 718 views, inside the 20 ms / 50 ms production gates, so H stays 128. There is no second recurrent layer and no ReLU in this trunk. `ContinuousMLP` exists only so frozen MAIN v8 can sit in the pool.

Each `act(view)` rebuilds hero's 120-d decisions from `view.actions` and the current public cards, starting at h = 0. Training carries h inside `play_tables` and drops it when that call returns, which is one hand. The two sequences match.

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
| `v10_live` | **MAIN v10** `net3_h505000` (`frozen/v10_live_net3_h505000.pt`). Pinned for the whole run; a missing file stops the trainer. |
| `best:<file>` | The global top-3 confirmed snapshots of this run by confirm LCB90 (section *Pick: duplicate panel*). Empty until one is confirmed after `--spike-min-hands`. |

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

Annealing (learning rate, entropy, temperature, ε, and the heat-fold bias) uses `table_hands / --hands`. A 400-hand smoke is not a prefix of the 20M schedule.

## PFSP

For each frozen id, every learnable seat that shared a table with it adds one sample (two copies of the same id count once):

```
loss_rate = fraction of those samples with chip delta < 0
mean_mbb  = mean of delta × 10           # platform mbb
raw       = pfsp_floor + loss_rate + max(0, -mean_mbb) / pfsp_mbb_scale
weight    = raw ** pfsp_power          # unseen (0 hands) uses weight 1
```

Defaults: floor 0.05, power 1, mbb scale **10,000** (v10: 100 on the 100×-small mbb; `test_v11.py` replays the final v10 PFSP table and gets the same weights to 1e-12). An opponent the learners lose to, or that they lose mbb against, is drawn more often. Sampling is with replacement, so one hard opponent can fill several of the six frozen seats.

## GAE(λ) and clipped PPO

A learnable seat’s decisions in one hand are `t = 0 .. T-1`. The GRU starts at h = 0 for that hand. Step t gets R1, R2, or R3 when that action was a fold or a check, plus any narrow aux bonus. The last decision also receives `train_delta / reward_scale`. With the default caps, `train_delta` is the raw chip delta. The value after the hand is 0. The full delta is not written onto t = 0 as well.

```
δ_t = r_t + γ V_{t+1} - V_t
A_t = δ_t + (γ λ) δ_{t+1} + ...          # V_T = 0
R_t = A_t + V_t
```

Defaults: γ = 1 (the episode is the hand; the score is the terminal chip delta), λ = 0.95. Advantages are standardized inside each net’s update (`--adv-norm batch`, the v10 rule; ≈ 18 decisions per net per update at `--tables 8 --accum 4`). `--adv-norm running` instead uses a per-net EMA of E[A] and E[A²] (β = `--adv-beta` 0.99, bias-corrected) across updates. Which one, and whether `--tables 128 --accum 16` (≈ 1,165 decisions per update) is better, is the V11-M7 pilot. The behavior log-prob stored at sample time is `log π_old`. The new log-prob uses the current weights and the temperature and ε that sample was drawn with.

```
ratio = exp(clamp(log π - log π_old, -20, 20))
L_clip = -mean( min(ratio A, clip(ratio, 1-ε, 1+ε) A) )
L = L_clip + vcoef (V - R)^2 - ent_coef H
```

The log-ratio clamp is a numeric guard. ε ≈ 0.2 is the PPO clip. `H` is the masked class entropy plus half the Gaussian size entropy, with the class probability of raising detached so the bonus does not pay the net just for opening the raise class. Defaults: AdamW 3e-4 → 3e-5, entropy coef 0.02 → 0.008, temperature 1.3 → 1.0, ε 0.15 → 0.05, value coef 0.5, grad clip 1, `--ppo-epochs 3`. The entropy and ε ends are residual explore floors (the previous ends were 0.002 and 0.01). Temperature still ends at 1.0. Fold mass does not add a further entropy bonus.

## Pick: duplicate panel (V11-M2, M5)

Every `--panel-every` (250,000) table-hands, and once after the last update:

1. **Deals.** A panel is `<id>x5` (five copies of one opponent) or `mixed5` (five distinct ids drawn per deal from h1v7, esc3, esc4, esc5, v8, discrete_v1). Each deal is replayed 6 times with the candidate rotated through every seat; every actor is greedy, so the deal is the only noise and it is shared.
2. **Paired score.** On panel p, candidate c's per-deal score is `mean over 6 rotations of delta × 10` minus MAIN v10's on the same deals. `mbb_p` and `se_p` are the mean and SE of that per-deal difference.
3. **Composite.** `C = mean_p mbb_p` over `--panels` (h1v7x5, v8x5, v10x5, mixed5, esc5x5), equal weight, no war coefficient. `SE_C = sqrt(Σ se_p²) / P` (panels use independent deals), `LCB90 = C − 1.645 SE_C`. That LCB ranks the league. It is not a tip.
4. **Screen.** All 6 nets at `--panel-screen-deals` 500 per panel on **fresh** seeds (`--panel-seed + 7919·eval + j`).
5. **Confirm.** Up to `--confirm-max` 2 nets with `C_screen + 2 SE_screen ≥` the k-th confirmed LCB90 (or any while fewer than k are confirmed), no screen premium fold, and `table_hands ≥ --spike-min-hands`, are re-scored at `--panel-confirm-deals` 3,000 on the **fixed** confirm seeds (`--confirm-seed + j`, disjoint from every screen seed). Confirm scores are comparable across the run. Diagnostics (`--diag-panels` discrete_v1x5, esc3x5, esc4x5 at 1,000 deals) are scored and reported, never in C, and do not veto `best:`. esc5x5 is a composite panel. The final eval confirms all 6 nets.
6. **Gate (M5, Amendment B1).** A confirmed snapshot enters `best:` only with **0 premium (QQ+/AK) first-action folds on the composite panels**. One composite-panel fold rejects. Folds on diagnostic panels do not. The tip-side fold check is that same composite count. Passing it does not export. VPIP, PFR, committed-per-VPIP, premium count, and mbb from committed vs other hands are written to `panel.csv` and `best3.json`, not gated.
7. **League.** Global top-k (`--keep` 3) by confirm LCB90 (`league.py::league_insert`). Entering saves `snapshots/netK_h<hands>_lcb<LCB90>.pt`; an evicted snapshot's file is removed. Per-deal confirm arrays are kept in `panel/confirm_e<eval>_net<K>_h<hands>.npz`, MAIN v10's in `panel/ref_confirm.npz`.

Cost at the defaults, measured 3,487 hands/s on one CPU core when the composite was four panels: a screen is now 7 × 5 × 3,000 = 105,000 hands and a confirm is 5 × 18,000 + 3 × 6,000 = 108,000 hands per net. `--panel-workers N` splits the work over N subprocesses (results bit-identical, tested).

Removed from v10: the 200-hand `Random(777)` self-play best3 key, the 60-hand baselines, and the spike gate (`--spike-mbb`, `--spike-mature-hands`). Why: that key's rank correlation with a 3,000-deal duplicate panel was 0.02–0.17, while the panel replicates at Spearman 0.96–0.98 (docs/poker/traces/pretrain_2026-10-31/panel_stability.json).

`latest.pt` is a resume file (`arch=poker-v11`, with `league`, `panel_state`, `adv_stats`). It is not a tip. `gaussian_net0.pt` / `export_net0.pt` exist so `--check` can run before any snapshot is eligible.

## Train-only cuts

Strategy, the v8 rows, and the premium-protect rule are in the Expert note above (PR #61, `dev` `df437b7`). This section is only how the trainer applies that lock. It does not add a match score.

No match-standing. `play_hand` resets every stack to 10,000. The 120-d vector has no cumulative net, score, or rank, and these cuts do not add one. `--feat-bump` must stay 0. Resume refuses any other `feat_bump`, any other `d_in`, or an `fc1` width other than 120. A missing `feat_bump` on an older v10 file is treated as 0.

True mbb is always raw chip delta × 10. PFSP `observe_table`, `roll_mbb`, and the duplicate panels use that raw delta. The winsorize, the heat nudge, and the aux bonuses touch the GAE target and the PPO loss only.

| | Tip, logs, PFSP, panels | Train only |
| --- | --- | --- |
| Reward | raw delta, mbb = delta × 10 | R1–R3 on the step, raw chips `/ --reward-scale` on the last step. Caps default off |
| Features | 120-d continuous-v1, `--feat-bump 0` | same vector. The GRU sees that sequence. Heat labels are not features |
| Size map | `latent_to_chips` unchanged (`z = 0` is 1× pot) | aux on the size mean when a taken postflop raise is under `--min-post-potfrac` |
| Heat | not in exported `act` | default off. `heat_fold_loss` is added only when `--heat-fold-bias` > 0 |
| Premiums | n/a | AA/KK/QQ: heat nudge is 0, winsorize skipped |
| Opponents | best: (confirmed league), v8, discrete v1, H1-v7, MAIN v10 (pinned) | esc3 / esc4 / esc5 added |

### Reward clamp

`reward_xform.py`. AA/KK/QQ return the raw delta, so a monster stack-off is not the hand that gets shrunk. That is the premium-protect in the Expert note §3: AA/KK/QQ stay the aggressors. KQs and weaker still take the cap. Those are the dominated continues the note tells the heat gate to cool.

For every other seat:

Defaults are off (`--reward-cap-bb 0`, `--spr-jam-cap-bb 0`), so the terminal GAE target is the raw chip delta. The winsorize is still in `train_chip_delta` for an explicit opt-in:

- `--reward-cap-bb` (default 0) clamps the GAE chip target to ± that many bb when it is positive. bb = 100 chips.
- `--spr-jam-cap-bb` (default 0) tightens the cap when the hand shipped an all-in and that seat's effective SPR at the jam decision is above `--spr-jam-thr` (default 6). Effective SPR is min(hero stack, largest non-folded opponent stack) / pot. The sign is kept. Deeper SPR does not shrink the cap further.

`train_cap_hit` counts learnable seat-hands whose GAE target differed from the raw delta. `roll_mbb_train` is the same rolling window on the clamped chips. It is a sanity column. It is not the score.

### Heat

Packed at trajectory time from actions already on the view: `pf_raise_n`, `st_raise_n`, `pot_commit`, `facing_heat`. `facing_heat` is preflop and `pf_raise_n >= 2` (the next raise is a 4bet). One open is a 3bet spot and is not heat. There is no extra penalty on the 3bet itself. Cooling light 3bets is this nudge plus the escalators, which is cuts 2 and 3 in the Expert note.

`--heat-fold-bias` defaults to **0**. `heat_fold_loss` is not added, and `heat_spots` stays 0. That replaces the old 0.15 → 0.03 anneal as the anti-war tool. The helper `heat_fold_bias(frac)` is still `lin(heat0, heat1, frac)` with end default 0.03, so an explicit positive start still anneals toward 0.03 and a zero end is refused while the nudge is on. The bias does not increase mid-run. Illegal classes stay at −1e9. A row is skipped unless both a passive class and an aggressive class are legal. AA/KK/QQ are not in the gap. The sampler is unchanged, so export `act` does not add the bias.

### Escalators

`escalators.py`. Frozen `RuleActor`s on the same mask path as H1-v7. `--escalators 1` (default) seats them. `--no-escalators` removes them. best3, v8, discrete v1, and H1-v7 stay.

- esc3, facing one open: 28% raise to about 3× the open, the next 18% call, else fold.
- esc4, facing a 3bet: 8% jam, 10% raise to about 3× the 3bet, 4% call, else fold. The 18% 4bet is the size-mix near the field 4bet-vs-3bet rate the Expert note cites. It is not an always-jam.
- esc5: 30% 3bet of opens so it is in the hand, then facing a 4bet 45% jam else fold. No call.

QQ+ on these scripts take the aggressive branch. That is the frozen seat holding a monster. It is not a change to the learnable gate. KQs is not QQ+ and can fold.

PFSP prior: an unseen escalator weighs `--escalator-floor` (default 0.20) instead of the usual unseen weight 1. After it has hands, weight is clamped to `[floor, --escalator-cap]` (default cap 1.50). The floor is the early prior and the later minimum. A raw weight already above 0.20 is not pinned to the floor. `--pfsp-power` stays 1 and `--pfsp-mbb-scale` stays 10,000. The clamp is esc3/esc4/esc5 only. The cap is what stops a hot escalator filling all six frozen seats while the rest of the pool is still near weight 1.

### Aux

`--size-aux-coef`, `--checkback-bonus`, and `--calldown-bonus` must sit in [0, 0.05]. Each anneals linearly from the flag to one fifth of the flag across `table_hands / --hands`. A heat bias, only when the start flag is positive, anneals on its own line toward the 0.03 end across that same `frac`.

R1–R3 are fixed GAE-unit constants, not part of that anneal. R1 is −0.02 on an ordinary fold. R2 is −0.20 on a fold when `toCall` is 0 and check is legal, and R1 is not added on top. R3 is +0.01 on a check. `|R2| = 10 × |R1|` and `|R3| = 0.5 × |R1|`. A call, raise, or all-in gets none of these. The check-back and call-down bonuses above are unchanged narrow aux on top of that.

- `--min-post-potfrac` 0.25 and `--size-aux-coef` 0.03. A taken postflop raise under that fraction pushes the size mean up toward 0, the 1× pot anchor. `latent_to_chips` is not edited. `post_potfrac_p50` is the median pot fraction of learnable postflop raises in the log window.
- `--checkback-bonus` 0.02, on that decision only, and only when the seat checks with all of: postflop, toCall = 0, in position among seats that can still act, three or more players not folded, effective SPR above `--spr-jam-thr`, weak-made (high card, or one pair that is not top pair, from the same `made()` the features use). Not a blanket check. An overpair is not paid to check. `checkback_rate` is checks / those spots.
- `--calldown-bonus` 0.02 when the seat calls a postflop bet with made category at least a pair. `call_facing_bet_rate` is those calls / those spots.

`premium_allin_rate` and `premium_raise_rate` are AA/KK/QQ decisions that jammed or sized-raised, over AA/KK/QQ decisions. They are the smoke check that the strength gate did not turn monsters into folders.

An illegal action still aborts the run. The end-of-run check still requires `illegal == 0`.

### Fold-dist abort

After `table_hands >= 5_000_000`, if the rolling action mass the train log already prints has `dist[f] >= 0.85` for 3 consecutive log windows, the run stops fail-closed. `stop_reason=fold_dist_abort`, the process exits non-zero, and the live nets are not promoted. Checkpoints already on disk stay. `latest.pt` is written with `tippable` false so a later `--resume` is refused. `export_net0.pt` is not written on that path. Salvage stays with the last pre-abort best3 snapshot. A window under 5M hands, a fold mass of 0.84, or a fold mass of 0.50 does not stop the run. One hot window is not enough: the streak resets when a window falls under 0.85.

```bash
python train.py --hands 20000000 --seats 6 --device cuda --out runs/full_4080_v10_10m_cuts
```

The older `--out runs/full_4080_v10_10m` line is this same trainer. The cuts ride the defaults.
