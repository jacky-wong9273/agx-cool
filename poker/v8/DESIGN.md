# poker-v8 continuous bet sizing

Offline trainer under `poker/v8/`. **Not the tip.** Does not replace `poker/runscript.js`, does not post to agx.cool, and does not merge to `main`. `tank/` is untouched.

The previous 6-way head (fold / check-call / raise 0.5× pot / 1× pot / 2× pot / all-in) is **superseded**. On the 4080 discrete run, `net4_h14000` greedy play collapsed to shove/fold: the three raise buckets won about 0% of ~40k decisions. A real amount has to be an output of the net, not three fixed bins plus a jam.

Old `runs/full_4080/` snapshots are that discrete head (`pi.weight` is `[6, 256]`). `train.py --resume` refuses them. Start a fresh `--out`.

## Table and reward

Classical `rsi-poker-4.1` / `poker-4-cash`, 6-max.

| Rule | Value |
|---|---|
| Blinds | 50 / 100, no ante |
| Seats | 6 (BTN / SB / BB / UTG / HJ / CO). `--seats 4` is research-only |
| Starting stack | **10,000 = 100bb, hard reset every hand.** `play_hand` always starts from `STACK` unless a test passes an explicit stack list. Training never passes one, so nothing carries between hands |
| Hand result | Per-seat **chip delta** = chips paid back − chips invested. The engine asserts the six deltas sum to 0 |
| Logged metric | `mbb/hand = delta / 100 * 1000` (BB = 100). A fold-out is SB −50, BB +50, everyone else 0 |
| Update reward | `delta / 1000` (10bb units). Same zero-sum engine, one terminal reward copied onto every decision that seat took |
| All-in | Legal whenever the actor still has chips, **including when `canRaise` is false** (cover jam, no reopen). A short shove has `canRaise` true and lists `raise`; the sized class stays off because the interval is empty |

`stack + invested` stays equal to the starting stack for the whole hand (blinds included). Payout is applied only in the returned delta.

## Network

Shared trunk, same 120-float features as the discrete trainer (`features.py`; the last component is still `allin ∈ legal`).

| Piece | Shape |
|---|---|
| Trunk | 120 → 256 ReLU → 256 ReLU |
| Class head | 4 logits: fold, check/call, raise/bet, all-in |
| Size head | 2 units: `μ`, `log σ` of a latent `z`. Used only if the class is raise |
| Value head | scalar on the same trunk. A2C baseline only. **Not exported** |
| Params | **98,567** (same count as the 6-way net: the 2-wide size head replaces the two extra discrete logits). Export omits the value head (**98,310** weights) |
| Init | Hidden `N(0, 2/fan_in)`. Class and size weights `N(0, 0.01²)`, biases 0, except `log σ` bias = `log(0.8)`. `μ ≈ 0` at init, which is a **1× pot** raise (below) |

Illegal classes are masked to probability 0 before the softmax. The behavior policy mixes in `ε` uniform over the legal classes. A sampled class that the mask forbids aborts the hand; the engine also counts it and the hand assertion fails. Clamping a wild `raise_to` into range is not a fault (the trainer does not rely on that clamp).

## Size map

Let the legal non-all-in street totals be the integers `[lo, hi]` with

```
lo = minRaiseTo
hi = maxRaiseTo - 1
```

All-in is the class head, so the size head never emits `maxRaiseTo`. If `hi < lo` there is no sized raise and the raise class is off.

`z = 0` is defined to be a **1× pot** raise-to, clipped into that interval so the anchor stays inside `(0, 1)`:

```
cur  = me.bet + toCall
raw  = cur + 1.0 * (pot + toCall)          # same pot-after-call sizing as the old buckets
u0   = clip((raw - lo) / (hi - lo), 1e-4, 1-1e-4)
u(z) = u0 / (u0 + (1 - u0) * exp(-clip(z, -20, 20)))
to   = round(lo + u(z) * (hi - lo))        # then clamped to [lo, hi]
```

`u(z)` is `sigmoid(logit(u0) + z)` written so that `z = 0` returns `u0` exactly (no logit/sigmoid round-trip). When 1× pot already sits inside the interval, `z = 0` rounds to that pot-sized total. Preflop unopened (pot 150, to-call 100, min-raise 200, stack 10,000) that total is **350**.

Why this map, and not a sigmoid straight onto `[minRaiseTo, maxRaiseTo]` or a pot fraction clamped from `[0.25, 4]`:

- Half of `[200, 9999]` is about a 50bb raise. A zero-init gaussian on that interval shoves by default. The anchor makes `μ = 0` a pot-sized bet instead.
- A fixed pot-fraction window cannot represent every legal integer (a 4× cap cannot bet 20bb into a 2bb pot without saturating). Every integer in `[lo, hi]` is reachable here: `u(z)` covers `(0, 1)` as `z` runs over the reals.
- Scoring the gaussian latent `z` (the variable the policy actually samples) keeps the policy gradient valid when many latents clamp to the same chip total. A clamp-then-pretend-it-was-interior density would not.

`σ` is `exp(clamp(log σ, -2, 1.5))`, so it stays in about `[0.14, 4.5]`.

## Training

On-policy A2C / REINFORCE with a learned baseline. Same schedule as the discrete trainer (AdamW 3e-4 → 3e-5, entropy coef 0.02 → 0.002, temperature 1.3 → 1.0, ε 0.15 → 0.01, value coef 0.5, advantage standardized per update). Anneals are linear in `hands / --hands`, so a 1M run is still early in the anneal at hand 50,000. The 50k command and the 1M command are separate runs, not a prefix of each other.

Sample a class, then a size if the class is raise:

```
π_b(class) = (1-ε) softmax(logits / T) + ε uniform(legal)
z ~ (1-ε) N(μ, σ T) + ε N(0, 1.5)
log π_b(a) = log π_b(class) + 1[raise] log π_b(z)
```

The ε component on `z` is centered at 0 (the 1× pot anchor, std 1.5), not uniform on `[minRaiseTo, all-in)`. A uniform draw on that interval is mostly a random near-jam, which is already the all-in class. Fold, check/call, and all-in contribute only the class term. The size head is unused there.

Greedy eval (and the exported `act`) takes **argmax class** and **`z = μ`** (mean and mode of the gaussian). That is the median of the monotone size map, not the mean of the rounded chip total. At initialization it is the 1× pot anchor.

Entropy bonus is the masked-softmax entropy plus `0.5 * π(raise).detach() * H(N(μ, σ))`. The detach stops the bonus from rewarding the class head just for opening the raise class. `H` is the gaussian entropy `0.5 (1 + log(2π)) + log σ`.

The trainer prints `dist[f,c,r,a]` and `raise_potx` (mean pot-fraction of **behavior** raises, including the ε pot-centered draws; 1.0 is 1× pot). Greedy size is `z = μ`, which starts at 1× pot. `illegal` is a real counter; a non-zero value aborts.

## Export

`export_js.py` writes one `act(view)` file with the trunk, the 4 logits, and the size head inlined. Value weights stay out. Greedy path:

- fold → `{type:'fold'}`
- check/call → `{type:'check'}` or `{type:'call'}`
- all-in → `{type:'allin'}` (not gated on `canRaise`)
- raise → `{type:'raise'|'bet', to:<int>}` using the same `z = μ` map as Python

`passive_` is unchanged: check if free, else fold, call, all-in. `--check` compares features, class logits, size-head outputs, the size map (including `z = 0`), and the greedy action. A mismatch or an action outside `legal` / `[minRaiseTo, maxRaiseTo-1]` fails the process.

Local CPU smoke on this tree: 300 hands, 2,716 decisions, `illegal=0`, behavior `raise_potx` about 1.1 (near the 1× pot anchor, not a jam). Parity on that snapshot, 718 six-max views: feature max-abs 2.29e-7, logit max-abs 7.08e-7, size max-abs 7.26e-7, 0 size-map mismatches, 0 action mismatches, 0 illegal actions, 0.173 ms/act. The live cap is 0.2 s/act and 4 MiB of source. The seeded stub is 981 KiB.

## Slurm

`train_50k.sbatch`, `train_1m.sbatch`, and `train.sbatch` (the last honors `HANDS` / `OUT`) call `slurm_train_body.sh`. Partition is the placeholder `EDIT_PARTITION` on purpose. See the README for submit, `squeue`, and log paths. The body asks for `--seats 6 --device cuda` and does not pass a stack override.
