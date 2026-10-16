# poker-v9nn — trainable 6-max simulator + 6-net self-play trainer

Offline trainer for Jacky's compute node. **Not a tip.** Does not replace `poker/runscript.js`, does not post to agx.cool, and does not merge to `main`.

## What / why

A pure-Python NLHE simulator aligned with rsi-poker-4.1 / `poker-4-cash` (blinds 50/100, no ante, **10,000 chips reset every hand**, no raise cap, min-raise / short-all-in rules, side pots) and a trainer where **6 Gaussian-init MLPs play each other at 6-max**. Each net is small enough to export as one AGX `act(view)` JS file with inline weights.

**6-max is the tip-bound default.** Live positions are BTN / SB / BB / UTG / HJ / CO. `--seats 4` (and `--seats 5`) still run, as a research-only flag, off the tip path. A 4-seat run is out of distribution on the live 6-max table; do not export it onto the tip.

This repo has no `tank/v8` tree. The pack follows the same lockstep sim → batched policy forward → inline-weight export pattern (the notes that shipped with the pack cite Tank v8 PR #33). `tank/runscript.js` is untouched.

Architecture, schedule, and action-distribution caveats: [docs/poker/v9nn/README.md](../../docs/poker/v9nn/README.md).

## All-in when `canRaise` is false

Live observations list `allin` on spots the old sim treated as call-or-fold only. The in-repo H1-v3 trace (`191812ca`) has 18 decisions with `legal=['fold','call','allin']` and `canRaise: false`; every one is a cover jam (`stack == toCall`, `minRaiseTo == maxRaiseTo`). Reported T30 shape is the same kind of spot (fold/call/allin, canRaise false).

The engine now marks `allin` legal whenever the actor still has chips, including:

- a call that ships the rest of the stack (cover jam)
- a shove that cannot complete a full min-raise
- a no-reopen spot (`raise_ok` is false) where a sized raise is illegal

Sized raise heads stay off unless `canRaise` is true. An all-in that does not increase the current bet is applied as a call and does not reopen action. `export_js.py` `masked_` uses the same rule (`legal` contains `allin`, or chips remain) and does not hide all-in behind `canRaise`. The feature vector's last bit is `allin∈legal`.

## Rules extracted (act budget etc.)

- Actions: fold/check/call/bet/raise/allin (`all_in` alias); raise `to` = street total; engine clamps to legal range (a corrected legal action is not a fault; a non-object return is). `legal`, `canRaise`, `minRaiseTo`, `maxRaiseTo` in the view.
- Scoring: summed integer chip net over 240 hands → `mbb/hand` with BB=100 (`mbb = delta/100*1000`).
- Budget: init 2 s, **0.2 s per act**, **20 s CPU cumulative per seat**, 1.5× slower under load, ≤127,200 calls per game (≤519 decisions/hand), source ≤ 4 MiB, action ≤ 64 KiB, JS heap 128 MiB, no state across 40-hand phases (net is stateless).

## Design

- `poker.py` — engine (`play_hand` generator yields `(seat, view, legal_mask)`, receives action index; asserts zero-sum and zero illegal). Hand evaluator `eval7`. Tables of 4, 5, or 6; default training is 6.
- `features.py` — `featurize(view)` → **120 floats**: hole ranks/suited/pair/preflop score, board rank/suit counts, made-hand category + draws, street, pot/toCall/odds/stack/SPR, position, 5 opponent slots (stack, bet, invested, in/folded/allin), per-street aggression counts, legal flags including **allin**. Padded to 6 seats, so a research 4-seat net still loads, but it was not trained on HJ/CO.
- `model.py` — `PokerNet`: 120 → 256 → 256 (ReLU) → 6 policy logits + value head (value not exported). **Gaussian init**: hidden `N(0, 2/fan_in)`, policy head `N(0, 0.01²)`, value `N(0, 1/fan_in)`, zero biases.
- Action space (6): fold, check/call, raise 0.5×pot, raise 1×pot, raise 2×pot (pot-after-call sizing, clamped to min-raise), all-in. Illegal actions (and raise buckets that collapse into min-raise duplicates or all-in) are masked. All-in is masked on whenever chips remain, not only when a sized raise is legal.
- `train.py` — lockstep: `--tables` (10) hands advance together; decisions are grouped per net and forwarded in one batch. Acting uses CPU copies of the nets; the **update runs on `--device`**. Copies are re-synced after each update.
- `export_js.py` — inline-weight `act(view)` + optional node parity check. Parity harness defaults to **6 seats**. `passive_` walks `legal` in tip `safeLegal` / example `p4Passive` order: check (when free), fold, call, allin.
- `test_engine.py` — cover-jam all-in case, plus 20k random hands each at 4 and 6 seats (zero-sum, mask consistency, all-in present when chips remain).
- `export/smoke_net0.js` — seeded Gaussian export stub (not a trained run). `runs/` is gitignored.

## Learning paradigm (defaults)

| Item | Value |
|---|---|
| Algorithm | on-policy A2C / REINFORCE with learned baseline; one terminal reward per seat-hand shared by all its decisions; advantage standardized per update |
| Reward | chip delta / 1000 (= mbb/10,000, i.e. delta in 10-bb units); logged metric is mbb/hand = delta/100·1000 |
| Optimizer | AdamW, lr 3e-4, wd 1e-4, grad-clip 1.0, one optimizer per net |
| LR schedule | linear warmup (5% of updates) → cosine to 3e-5 |
| Entropy bonus | linear 0.02 → 0.002 (over total hands) |
| Sampling temperature | linear 1.3 → 1.0 |
| Exploration ε (uniform over *legal* actions mixed into the behavior policy) | linear 0.15 → 0.01; gradient uses log-prob of the mixed behavior policy |
| Value loss coef | 0.5 |
| Update cadence | every `--accum 4` iterations of 10 hands = 40 table-hands → 1,250 updates over 50k hands. Gradients are noisy; raise `--accum` (e.g. 10–20) for steadier updates |
| Early stopping | **none**; always runs `--hands` |
| Evaluation | **every 10 hands**: rolling mbb/hand per net (last 2,000 seat-hands, from training play) → `eval.csv`. Every 500 hands: greedy (argmax, ε=0, T=1) 200-hand fixed-deal eval |
| Snapshots | best 3 per net by greedy eval score (`snapshots/netK_h<hands>_mbb<score>.pt`, index `best3.json`); full resumable `latest.pt` every 5,000 hands (`--resume`) |

## Run

From `poker/v9nn/` after `pip install -r requirements.txt` (CUDA torch on the 4080 box):

```bash
python train.py --hands 50000 --seats 6 --device cuda --out runs/full_4080
```

Resume: add `--resume`. Research-only 4-seat (off the tip path): `--seats 4`.

CPU smoke:

```bash
python train.py --hands 500 --greedy-every 100 --out runs/smoke
```

`--device auto` (default) picks CUDA when available. The simulator is Python and batches are tiny, so wall-clock is dominated by the sim. CUDA helps the update step. Expect the 50k run to take on the order of minutes to tens of minutes.

Export (after a real snapshot exists):

```bash
python export_js.py --ckpt runs/full_4080/snapshots/net0_h....pt --out export/net0.js --check
```

## Size / budget

- Params per net: **98,567** (fc1 120·256+256=30,976; fc2 65,792; policy 1,542; value 257). Value head is not exported (**98,310** weights in the JS file).
- Inference is one 120→256→256→6 MLP per act. Local parity on this landing (CPU node, 805 six-max views, seeded Gaussian stub): feature max-abs **2.29e-7**, logit max-abs **7.75e-7**, 0 invalid actions, **0.163 ms/act** including features. Limit is 0.2 s/act. The pack's earlier node-20 note was ~0.27–0.29 ms at width 256. Cumulative budget (20 s CPU, 4 MiB source) has room at width 256; width 512 is the one that gets tight on source size.
- `runs/` checkpoints stay on the compute node. Do not commit them.

## Known concerns / assumptions

- Train transfer risk: this sim's `canRaise` / min-raise / `legal` strings are a reading of the rules, not the official engine. All-in-without-reopen now matches the live cover-jam shape, and a short all-in still may not match live chip-for-chip. A policy trained here can be surprised by live `legal`.
- Platform `pot` (this sim includes current-street bets) and the `raise` vs `bet` label follow the pack's reading of `example_poker.js`. Live unopened checks in the saved traces use `raise`, not `bet`.
- The net is stateless (no `recent`), which matches the phase-reset rule.
- Self-play among only 6 co-trained nets can converge to exploitable conventions. No frozen baseline opponent yet. Greedy self-play scores are not a leaderboard result.
