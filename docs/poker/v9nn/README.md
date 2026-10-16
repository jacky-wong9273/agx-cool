# poker-v9nn — architecture and fidelity

Offline 6-max self-play trainer at `poker/v9nn/`. **Not the tip.** `poker/runscript.js` stays H1-v5 on `dev`. Nothing here is posted to agx.cool and nothing here merges to `main`.

Operator notes and the 4080 command live in [poker/v9nn/README.md](../../../poker/v9nn/README.md).

## Why this pack

Live `rsi-poker-4.1` / `poker-4-cash` is 6-max: blinds 50/100, 10,000-chip stacks reset every hand, six seats, positions BTN / SB / BB / UTG / HJ / CO. The trainer defaults to that table (`--seats 6`). `--seats 4` remains available and is research-only, off the tip path (a 4-seat policy is out of distribution on the live six-seat game).

This repo has no `tank/v8` directory. The parallel is the training pattern only: lockstep simulator, batched policy forward, inline-weight JS export plus a parity check. Shipping tank code under `tank/` is not part of this pack.

## Architecture

| Piece | Value |
|---|---|
| Input | **120** floats. 119 public-state features plus one `allin∈legal` bit (last component). Relative opponent slots are padded to 6, so the vector width does not change with `--seats`. |
| Body | 120 → 256 ReLU → 256 ReLU |
| Policy | 6 logits: fold, check/call, raise 0.5×pot, raise 1×pot, raise 2×pot, all-in |
| Value | scalar head on the same 256-d trunk, used only in the A2C update, **not exported** |
| Params | **98,567** including the value head (30,976 + 65,792 + 1,542 + 257). Exported policy weights: **98,310**. |
| Init | Gaussian. Hidden `N(0, 2/fan_in)`, policy `N(0, 0.01²)`, value `N(0, 1/fan_in)`, biases 0. |
| Population | 6 independent nets. Each hand seats `--seats` of them (default 6, so every net plays every hand, seats shuffled). |

Illegal heads are masked to probability 0. All-in is masked **on** whenever the actor has chips left, including when `canRaise` is false. Sized-raise heads are masked **off** unless a full min-raise is legal.

## A2C schedule

On-policy advantage actor-critic (REINFORCE with a learned baseline). One terminal reward per seat-hand is shared by every decision that seat took. Advantage is standardized inside the update. No early stop: the run always completes `--hands`.

| Knob | Default |
|---|---|
| Hands | 50,000 table-hands |
| Optimizer | AdamW, lr 3e-4, weight decay 1e-4, grad clip 1.0, one optimizer per net |
| LR | linear warmup for 5% of updates, then cosine down to 3e-5 |
| Entropy bonus | linear 0.02 → 0.002 across the run |
| Temperature | linear 1.3 → 1.0 |
| ε-mix over legal actions | linear 0.15 → 0.01. The policy gradient uses the log-prob of that mixed behavior policy. |
| Value loss | coefficient 0.5 |
| Updates | every `--accum 4` lockstep iterations. Default `--tables 10` → 40 table-hands per update → 1,250 updates in 50k hands. |
| Reward | chip delta / 1000. Logged metric is mbb/hand = delta/100×1000. |

Anneals are linear in `hands / --hands` except the learning rate, which follows the warmup-then-cosine schedule in update count.

## Eval, snapshots, budget

- **Every 10 hands** (`--eval-every`): rolling mbb/hand per net over the last 2,000 seat-hands of training play, appended to `runs/.../eval.csv`. This is not a held-out match.
- **Every 500 hands:** greedy eval (argmax, ε=0, temperature 1) on 200 fixed deals. Same deals each time.
- **Best 3** snapshots per net, ranked by that greedy score (`snapshots/netK_h<hands>_mbb<score>.pt`, index `best3.json`). Worse files past the top 3 are deleted.
- Full resume file `latest.pt` every 5,000 hands (`--resume`). `runs/` is gitignored.
- Act budget on the live game: 0.2 s per act, 20 s cumulative CPU per seat, source ≤ 4 MiB. A width-256 export is about 981 KiB (`export/smoke_net0.js`). Local parity against that seeded Gaussian stub, 805 six-max views: feature max-abs 2.29e-7, logit max-abs 7.75e-7, 0 invalid actions, 0.163 ms/act on a CPU node. Do not treat a self-play curve as a leaderboard score.

4080 run, from `poker/v9nn/`:

```bash
python train.py --hands 50000 --seats 6 --device cuda --out runs/full_4080
```

## Action-distribution fidelity

`canRaise` in this sim means a **sized** raise is legal: betting may reopen, another player can still act, and the actor's stack can reach a full min-raise (`maxRaiseTo >= currentBet + lastRaise`) with chips strictly beyond the call.

That is narrower than `allin`. Live T30-style steps use `legal=['fold','call','allin']` with `canRaise: false` when the call ships the remaining stack. The saved H1-v3 trace `docs/poker/traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_training.jsonl` has 18 such decisions, all with `stack == toCall` and `minRaiseTo == maxRaiseTo`. The engine now offers all-in on those spots. `export_js.py` does too: `masked_` turns the all-in head on if `legal` contains `allin` or the player still has chips, and it does not require `canRaise`. `passive_` consults `legal` in the same order as tip `safeLegal` and the example `p4 passive` (check when free, then fold, call, allin).

Remaining train-transfer risk, still true after that fix:

- Min-raise, no-reopen, and short-all-in chip accounting are this sim's reading. They can disagree with the live engine on a spot that is not a full cover jam.
- Unopened live checks in the saved traces label the sized action `raise`. This sim labels a first bet `bet` when the street has no bet yet.
- `pot` here includes chips already committed on the current street.
- Features pad missing seats with zeros. A `--seats 4` policy sees two dead opponent slots and never trains HJ/CO as occupied positions.
- Six self-play nets can invent table conventions that die against the live field. There is no frozen copy of the shipping runscript in the eval.

Export a snapshot only after looking at those gaps. The JS file is not a drop-in replacement for `poker/runscript.js`.
