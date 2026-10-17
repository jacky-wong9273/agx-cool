# poker-v9nn — architecture and fidelity

Offline 6-max self-play trainer at `poker/v9nn/`. **Not the tip.** `poker/runscript.js` stays H1-v5 on `dev`. Nothing here is posted to agx.cool and nothing here merges to `main`.

Operator notes, the 4080 commands, and the Slurm scripts live in [poker/v9nn/README.md](../../../poker/v9nn/README.md). The size-map math is in [poker/v9nn/DESIGN.md](../../../poker/v9nn/DESIGN.md).

## Why this pack

Live `rsi-poker-4.1` / `poker-4-cash` is 6-max: blinds 50/100, 10,000-chip stacks reset every hand, six seats, positions BTN / SB / BB / UTG / HJ / CO. The trainer defaults to that table (`--seats 6`). `--seats 4` remains available and is research-only, off the tip path (a 4-seat policy is out of distribution on the live six-seat game).

This repo has no `tank/v8` directory. The parallel is the training pattern only: lockstep simulator, batched policy forward, inline-weight JS export plus a parity check. Shipping tank code under `tank/` is not part of this pack.

## Architecture

The 6-way discrete head (fold / check-call / 0.5× / 1× / 2× pot / all-in) is superseded. Those three raise bins collapsed to 0% of greedy decisions on `net4_h14000`. The trainer now outputs a continuous street-total. `runs/full_4080/` checkpoints are the old head and will not resume.

| Piece | Value |
|---|---|
| Input | **120** floats. 119 public-state features plus one `allin∈legal` bit (last component). Relative opponent slots are padded to 6, so the vector width does not change with `--seats`. |
| Body | 120 → 256 ReLU → 256 ReLU |
| Class | 4 logits: fold, check/call, raise/bet, all-in |
| Size | 2 units (`μ`, `log σ`), used only when the class is raise. `z = 0` maps to a 1× pot raise-to inside `[minRaiseTo, maxRaiseTo - 1]`. Greedy uses `z = μ` |
| Value | scalar head on the same 256-d trunk, used only in the A2C update, **not exported** |
| Params | **98,567** including the value head (30,976 + 65,792 + 1,028 + 514 + 257). Exported class + size weights: **98,310**. |
| Init | Gaussian. Hidden `N(0, 2/fan_in)`, class and size weights `N(0, 0.01²)`, value `N(0, 1/fan_in)`, biases 0 except `log σ = log(0.8)`. |
| Population | 6 independent nets. Each hand seats `--seats` of them (default 6, so every net plays every hand, seats shuffled). |
| Reward | chip delta (pay − invested) / 1000. Logged mbb/hand = delta/100×1000. Stacks reset to 10,000 every hand |

Illegal classes are masked to probability 0. All-in is masked **on** whenever the actor has chips left, including when `canRaise` is false. The raise class is masked **off** unless a full min-raise exists strictly below all-in. Log-prob of a raise is `log π(class) + log π(z)`.

## A2C schedule

On-policy advantage actor-critic (REINFORCE with a learned baseline). One terminal reward per seat-hand is shared by every decision that seat took. Advantage is standardized inside the update. No early stop: the run always completes `--hands`.

| Knob | Default |
|---|---|
| Hands | 50,000 table-hands |
| Optimizer | AdamW, lr 3e-4, weight decay 1e-4, grad clip 1.0, one optimizer per net |
| LR | linear warmup for 5% of updates, then cosine down to 3e-5 |
| Entropy bonus | linear 0.02 → 0.002 across the run |
| Temperature | linear 1.3 → 1.0 |
| ε-mix | linear 0.15 → 0.01 over legal classes. For a raise, the same ε mixes in `N(0, 1.5)` around the 1× pot anchor. The policy gradient uses the log-prob of that behavior policy. |
| Value loss | coefficient 0.5 |
| Updates | every `--accum 4` lockstep iterations. Default `--tables 10` → 40 table-hands per update → 1,250 updates in 50k hands. |
| Reward | chip delta / 1000. Logged metric is mbb/hand = delta/100×1000. Stacks reset to 100bb every hand. |

Anneals are linear in `hands / --hands` except the learning rate, which follows the warmup-then-cosine schedule in update count.

## Eval, snapshots, budget

- **eval.csv** (omit `--eval-every`): rolling mbb/hand per net over the last 2,000 seat-hands of training play, every 10 hands before 1,000, every 100 before 10,000, and every 1,000 after, plus a final row. Detailed stdout uses that same cadence. `--eval-every N` forces a fixed period instead. This is not a held-out match.
- **Every 500 hands:** greedy eval (argmax, ε=0, temperature 1) on 200 fixed deals. Same deals each time.
- **Best 3** snapshots per net, ranked by that greedy score (`snapshots/netK_h<hands>_mbb<score>.pt`, index `best3.json`). Worse files past the top 3 are deleted.
- Full resume file `latest.pt` every 5,000 hands (`--resume`). `runs/` is gitignored.
- Act budget on the live game: 0.2 s per act, 20 s cumulative CPU per seat, source ≤ 4 MiB. The seeded continuous export is 981 KiB (`export/smoke_net0.js`). Local CPU smoke: 300 hands, 2,716 decisions, illegal 0. Parity on that snapshot, 718 six-max views: feature max-abs 2.29e-7, logit max-abs 7.08e-7, size max-abs 7.26e-7, 0 size-map mismatches, 0 illegal actions, 0.173 ms/act. Do not treat a self-play curve as a leaderboard score.

4080 runs, from `poker/v9nn/` (100bb reset and chip-delta reward are engine defaults). Slurm wrappers are `train_50k.sbatch` and `train_1m.sbatch`; edit `--partition` before submit. Details in the operator README.

```bash
python train.py --hands 50000 --seats 6 --device cuda --out runs/full_4080_50k
python train.py --hands 1000000 --seats 6 --device cuda --greedy-every 5000 --out runs/full_4080_1m
```

## Action-distribution fidelity

`canRaise` in this sim means a **sized** raise is legal: betting may reopen, another player can still act, and the actor's stack can reach a full min-raise (`maxRaiseTo >= currentBet + lastRaise`) with chips strictly beyond the call.

That is narrower than `allin`. Live T30-style steps use `legal=['fold','call','allin']` with `canRaise: false` when the call ships the remaining stack. The saved H1-v3 trace `docs/poker/traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_training.jsonl` has 18 such decisions, all with `stack == toCall` and `minRaiseTo == maxRaiseTo`. The engine offers all-in on those spots and keeps the raise class off. `export_js.py` does too: `masked_` turns the all-in class on if `legal` contains `allin` or the player still has chips, and it does not require `canRaise`. A chosen raise returns `{type:'raise'|'bet', to:<int>}` from the size map. `passive_` consults `legal` in the same order as tip `safeLegal` and the example `p4 passive` (check when free, then fold, call, allin).

Remaining train-transfer risk, still true after that fix:

- Min-raise, no-reopen, and short-all-in chip accounting are this sim's reading. They can disagree with the live engine on a spot that is not a full cover jam.
- Unopened live checks in the saved traces label the sized action `raise`. This sim labels a first bet `bet` when the street has no bet yet.
- `pot` here includes chips already committed on the current street.
- Features pad missing seats with zeros. A `--seats 4` policy sees two dead opponent slots and never trains HJ/CO as occupied positions.
- Six self-play nets can invent table conventions that die against the live field. There is no frozen copy of the shipping runscript in the eval.

Export a snapshot only after looking at those gaps. The JS file is not a drop-in replacement for `poker/runscript.js`.
