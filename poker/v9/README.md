# poker v9

Continuous-v1 trainer. The historical folder name was `poker/v9nn`. This is the trainer family behind the live MAIN v9 tip (net1 @ 4.33M). The posted file stays `poker/runscript.js`. No checkpoints and no match dumps are stored on `main`.

# poker-v9 — trainable 6-max simulator + continuous-size self-play

Offline trainer for Jacky's compute node. **Not a tip.** Does not replace `poker/runscript.js`, does not post to agx.cool, and does not merge to `main`. `tank/` is untouched.

Design math: [DESIGN.md](DESIGN.md). Architecture notes: [docs/poker/v9/README.md](../../docs/poker/v9/README.md).

## What / why

A pure-Python NLHE simulator aligned with rsi-poker-4.1 / `poker-4-cash` (blinds 50/100, no ante, **10,000 chips = 100bb reset every hand**, no raise cap, min-raise / short-all-in rules, side pots) and a trainer where **6 Gaussian-init MLPs play each other at 6-max**. Each net exports as one AGX `act(view)` JS file with inline weights.

The action head is **continuous**. The old 6-way head (fold / check-call / 0.5× / 1× / 2× pot / all-in) collapsed: on the 4080 discrete run, `net4_h14000` greedy was shove/fold and the raise buckets won 0% of about 40k decisions. Those snapshots under `runs/full_4080/` do not load into this trainer.

**6-max is the tip-bound default.** Live positions are BTN / SB / BB / UTG / HJ / CO. `--seats 4` (and `--seats 5`) still run, as a research-only flag, off the tip path.

## All-in when `canRaise` is false

Live observations list `allin` on spots the old sim treated as call-or-fold only. The in-repo H1-v3 trace (`191812ca`) has 18 decisions with `legal=['fold','call','allin']` and `canRaise: false`; every one is a cover jam (`stack == toCall`, `minRaiseTo == maxRaiseTo`). The sealed train split agrees on that shape: 248 cover jams, `canRaise` false on both sides.

`canRaise` is false for a cover jam and for a no-reopen spot. It is true for a short shove that still has chips above the call. On the sealed train split that short shape is 83 decisions, every one with `canRaise` true and `raise` in `legal`, and an empty `[minRaiseTo, maxRaiseTo)`. The sized raise class stays off there. `allin` stays legal.

The engine marks `allin` legal whenever the actor still has chips, including:

- a call that ships the rest of the stack (cover jam, `canRaise` false)
- a shove that cannot complete a full min-raise (`canRaise` true, sized class off)
- a no-reopen spot where a sized raise is illegal (`canRaise` false)

The raise **class** stays off unless `canRaise` and there is an integer street-total in `[minRaiseTo, maxRaiseTo - 1]`. An all-in that does not increase the current bet is applied as a call and does not reopen action. `export_js.py` `masked_` uses the same rule and does not hide all-in behind `canRaise`.

## Rules extracted (act budget etc.)

- Actions returned to a live table: fold / check / call / bet / raise / allin (`all_in` alias). Raise `to` is the street total. The engine clamps an out-of-range `to` into `[minRaiseTo, maxRaiseTo - 1]` and that clamp is not a fault. A non-object return, or a class the mask forbids, is a fault. The trainer aborts on a fault. `legal`, `canRaise`, `minRaiseTo`, `maxRaiseTo` are on the view.
- Winning criterion: **net chips**. Hand reward is the seat's chip delta (paid back − invested). Logged `mbb/hand = delta / 100 * 1000` with BB = 100. The six deltas sum to 0.
- Stacks: **100bb hard reset every hand.** Training does not pass a stack list into `play_hand`.
- Budget: init 2 s, **0.2 s per act**, **20 s CPU cumulative per seat**, 1.5× slower under load, ≤127,200 calls per game (≤519 decisions/hand), source ≤ 4 MiB, action ≤ 64 KiB, JS heap 128 MiB, no state across 40-hand phases (net is stateless).

## Design

- `poker.py` — engine. `play_hand` yields `(seat, view, legal_mask)` and receives `(class, raise_to)`. Classes: fold, check/call, raise, all-in. Asserts zero-sum and zero illegal. Tables of 4, 5, or 6; default training is 6.
- `sizing.py` — latent `z` → legal raise-to. `z = 0` is a 1× pot size clipped into `[minRaiseTo, maxRaiseTo - 1]`. Formula in [DESIGN.md](DESIGN.md).
- `features.py` — `featurize(view)` → **120 floats** (unchanged). Padded to 6 seats.
- `model.py` — `PokerNet`: 120 → 256 → 256 (ReLU) → **4 class logits + size `(μ, log σ)` + value**. Gaussian init. `μ` bias 0 so a fresh greedy raise is ~1× pot. `log σ` bias is `log(0.8)`.
- `train.py` — lockstep self-play. Sample class, then `z` if the class is raise. Log-prob is `log π(class) + log π(z)` for raises. Greedy eval is argmax class and `z = μ`. Acting uses CPU copies; the update runs on `--device`.
- `export_js.py` — inline-weight `act(view)`. Sized raises return `{type:'raise'|'bet', to: int}`. All-in returns `{type:'allin'}`. `--check` is a parity gate (non-zero exit on mismatch or an illegal action).
- `test_engine.py` — cover jam, short all-in, no reopen, clamp, fold-out chip delta (+50/−50), 100bb reset, 20k random hands at 4 and 6 seats.
- `test_sizing.py` — `z = 0` → 350 on the preflop open, sizes stay legal, size-head gradient, 98,567 params.
- `test_mask.js` — exported `masked_` / `raiseTo_` / `passive_`.
- `export/smoke_net0.js` — seeded Gaussian export stub (not a trained run). `runs/` checkpoints stay on the compute node.

## Learning paradigm (defaults)

| Item | Value |
|---|---|
| Algorithm | on-policy A2C / REINFORCE with learned baseline. Advantage standardized per update |
| Class | 4-way, masked, temperature softmax mixed with `ε` uniform over legal classes |
| Size | only for the raise class. `z ~ (1-ε) N(μ, σ T) + ε N(0, 1.5)` centered on the 1× pot anchor |
| Log-prob | `log π_b(class) + 1[raise] log π_b(z)` |
| Greedy | argmax class, `z = μ` |
| Reward | chip delta / 1000. Logged mbb/hand = delta/100·1000. Zero-sum |
| Stack | 10,000 every hand. Not a flag |
| Optimizer | AdamW, lr 3e-4, wd 1e-4, grad-clip 1.0, one optimizer per net |
| LR schedule | linear warmup (5% of updates) → cosine to 3e-5 |
| Entropy bonus | linear 0.02 → 0.002. Size entropy is half-weighted and detached from the class head |
| Sampling temperature | linear 1.3 → 1.0 (class softmax and size `σ`) |
| Exploration ε | linear 0.15 → 0.01 |
| Value loss coef | 0.5 |
| Update cadence | every `--accum 4` iterations of `--tables 10` hands |
| Early stopping | **none** |
| Evaluation | rolling mbb/hand every 10 hands → `eval.csv`. Greedy fixed-deal eval every `--greedy-every` hands |
| Snapshots | best 3 per net by greedy score (`snapshots/netK_h<hands>_mbb<score>.pt`, index `best3.json`). `latest.pt` every `--ckpt-every` hands |

Anneals use `hands / --hands`. A 1,000,000-hand run is still near the start of the anneal at hand 50,000. Launch 1M directly if that is the run; do not expect a finished 50k job to be the first 5% of the 1M schedule.

Stdout includes `dist[f,c,r,a]` (class mix) and `raise_potx` (mean pot multiple of behavior raises, including the ε draws around 1× pot) plus `illegal`. Greedy size is `z = μ` and starts at 1× pot; `raise_potx` is not that greedy size.

## Run (RTX 4080)

From `poker/v9/` after `pip install -r requirements.txt` (CUDA torch on the 4080 box).

50k:

```bash
python train.py --hands 50000 --seats 6 --device cuda --out runs/full_4080_50k
```

1M (greedy eval every 5,000 hands so the fixed-deal checks do not dominate):

```bash
python train.py --hands 1000000 --seats 6 --device cuda --greedy-every 5000 --out runs/full_4080_1m
```

Both use the engine default **100bb reset** and **chip-delta** reward. There is no stack flag and no reward flag to turn that off (`--reward-scale` only changes the optimizer's divisor; default 1000). Resume a continuous run with `--resume` in the same `--out`. Do not point `--resume` at `runs/full_4080/` (discrete head).

Research-only 4-seat (off the tip path): `--seats 4`.

CPU smoke (a few hundred hands, then parity):

```bash
python train.py --hands 300 --tables 10 --accum 4 --greedy-every 300 --greedy-hands 40 \
  --eval-every 50 --ckpt-every 300 --out runs/smoke_cont --device cpu --seats 6
python export_js.py --ckpt runs/smoke_cont/snapshots/net0_h300_mbb*.pt --out /tmp/smoke_net.js --check
```

`--device auto` picks CUDA when it is available. The simulator is Python and batches are tiny, so wall-clock is dominated by the sim. CUDA helps the update. Expect 50k on the order of minutes to tens of minutes; 1M is that times about twenty, plus the cheaper greedy cadence above.

Export (after a real snapshot exists):

```bash
python export_js.py --ckpt runs/full_4080_50k/snapshots/net0_h....pt --out export/net0.js --check
```

## Slurm (4080 node)

Scripts: `train_50k.sbatch`, `train_1m.sbatch`, and `train.sbatch` (honors `HANDS`, `OUT`, `GREEDY_EVERY`). They source `slurm_train_body.sh`.

**Edit before submit.** The partition is the placeholder `EDIT_PARTITION` so this repo does not name a queue it has not seen. `sbatch` will reject that name until you replace it.

1. `#SBATCH --partition=EDIT_PARTITION` → the GPU partition on the RTX 4080 node. Not IT-191, not Jacky-Desktop, not a login partition.
2. `#SBATCH --account=EDIT_ACCOUNT` is commented out. Uncomment and set it only if the site requires an account.
3. `#SBATCH --gres=gpu:1` is the usual request. If the site wants `#SBATCH --gpus=1` or `#SBATCH --gres=gpu:rtx4080:1`, change that line. Do not leave two competing GPU requests.
4. `--cpus-per-task=4`, `--mem=16G`, and the time limits (8 h for 50k, 48 h for 1M) are ceilings. Edit them if the queue is stricter.
5. Uncomment the `module load` lines in `slurm_train_body.sh` if the box needs them. Set `VENV` to the CUDA-torch env, or create `.venv` / `venv` in `poker/v9/`.

Submit **from `poker/v9`** so logs land next to the run:

```bash
cd poker/v9
mkdir -p runs/slurm
sbatch train_50k.sbatch
sbatch train_1m.sbatch
```

Override without a second file:

```bash
HANDS=10000 OUT=runs/scratch GREEDY_EVERY=5000 sbatch train.sbatch
```

Watch and read:

```bash
squeue -u "$USER"
tail -f runs/slurm/poker-v9-50k-<jobid>.out
tail -f runs/slurm/poker-v9-50k-<jobid>.err
```

`%x` is the job name and `%j` is the job id, so the 1M logs are `runs/slurm/poker-v9-1m-<jobid>.out`.

Where the run writes (relative to `poker/v9/`):

| Path | What |
|---|---|
| `runs/full_4080_50k/eval.csv` | rolling mbb/hand (1M uses `runs/full_4080_1m/`) |
| `runs/full_4080_50k/best3.json` | best-3 snapshot index per net |
| `runs/full_4080_50k/snapshots/netK_h*_mbb*.pt` | greedy-ranked weights (`arch: continuous-v1`) |
| `runs/full_4080_50k/latest.pt` | full resume (nets, optimizers, rng) |
| `runs/slurm/<job>-<id>.out` | trainer stdout (`dist`, `raise_potx`, `illegal`) |
| `runs/slurm/<job>-<id>.err` | stderr |

`runs/` is not a tip and is not posted. Do not commit new checkpoints.

## Size / budget

- Params per net: **98,567** (fc1 30,976; fc2 65,792; class 1,028; size 514; value 257). Exported policy + size weights: **98,310**. Value head stays out of the JS file.
- Inference is one 120→256→256 MLP, then a 4-way argmax and (only for a raise) the closed-form size map. CPU smoke (300 hands, 2,716 decisions, `illegal=0`, behavior `raise_potx` about 1.1): export parity on 718 six-max views, feature max-abs **2.29e-7**, logit max-abs **7.08e-7**, size max-abs **7.26e-7**, 0 size-map mismatches, 0 illegal actions, **0.173 ms/act**. Limit is 0.2 s/act. Seeded stub `export/smoke_net0.js` is 981 KiB; a smoke export was 986 KiB. Cap is 4 MiB.

## Known concerns / assumptions

- Train transfer risk: `canRaise` and the `legal` strings were checked against the sealed train split (`docs/poker/traces/2026-11-23_engine_label_correction/`). Cover jams keep `canRaise` false. A short shove with chips above the call has `canRaise` true and lists `raise`, and the sized class stays off. Chip totals were already equal on all 13,658 train decisions and were not retuned. On the train recent records, 24 two-winner hands pair to a hero decision: 19 equal splits, 5 one-chip chops that match this engine's odd-chip seat, and 0 spreads above one chip (`docs/poker/traces/2026-11-23_cfr_blueprint/`). Layered side-pot identity with the platform stays unchecked, because those records do not carry the previous hand's actions.
- Platform `pot` here includes current-street bets. The size map uses `pot + toCall` as pot-after-call, same as the old discrete buckets. `legal` on an unopened street says `raise`, never `bet`. The action log still records that open as `bet`, which is the token in the sealed action lists. Preflop opens are `raise` in both places because the big blind is already in. An aggressive all-in is recorded with that same bet/raise rule. The log does not use the token `allin`. `legal` still lists `allin`, and the action class is still all-in.
- The net is stateless (no `recent`), which matches the phase-reset rule.
- Self-play among 6 co-trained nets can converge to exploitable conventions. Greedy self-play scores are not a leaderboard result. `raise_potx` near 1 with a non-zero raise rate is the sanity check that the size head is not stuck on a jam; it is not a quality metric.
