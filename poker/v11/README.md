# poker-v10 — league, GAE/PPO, GRU trunk

Offline trainer for Jacky's compute node. **Not a tip.** Does not replace `poker/runscript.js`, does not post to agx.cool, and does not move MAIN or TEST. MAIN v9 stays the live tip.

## Why

PR #91 fail-closed a foldbot with a heat anneal, higher explore floors, and `fold_dist_abort`. The local GAE still made fold the safest action: a mild fold value, a heat nudge toward fold/call, and a heavy clamp on continues. This revision changes that credit assignment and gives the policy one recurrent layer, so a multi-street hand is state instead of a deeper feed-forward stack. Heat is no longer the anti-war tool.

## What

- **Trunk.** Single-layer GRU, hidden 128, then `Linear(128→128) → GELU` and the same heads (4-way class, size μ/log σ, value). Input stays the 120-d continuous-v1 vector. `--feat-bump` stays 0. Hidden state resets at every hand boundary. There is no cross-hand state on the tip path.
- **Step rewards, in GAE units** (`--reward-scale 1000`, so 1 bb = 0.1). Ordinary fold **−0.02**. Free-check fold (`toCall = 0` and check is legal) **−0.20**. Check **+0.01**. Raise, reraise, and call keep the raw chip delta through the existing GAE (γ = 1, λ = 0.95). The chip delta is added on the last decision only.
- **Clamp off.** `--reward-cap-bb` and `--spr-jam-cap-bb` default to 0. Logged `roll_mbb` is always the raw chip delta / 10. The fold and check constants are not added to it.
- **Heat off.** `--heat-fold-bias` defaults to 0, and `heat_fold_loss` is not added. A positive bias is an opt-in leftover, not the war fix.
- **Kept.** `fold_dist_abort` at 5M table-hands, fold mass ≥ 0.85, K = 3. Explore floors `ent1 = 0.008`, `eps1 = 0.05`, `temp1 = 1.0`.
- **Tip math, still not a tip.** The exported `act(view)` runs the same GRU and GELU in JS. Each call rebuilds this seat's decision sequence from the hand history and replays from h = 0. The platform does not store h. Measured Gaussian export: **1163 KiB** against the only source cap in this tree, **4096 KiB** (`docs/poker` is not on this branch; no tighter KiB cap is recorded here). `--check` on 718 views: feature max-abs 2.29e-7, sequence max-abs 2.29e-7, logit max-abs 1.20e-7, size max-abs 5.00e-7, hidden max-abs 1.34e-6, 0 illegal, act mean **0.159 ms**, worst **6.677 ms**. Production gates used by the tests are 20 ms mean and 50 ms worst. H = 128 fits both gates, so it was not reduced.

Formulas: [DESIGN.md](DESIGN.md). The older Expert note for the PR #61 cuts remains historical: [docs/poker/DESIGN_v10_anti_allin_war.md](../../docs/poker/DESIGN_v10_anti_allin_war.md) is not in this branch. True mbb is the raw chip delta. No match-standing in the reward or the features.

## Checkpoint migration

A ReLU MLP `.pt` from before this trunk **does not load**. `PokerNet` weights are `gru.*` and `proj.*`, not `fc1` / `fc2`. `--resume` of an MLP `latest.pt` exits with a migrate error. Start a fresh `--out`. Frozen MAIN v8 is still loaded as an opponent through `ContinuousMLP`; it is not a resume source and it is not this tip.

## Version names

- **v8** is live MAIN: continuous `net1_h1440000`, code_hash `98f0bbd2…`, agx version 8. Left alone. Loaded as a frozen opponent when the `.pt` or the export `.js` is on disk.
- **v9** is the finish of the current continuous-v1 20M train (`poker/v9nn/`, same A2C self-play as v8). It tips after v8 when that best3 lands. This trainer does not re-implement it and will not `--resume` a continuous-v1 `latest.pt`.
- **v10** is this directory. Train-ready. Tip held until trained weights and an AD tip-artifact.

The simulator, features, trunk, and continuous size map live in this folder (`features.py`, `model.py`, `poker.py`, `sizing.py`, `cont_export.py`). Copying `poker/` is enough to train. This folder does not import `poker/v9nn`. 6-max, 100bb reset every hand, chip-delta reward, all-in legal when `canRaise` is false, export `--check` on the same greedy path.

## Counters

`--hands` is **table-hands**. Each pair plays two tables and seats every learnable bot once.

| | Formula | 10M seat-hands / bot |
| --- | --- | --- |
| table-hands (`--hands`) | the flag | **20,000,000** |
| seat-hands per learnable bot | `--hands / 2` | **10,000,000** |
| learnable seat-hands | `6 * --hands / 2` | 60,000,000 |
| frozen seat-hands | `6 * --hands / 2` | 60,000,000 |

Stdout prints `table=` and `seat/bot=` on the same line. `eval.csv` has both columns. An odd `--hands` is rounded down so the run ends on a pair.

## What a step does

12 slots: the 6 learnable nets, plus 6 frozen seats drawn with replacement. Frozen pool:

- H1-v7 rule bot (Python port of the version-7 chart). Always on unless `--no-rule`.
- MAIN v8 `net1_h1440000` if `frozen/net1_h1440000_mbb+40.pt` or `frozen/net1_h1440000_cont.js` is present. `--v8-ckpt` overrides the search. The `.pt` is exact; the `.js` is rounded to 6 significant digits.
- Discrete TEST v1 `net4_h14000` if `frozen/net4_h14000_mbb+232.pt` is present. `--discrete-ckpt` overrides. Its 6-way head is converted to a legal street total. It is never the learnable architecture.
- Up to 3 eligible best snapshots of **this** run, once they exist. Early spikes are not in this set.

PFSP weights an opponent by how often the learnable seats lose to it and by how negative their mbb is against it. Unseen opponents start at weight 1. Flags: `--pfsp-floor` (0.05), `--pfsp-power` (1), `--pfsp-mbb-scale` (100).

The learnable update is GAE(λ) + clipped PPO on whole hands, so the GRU is replayed from h = 0 on each hand inside the update. Flags: `--clip-eps` (0.2), `--gae-lambda` (0.95), `--gamma` (1), `--ppo-epochs` (3), `--vcoef` (0.5), plus the entropy / temperature / ε anneal. Schedule ends are entropy 0.008, ε 0.05, temperature 1.0. The raise head is the continuous latent. `z = 0` is a 1× pot size. Discrete 0.5 / 1 / 2 pot buckets are not used for training or export. Hidden size defaults to 128.

Best-3 is still greedy fixed-deal self-play. The same line prints greedy mbb vs v8, vs H1-v7, and vs discrete v1. A score is flagged (not saved, not used as an opponent) when hands are under `--spike-min-hands` (50,000) or when mbb is above `--spike-mbb` (80) before `--spike-mature-hands` (200,000). That is the net4-at-5k trap.

## Train-only cuts

Defaults are the signed cuts. Details and the tip-versus-train table: [DESIGN.md](DESIGN.md). Why: [docs/poker/DESIGN_v10_anti_allin_war.md](../../docs/poker/DESIGN_v10_anti_allin_war.md).

| Flag | Default | What it does |
| --- | --- | --- |
| `--fold-penalty` | −0.02 | R1. GAE units on an ordinary fold (`toCall > 0`). |
| `--free-check-fold-penalty` | −0.20 | R2. GAE units when the seat folds with `toCall = 0` and check legal. |
| `--check-bonus` | +0.01 | R3. GAE units on a check. A call does not get it. |
| `--reward-cap-bb` | 0 (off) | Optional GAE winsorize. Logs stay on the raw delta. AA/KK/QQ skip it when it is on. |
| `--spr-jam-cap-bb` | 0 (off) | Optional tighter GAE cap on a deep all-in. Off with the outer cap. |
| `--heat-fold-bias` / `--heat-fold-bias-end` | 0 → 0.03 nats, and the loss is not applied | Opt-in only. Default 0 does not add `heat_fold_loss`. |
| `--escalators` / `--no-escalators` | on | Adds esc3, esc4, esc5. Does not remove best3, v8, discrete v1, or H1-v7. |
| `--escalator-floor` / `--escalator-cap` | 0.40 / 1.50 | Unseen escalator prior, then a clamp so they cannot fill the pool. |
| `--min-post-potfrac` / `--size-aux-coef` | 0.25 / 0.03 | Size-mean push when a taken postflop raise is under 0.25 pot. Does not change `latent_to_chips`. |
| `--checkback-bonus` | 0.02 | Only IP, multiway, high-SPR, weak-made, toCall = 0, postflop, and only when they check. |
| `--calldown-bonus` | 0.02 | Call facing a postflop bet with made ≥ pair. |
| `--feat-bump` | 0 | Any other value aborts. Resume aborts on a mismatched checkpoint. |

Stdout keeps `roll_mbb` as the true rolling mbb and adds `roll_mbb_train` plus `train_cap_hit`, `heat_spots`, `post_potfrac_p50`, `checkback_rate`, `call_facing_bet_rate`, `premium_allin_rate`, `premium_raise_rate`, and `fold_streak`. Size, check-back, and call-down aux anneal from the flag to one fifth of it. They must be ≤ 0.05. Heat is off unless `--heat-fold-bias` is positive; that opt-in still anneals toward 0.03 and does not increase. After 5M table-hands, three consecutive log windows with fold mass ≥ 0.85 exit non-zero (`stop_reason=fold_dist_abort`), mark `latest.pt` not tippable, and skip `export_net0.pt`. `--resume` of that file is refused. `--resume` of a ReLU MLP checkpoint is also refused.

## Run (RTX 4080)

From `poker/v10/` after `pip install -r requirements.txt` (CUDA torch on the 4080 box).

10M seat-hands per learnable bot:

```bash
python train.py --hands 20000000 --seats 6 --device cuda --out runs/full_4080_v10_10m_cuts
```

That is the full budget with the cuts defaults. The same command with `--out runs/full_4080_v10_10m` is the same trainer. Defaults that travel with it: two tables of 6, `--tables 8`, `--greedy-every 5000`, `--baseline-hands 60`, `--ckpt-every 5000`, `--clip-eps 0.2`, `--gae-lambda 0.95`, `--gamma 1`, plus the cut flags in the table above. Annealing runs across the 20M table-hands. A shorter job is not a prefix of this schedule.

Resume the same directory after a preemption:

```bash
python train.py --hands 20000000 --seats 6 --device cuda --out runs/full_4080_v10_10m --resume
```

`--device auto` picks CUDA when it is available. Acting is on CPU copies. The simulator is Python, so wall-clock is mostly the sim; CUDA helps the PPO step. A local CPU smoke of 400 table-hands took about 3 seconds (2,953 decisions). At that pace 20M table-hands is on the order of two days before greedy-eval cost, which is why the Slurm ceiling is 96 hours and `--resume` exists. Do not treat that CPU timing as a 4080 measurement.

CPU smoke (a few hundred hands, then parity on the Gaussian init):

```bash
python train.py --hands 400 --tables 4 --accum 2 --greedy-every 400 --greedy-hands 20 \
  --baseline-hands 8 --eval-every 50 --ckpt-every 400 --out runs/smoke_v10 --device cpu --seats 6
python export_js.py --ckpt runs/smoke_v10/gaussian_net0.pt --out export/smoke_gaussian_net0.js --check
```

The 400-hand greedy scores are under the 50,000-hand spike floor, so best3 stays empty on purpose. `export_net0.pt` is the end-of-run net for a second `--check`. Neither file is a tip.

A cuts smoke of that same 400-hand command (`runs/smoke_v10_cuts`) finished illegal=0, `d_in=120`, `feat_bump=0`, and printed `train_cap_hit`, `heat_spots`, `post_potfrac_p50`, `checkback_rate`, `call_facing_bet_rate`, `premium_allin_rate`, `premium_raise_rate`, plus `roll_mbb` (true) and `roll_mbb_train`. Pool was H1-v7, esc3, esc4, esc5, v8, and discrete v1. Those rates are a random-init counter check, not a strategy result.

Export after a real eligible snapshot exists:

```bash
python export_js.py --ckpt runs/full_4080_v10_10m/snapshots/net0_h....pt --out export/net0.js --check
```

## Slurm

`train.sbatch` sources `slurm_train_body.sh`. Partition is the placeholder `EDIT_PARTITION`. Edit it before submit, the same way as `poker/v9nn/`. Default `HANDS` is 20000000 and `OUT` is `runs/full_4080_v10_10m`. `RESUME=1` adds `--resume`.

```bash
cd poker/v10
mkdir -p runs/slurm
sbatch train.sbatch
```

## Where the run writes

| Path | What |
| --- | --- |
| `runs/.../eval.csv` | rolling mbb/hand, plus `table_hands` and `seat_hands_per_bot` |
| `runs/.../best3.json` | per-net best-3, league best, baseline mbb, `flagged_spikes` |
| `runs/.../snapshots/netK_h*_mbb*.pt` | eligible greedy snapshots only (`arch: poker-v10`) |
| `runs/.../latest.pt` | resume (nets, optimizers, PFSP, rng) |
| `runs/.../gaussian_net0.pt` | init weights for `--check` |
| `runs/.../export_net0.pt` | end-of-run net0 for `--check`, not a pick |

`runs/` is gitignored. Do not commit checkpoints.

## Size

- Params per net: **113,415** at H = 128 (one GRU, GELU projection, value head included). Value head stays out of the JS.
- Gaussian smoke export: **1163 KiB** (production source cap 4096 KiB). `--check`: 718 views, feature max-abs 2.29e-7, sequence max-abs 2.29e-7, logit max-abs 1.20e-7, size max-abs 5.00e-7, hidden max-abs 1.34e-6, 0 size-map mismatches, 0 action mismatches, **0 illegal**, act mean 0.159 ms, worst 6.677 ms. Gates are 20 ms mean and 50 ms worst. H = 128 was kept.
- CPU smoke: 400 table-hands, 200 seat-hands/bot, 2,953 decisions, 1,641 learnable, **illegal 0**, behavior `raise_potx` 1.08–1.33. Greedy at h=400 flagged `early hands 400 < 50000` for every net (`saved=[]`, `league_best=0`) and still printed `vs_v8` / `vs_h1v7` / `vs_discrete`. A `--resume` to 408 table-hands stayed at illegal 0. A continuous-v1 `latest.pt` is refused.

## Tests

From `poker/v10/`:

```bash
python test_gae.py
python test_league.py
python test_h1v7.py
python test_cuts.py
python test_rnn_fold.py
node test_mask.js
```

`test_h1v7.py` compares the Python rule bot to the version-7 runscript blob when that git object is present.
