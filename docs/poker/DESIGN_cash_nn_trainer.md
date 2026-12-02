# Cash-table neural-network trainer (`poker.train`) — design

Scope: AGX Cool Multiplayer Texas Hold'em only (`poker-4-cash` / `rsi-poker-4.1`).
Rules engine: `poker.sim` (4- to 6-max no-limit Hold'em, blinds 100/200, every
stack refilled to 10000 at the start of every hand, no information carried
between rounds or hands).

This is a training stack. It does not read, edit, or tip `poker/runscript.js`,
and nothing here claims a Nash equilibrium or that a trained policy is ready
to tip. A checkpoint can be exported to a separate, new AGX `act(view)` file
for evaluation (section 14). That export is not a tip, and the exporter
refuses to write `runscript.js`. Earlier poker data, nets, farms, CFR
blueprints, and paradigms in the repo were not used as inputs or as a bar.

Code: `poker/train/` (run commands in `poker/train/README.md`).

## 1. Choices at a glance

| Piece | Choice |
| --- | --- |
| Framework | PyTorch (one CUDA learner) + NumPy (simulation-side math) |
| Algorithm | League self-play PPO (actor-critic): dual-clip surrogate, GAE(λ=0.9, γ=1), Huber value loss, entropy bonus, magnet KL |
| Data | `poker.sim` `CashTable`s in CPU actor processes, 64 tables per actor, batched CPU inference |
| Inputs | One seat's `observation(seat)` only, through a documented, tested encoder |
| Network | 2.55 M parameters: residual MLP trunk (width 512, 3 blocks) + 2-layer action-history transformer (width 64) + policy and value heads |
| Actions | fold, check/call, 6 pot-fraction raises, all-in (9 discrete actions, masked) |
| Reward | Chip result in stack units; all-in luck removed using public showdown information only |
| Evaluation | Duplicate deals (seat rotation) against fixed scripted panels and league snapshots, mbb/hand ± standard error |
| Checkpoints | Atomic `latest.pt` every 10 min, hourly snapshots, `best.pt`, `final.pt`; full resume, including elapsed time |
| Logs | JSONL: `train.jsonl` per update, `hands.jsonl` per 1000 hands per actor (first line names the version), `eval.jsonl` |
| Budget | Wall-clock schedule: 23.5 h training + 30 min final evaluation on one RTX 4080 16 GB |
| Export | `export_js.py`: any checkpoint → a new standalone AGX `act(view)` JS file, checked against PyTorch in Node and held to admitted poker v10's size, load, and `act` CPU in QuickJS before it is written; not a tip. The full24h network does not fit; section 17 gives the cut that does |

## 2. Why this paradigm

Multiplayer no-limit Hold'em with 4–6 seats has no tractable exact
equilibrium computation. The options weighed for one GPU and one day:

- Tabular CFR / MCCFR blueprints: they need a card and bet abstraction plus
  days on many cores and large RAM for 6-max. They don't fit, and the
  instructions rule out reusing old blueprints.
- Deep CFR / DREAM-style regret networks: with outcome or external sampling
  over 6 seats, variance and traversal cost per iteration are high. One day
  would give few effective iterations.
- Search-based methods (ReBeL, depth-limited solving): these need public
  belief states and subgame solves at every decision. That is too much
  machinery and compute for a single-GPU day, and they would also change how
  the policy acts at play time.
- End-to-end actor-critic self-play with a clipped surrogate (the approach of
  AlphaHoldem-style agents): it scales with however many CPU hands we can
  simulate, uses the GPU efficiently with large batches, and is simple to make
  leak-free because the network sees only the acting seat's observation.

PPO was picked, with three stabilizers that are standard for self-play in
imperfect-information games:

1. **Dual clip** (Ye et al., MOBA PPO): for negative advantages the surrogate
   is bounded by `dual_clip · A`. This stops a stale, very unlikely action
   from dominating a step when policy lag is nonzero.
2. **Magnet KL** (MMD by Sokota et al.; R-NaD in DeepNash): a KL penalty
   toward a slowly moving "magnet" policy. It starts as uniform over legal
   actions and is replaced by a frozen copy of the policy every 2 hours. This
   damps the cycling that plain self-play shows in games with many mixed
   strategies.
3. **A league**: hourly snapshots and fixed scripted styles share the table
   with the current policy, so the policy is trained against more than its
   latest self.

Exploration comes from the entropy bonus (0.01 → 0.002), sampling from the
stochastic policy, and the opponent mix. No heat penalty or exploration-jump
levers are used. On Jacky's non-binding preference: **followed**. The effort
went into engineered, leak-free features (section 4). They give the network
directly usable signals (equity against the actual number of live opponents,
pot odds, draws, board texture, betting-history geometry) where exploration
levers would only shape the search.

## 3. Data generation and leak-freedom

Each actor process owns `tables_per_actor` (64) `CashTable`s with 4, 5, or 6
seats (weights 0.2 / 0.2 / 0.6). On every tick it advances each table by one
decision:

1. `observation(seat)` for the seat to act: the only per-decision input.
2. Encode all 64 observations as one batch (section 4) and round features to
   float16 once, so actor inference and learner replay see identical bytes.
3. Group seats by policy (current net, a league snapshot, or a scripted bot),
   run one CPU forward pass per network group, and sample actions with Gumbel-max.
4. Map each discrete action to a legal `poker.sim` action (section 5) and act.
5. When a hand ends, compute rewards from `result()` and the public action list
   (section 7) and close one episode for each seat played by the current
   policy.

Episodes from every seat played by the current policy are training data (one
seat per table is always the current policy; the others are the current
policy with probability 0.7 → 0.5). Chunks of ≥ 2048 learner decisions go to
the learner through a bounded queue.

How information is kept out of the features:

- The encoder reads only these keys: top level `seats, seat, street, button,
  pot, level{sb,bb}, startingStack, me, board, players, actions, toCall,
  minRaiseTo, maxRaiseTo, canRaise, legal`; `me.{cards, stack, bet, invested}`;
  `players[].{seat, stack, bet, invested, state}`; `actions[].{seat, street,
  type, to}`. It does not read the session hand counter or position strings.
  A test wraps observations in a recording dict and fails on any other read.
- Hand-strength features are Monte Carlo estimates with **common random
  numbers**. A fixed, seeded priority table orders the cards the seat cannot
  see, so every feature is a pure function of (own hole cards, dealt board,
  live-opponent count). It never depends on where hidden cards actually are.
- A test deals pairs of decks that agree on one seat's hole cards and the board
  but reshuffle every other card (other seats' holes and undealt cards). It
  plays the same public action script on both and requires byte-identical
  encodings at every decision of that seat (36 random deals over 4/5/6 seats,
  60+ decisions, 20+ of them postflop). A companion test checks that changing
  the seat's own cards does change the encoding.
- Encoder caches are keyed on own cards + board + opponent count only. A test
  checks that a fresh encoder and one warmed on 30 earlier hands agree.
- The network is feed-forward per decision with no recurrent state, and tables
  are refilled every hand, so nothing carries across hands. Opponent modeling
  across hands is deliberately absent.
- Scripted bots decide from the same encoder output, so they see nothing the
  learner cannot.
- Rewards use `result()` after the hand: shown live hands, board, side-pot
  layers, deltas. These are public at that point, and rewards are training
  targets, never policy inputs. Folded hole cards are not in `result()` and
  are not used.
- No privileged (perfect-information) critic. The critic sees exactly what
  the actor sees. That gives up some variance reduction but keeps hidden
  information out of every network input.
- A static test fails if any non-test file in `poker/train` references
  `operator_record`, hole-card arrays, the card pile, or RNG state.

## 4. Observation encoding (`features.py`)

Per decision, from the acting seat's observation:

- **Scalars (378)**
  - Globals (59): seat count, street, position, players live / in / all-in,
    pot and bet geometry (pot, to-call, pot odds, stack-to-pot ratio,
    effective stack, current bet, minimum raise, last raise size), per-street
    raise / call / check counts, initiative flags, VPIP counts.
  - Seat block (6 × 24, in seat order starting from the actor): state,
    position, stack, bet, invested, VPIP, aggression this street and in
    total, calls, last action type.
  - Strength block (71): preflop equity of the 169-class hand against 1–5
    random hands (table built once by Monte Carlo, `data/preflop_equity.json`)
    and against the current live-opponent count; preflop percentile; postflop
    `hs` (exact share of random holdings beaten now), `eq1` / `eqn` (CRN
    equity against 1 and against the live count with random runouts); equity
    minus pot odds; made-hand category; hole ranks; suited and pair flags;
    draws (flush, nut flush, backdoor, straight outs, overcards); pair type
    (over, top + kicker, middle, weak, under); board texture.
  - 104 card planes (hole, board).
- **Hand class**: 169-grid index, embedded (16-d).
- **Action tokens**: the most recent 32 public actions. Each has relative seat,
  button distance, street, and type codes (embedded) plus six sizes: street
  total and chips added (in stacks), chips added and raise increment relative
  to the pot at that moment (log1p), pot before the action, and whether the
  actor is now all-in.
- **Legal mask** over the 9 discrete actions.

The vectorized hand ranker (`fasteval.py`, about 10 M seven-card hands per
second on one core) matches `poker.sim.cards.evaluate` on random 5/6/7-card
hands (tested).

## 5. Action abstraction (`actions.py`)

Nine indices: fold; check or call; raise/bet to `curbet + f · (pot + toCall)`
for f ∈ {0.33, 0.5, 0.75, 1, 1.5, 2.5}, clamped into the simulator's sized range
`[minRaiseTo, maxRaiseTo)`; all-in. Sized indices whose clamped totals coincide
are masked down to one, and all-in is masked when calling already commits the
stack, so probability mass isn't split between identical actions. A test
plays 450 random hands with random legal indices and gets no illegal action.

## 6. Network (`model.py`)

- Scalars ⊕ hand-class embedding → Linear → GELU (512).
- Action tokens → code embeddings + Linear of sizes (64), a learned start
  token, learned positions, 2 pre-norm transformer layers (4 heads, FF 128).
  Then the start-token output ⊕ masked mean → LayerNorm → Linear → GELU (256).
  Tokens are left-aligned and each batch is cut to its longest history, so
  padding never changes the output (tested).
- Fuse → 3 pre-norm residual MLP blocks (512) → LayerNorm.
- Policy head (512 → 256 → 9, illegal logits set to −1e9) and value head
  (512 → 256 → 1, in stack units).
- 2,548,186 parameters. Forward cost is about 9.8 MFLOP per decision with
  a full 32-token history and 6.7 MFLOP at 12 tokens (measured with
  `torch.utils.flop_counter`).

The size is deliberately modest. Self-play throughput on the CPU, not GPU
compute, bounds a one-day run (section 10). A bigger network would mainly slow
the CPU-side inference the actors do for every seat at every decision.

## 7. Rewards (`rewards.py`)

Reward = the seat's chip result for the hand ÷ 10000, given at the seat's last
decision (γ = 1 within the hand; each hand is its own episode because stacks
are refilled).

All-in luck adjustment (variance reduction, on by default): if the hand goes
to showdown and the last decision came before the river, the realized runout
is replaced by the expected payout over runouts. One or two remaining cards are
enumerated; a preflop all-in samples 256 boards. Shown hands and the board at
the last decision are held fixed. Every side-pot layer is paid to the best
eligible hand per runout, ties split, so adjusted results still sum to zero.
Folded cards count as unseen, ignoring their small card-removal effect. A test
checks this against `poker.sim.holdem.settle` enumerated over every river for
turn all-ins with side pots (to within one chip, the simulator's odd-chip rule).

## 8. Loss and optimization (`ppo.py`)

Per update (batch ≥ 131,072 learner decisions):

1. Episodes whose oldest step is more than 3 policy versions behind are
   dropped whole.
2. A pre-pass with the current network recomputes values (so GAE uses the
   current critic) and the magnet's log-probabilities.
3. GAE(λ = 0.9, γ = 1) per episode; advantages are normalized per batch.
4. 3 epochs × 8 shuffled minibatches of 16,384 with
   `loss = −dual_clip_PPO(clip 0.2, dual 3.0) + 0.5 · Huber(V, G; δ=1)
   − c_ent · H(π) + c_mag · KL(π ‖ magnet)`.
5. AdamW (weight decay 1e-5, ε 1e-5), gradient clipping at 1.0, bf16
   autocast on CUDA, TF32 matmuls.

Schedules are functions of `progress = elapsed / (budget − final_eval_reserve)`,
so the run is complete at 24 hours whatever the hardware's throughput:
learning rate warms up over the first 1% then follows a cosine from 3e-4 to
3e-5; entropy 0.01 → 0.002; magnet weight 0.05 → 0.01; opponent mix (below).

## 9. League and opponent mix

Each non-learner seat is the current policy with probability 0.7 → 0.5, a
scripted bot with 0.3 → 0.15, and otherwise a league snapshot. Before the
first trained snapshot exists, the snapshot share goes to the current policy.

- Snapshots `snapshots/sNNN.pt` every 60 minutes (`s000` = initial weights,
  used only as an evaluation baseline).
- `league.json` lists up to 16 snapshots: the 3 newest at double weight, plus
  evenly spaced older ones. Actors poll it, keep 4 snapshots loaded, and
  resample every 4000 hands. A snapshot stays loaded until every hand already
  dealt against it has finished.
- Scripted styles (`bots.py`): tag, lag, station, maniac, nit, random. They
  give stable early opposition and an external yardstick; they are not a
  strength bar.

## 10. 24-hour / 16 GB budget

### Measured on the development VM

The development VM is a 4-core Intel Xeon cloud VM with no GPU (PyTorch
2.15 CPU, NumPy 1.26), running the `full24h` network:

| Quantity | Measured |
| --- | --- |
| Self-play per actor process (1 core) | 3,600–4,000 decisions/s total; 2,800–3,000 learner decisions/s; 410–450 hands/s |
| Encoder | ~100 µs per decision (Python history replay dominates) |
| Duplicate evaluation (1 core) | ~465 hands/s |
| Host RAM per actor | ≤ 0.7 GB peak |
| Learner-seat decisions per seat-hand | ~1.7 |
| Activations saved for backward, minibatch 16,384, all 32 token slots | 2.41 GiB under bf16 autocast (4.25 GiB fp32) |
| Forward FLOPs per decision | 9.8 M (32 tokens), 6.7 M (12 tokens) |

These are early-training numbers with an untrained policy. Hand length and
the equity-cache hit rate move as the policy changes, so the trainer logs
real rates (`learner_decisions_per_second`, `hands_per_second`) on every
update.

### Projection for one RTX 4080 host

By default the trainer runs `CPU threads − 2` actors, one learner process, and
one evaluation process. With 3,000 learner decisions/s and 420 hands/s per
actor, over 23.5 hours of training (84,600 s):

| Host CPU threads | Actors | Learner decisions/s | Learner decisions | PPO updates (131,072) | Hands simulated |
| --- | --- | --- | --- | --- | --- |
| 10 | 8 | 24 k | 2.0 B | ~15,500 | ~285 M |
| 16 | 14 | 42 k | 3.6 B | ~27,000 | ~500 M |
| 24 | 22 | 66 k | 5.6 B | ~42,600 | ~780 M |

SMT siblings deliver less than full cores, so take the right-hand rows as
upper bounds.

The job submitted to the 4080 node uses the tank resource line exactly: 4
CPUs, 48 hours, one GPU, partition `batch`. The node rejected a 16-CPU request,
so the rows above are a scaling model, not a request to submit. Actor count
follows `SLURM_CPUS_PER_TASK` when Slurm set it, otherwise the process affinity
mask, and only then the machine's `os.cpu_count()`. With 4 CPUs that is 2
actors: about 6k learner decisions/s, about 0.5 B learner decisions, about 70 M
hands, and about 4,000 updates in 23.5 h. The 48-hour figure is only the Slurm
cap. The trainer still stops itself at 24 hours.

GPU time per update, worst case (every history 32 tokens): the pre-pass runs
2 forward passes (policy and magnet) and the epochs run 3 × (forward + backward
≈ 3 forward), about 11 forward-equivalents per decision, so
11 × 131,072 × 9.8 MFLOP ≈ 14 TFLOP. The 4080's dense bf16 tensor peak is
about 97 TFLOPS; at a realistic 15–25% for these narrow layers, plus launch
overhead for 24 optimizer steps, that is **about 1–2 s per update**. At the
submitted job's 6k learner decisions/s a batch takes about 20 s to generate, so
the GPU is idle most of the time and CPU self-play is the binding resource. When there are
enough actors to outrun the learner, backpressure engages: the learner holds
at most one batch in reserve, and actors then block on the bounded queue, so
policy lag stays within its bound.

GPU memory (16 GB):

| Item | Size |
| --- | --- |
| Weights, magnet copy, gradients, AdamW moments (5 × 10.2 MB) | ~0.05 GB |
| Resident batch (≤ 1.5 × 131,072 rows × 1,445 B float16 features) | ~0.28 GB |
| Minibatch activations (16,384 decisions, all token slots full, bf16) | 2.4 GiB saved, ~5 GiB transient peak with backward temporaries |
| Pre-pass (inference, 16,384 rows) | < 1 GB transient |
| CUDA context and allocator slack | ~1 GB |
| **Total** | **~6–7 GB of 16 GB** |

At startup the trainer runs one full-size probe (resident batch plus a
forward and backward pass with every token slot filled). It records the peak
in the banner and aborts above `gpu_memory_limit_gb = 14.5` with a hint to
lower `--minibatch`. Every update logs `gpu_peak_gb`. The headroom leaves room
for a desktop display on the same card; `--minibatch 32768` also fits if a
host's GPU turns out to be the bottleneck.

Disk: snapshots are 10 MB each (24 per run); `latest.pt` / `final.pt` /
`best.pt` are about 41 MB with optimizer and magnet state. `hands.jsonl` gets
one line per 1000 hands per actor, about 0.3 GB at 500 M hands. Plan for
1 GB per run.

Cadence across the day: checkpoint every 10 minutes (at most 10 minutes lost
to a crash), 23 hourly snapshots each with a periodic evaluation (1000 decks;
about 63 k hands, a few minutes on the evaluation core), 11 magnet refreshes,
then at 23.5 h `final.pt` and a final evaluation (4000 decks against the
scripted panels and the 0/25/50/75% snapshots, about 280 k hands, ~10–15
minutes) inside the 30-minute reserve.

## 11. Evaluation (`evaluate.py`)

Duplicate format: each deck is dealt once per rotation, and in rotation `r`
player `j` sits in seat `(j + r) mod n`. The candidate therefore plays every
seat's cards and position against the same opponents in the same order. The
per-deck mean over rotations removes most card luck, and standard errors are
taken across decks. Panel decks come from a per-panel seed, so checkpoints
evaluated with the same seed see identical deals.

Panels: 6-max against each scripted style (tag, lag, station, nit, maniac),
mixed scripted fields at 6/5/4-max, and 6-max against named snapshots
(initial weights and earlier hours). Results are in mbb/hand, raw and all-in
adjusted. `score` is the mean adjusted mbb/hand over the fixed scripted
panels only, so it is comparable across the run; it selects `best.pt`. The
run's output is `final.pt`, the policy at the end of the annealed schedule.
`best.pt` is a fallback and diagnostic. Beating scripted bots or earlier
snapshots is progress evidence, not an exploitability bound.

## 12. Checkpointing, logging, resume

- Every file is written to a temporary name and renamed into place.
- `latest.pt` holds the model, magnet, optimizer, full config, model shape,
  encoding version, and counters (elapsed seconds, updates, version,
  decisions, hands, snapshot list, timers). `--resume` restores all of it, so
  the 24-hour budget is total wall clock across restarts.
- Actor processes that die are restarted, and the restart is logged.
- `train.jsonl` and `hands.jsonl` start with the banner
  `poker-train cash-nn v1 (...)`, following the repo rule that poker train
  logs report every 1000 hands with the version on the first line.
  `hands.jsonl` blocks report mbb/hand raw and adjusted, VPIP, PFR, showdown
  rate, action frequencies, table sizes, and results against each opponent
  type.

## 13. The 24-hour run

On the 4080 node the checkout is `~/poker` (the repo root). Submit with no
resource override:

```bash
cd ~/poker && mkdir -p runs/slurm && sbatch poker/train/train_24h_4080.sbatch
```

The script's resource line is the tank line exactly:

```bash
#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL
```

4 CPUs means 2 actor processes. 48 hours is the Slurm cap; the trainer still
stops itself at 24 hours (23.5 h of training, then the final evaluation). The
script calls `bash poker/train/run_24h_4080.sh runs/cash24`, which resumes
from `runs/cash24/latest.pt` or starts

```bash
python3 -m poker.train.train --preset full24h --run-dir runs/cash24 --device cuda
```

`mkdir -p runs/slurm` is required before `sbatch`: Slurm opens the log files
in the submit directory before the script runs. Submit notes are in
`poker/train/README.md`.

## 14. JS export (`export_js.py`)

```bash
python -m poker.train.export_js --ckpt runs/cash24/final.pt --out export/cash24_final.js
```

This takes `final.pt`, `best.pt`, `latest.pt`, or `snapshots/sNNN.pt`. A
snapshot's config comes from the run's `config.json` or from `--config`. The
command writes one new standalone file; `runscript.js` is refused as an output
name. `poker/train/README.md` lists the flags.

The file is a port, not a reinterpretation. `export_runtime.js` reproduces
`features.py` (public replay, card features, CRN strength with the trainer's
own priority table, float16 rounding as in `selfplay.quantize`), the discrete
actions and their mask from `actions.py`, and the policy path of
`PolicyValueNet`. That path is the scalar trunk; the pre-norm transformer over
the action tokens with a start token, learned positions, and a masked mean;
the fuse layer, the residual blocks, and the policy head. GELU is exact
through an erf series. The value head is not exported. The weights are
inlined as one base85 blob. The large Linear matrices are float32, float16, or
int8 with a per-row scale: by default the most precise whose file is no larger
than admitted poker v10 and passes the gate below, or int8 when none is that
small. Everything else is float32. The full24h network is 3.4 MB even as int8,
and the gate rejects it. An int8 row is applied as `scale * (q · x)`, and the
reference module holds `q * scale` in float64, which is that same function.

The JS runs in float64. Before writing, the exporter evaluates 1000
`poker.sim` decisions in Node and in PyTorch with the weights exactly as the
file stores them. The float16 inputs must be identical. The JS must match the
module evaluated in float64 within 1e-9, which shows the port computes the
same function; observed gaps are around 1e-14. It must match the float32
module that self-play runs within 1e-4; observed gaps are around 1e-6. Greedy
choices, sampled choices, decoded actions, and legality must also agree. For
a float16 or int8 export, the exporter separately reports the drift from the
checkpoint's float32 weights. Quantization changes the policy slightly, so
that drift has to be read; it is not hidden inside the parity tolerances.

The Node check is not admission. rsi-poker-4.1 initializes the strategy in
QuickJS (runner `rsi-quickjs-2`) with a 2 second limit, then allows 0.2
seconds per `act`. A QuickJS time interrupt is not a catchable exception, so
the `try` around `cnLoad_` does not turn an overrun into the passive
fallback. The posted full24h file (`cash24_best.js`, sha256 `730b8586…`)
spent about 0.63 seconds in `cnLoad_` on pip quickjs 1.19.4, which is the
local side of the 3.2× platform factor in
`tank/scripted/engine/constants.py`. That projects to just over 2 seconds.
Official MAIN admission rejected it `init_failed` at run 0, seed 0, step 0
(`request_id` `bae5137d-1cb4-5c3f-a026-a51f626263c4`); the same bytes load in
Node in about 55 ms and return a legal action, which is why the parity check
passed. Most of the 0.63 seconds was the base64 loop, one input character at
a time.

The next export, `cash24_best_fast.js` (sha256 `c25b7c72…`, 3,635,222 bytes,
s011 `best.pt`, int8, request `ba8525f3-9fe7-525f-b3d3-95dc95559b19`), decoded
two base64 characters per lookup and expanded each int8 row from 256
pre-rounded values. Official MAIN admission rejected it the same way:
`init_failed` at run 0, seed 0, step 0. Every timing below is process CPU in
pip quickjs 1.19.4 (QuickJS 2021-03-27) on a dev machine. None of them were
measured on agx.cool.

- The file is well-formed for admission. It defines a top-level
  `function act(view)` like the live file and touches `module` only when it
  exists. It peaks at 13 MiB of heap and still loads under a 24 MiB limit.
  Parsing it without running the loader takes about 15 ms.
- Its init is the loader. It takes 0.40–0.49 s in a fresh process on the
  diagnosis VM (0.46–0.60 s inside a long-running one) and 0.70–0.75 s on
  the exporting host. About 230 ms is the base64 loop, about 195 ms the
  per-weight int8 loop, and about 18 ms the float32 reads.
- ×3.2 did not predict the rejection. On the diagnosis VM it projects to
  1.3–1.6 s, under 2 s; ×4.8 gives 1.9–2.4 s. So the platform charged more
  than about 4–5 times this VM's load CPU for that file. The live
  `runscript.js`, which was admitted, loads in about 60 ms here, which
  bounds the factor only loosely, at under about 33.
- One mechanism that produces such a factor shows up in pip quickjs itself.
  `set_time_limit` reads C `clock()`, the CPU time of the whole process, and
  `eval` releases the GIL. So contexts initializing at the same time in one
  process are each charged for all of them. Six contexts loading
  `c25b7c72…` at once under `set_time_limit(2)` are mostly interrupted (0–2
  of 6 finish). Six loading the live `runscript.js` all finish. This is a
  property of the package, not a claim about how the platform schedules
  seats.

The loader now does one base85 pass and no per-weight JavaScript loop. The
blob is Z85-alphabet base85: 5 characters per little-endian 4-byte word, no
quote or backslash, and a character outside the alphabet makes the word NaN,
which throws. Float32 tensors start on 4-byte boundaries and are
`Float32Array` views of the decoded bytes. An int8 matrix becomes
`new Float32Array(new Int8Array(...))`, a conversion done in C. An
`Int8Array` operand would send every multiply in `act` down QuickJS's slower
mixed int/float path. Each row's scale multiplies that row's dot product, so
the JS computes with `q * scale` exactly rather than with `fround(q * scale)`.

Repacking the s011 tensors of `c25b7c72…` into this layout gives a 3.41 MB
file that loads in 0.18–0.21 s on the diagnosis VM. Against `c25b7c72…` on
the exporter's 1000 check views in Node, with the same uniform draws, it
makes the same greedy and sampled choices and the same decoded actions on all
1000; the largest legal-logit gap is 4.1e-7 relative. That gap is float32
rounding of `q * scale`, which the old file did and the new one does not.

### The base85 export was rejected too

That export, `cash24_best_v2.js` (sha256 `71cb483c…`, 3,410,308 bytes, s011
`best.pt`, int8, exported at `d2e7ba55`), passed the gate the exporter had
then: load CPU at most 0.5 of the `c25b7c72…` loader's, interleaved, and
under 2 s at ×3.2. On the exporting host it loaded in 0.288 s median, 0.355
of that reference, and six contexts loading it at once under
`set_time_limit(2)` finished in 1.95 s of process CPU. Official MAIN admission
rejected it `init_failed` at run 0, seed 0, step 0 (`request_id`
`ede4de33-415e-5bc9-b00a-652f84a8e6f4`, receipt PR #252). A gate that
measures distance from a known failure cannot show that a file fits.

The only official evidence of what fits is what admission passed. Every
number below is pip quickjs 1.19.4 on the diagnosis VM, not agx.cool.
Slowest `act` is over the opening view and the longest flop and river
histories of a fixed sample; mean `act` is over 100 fixed `poker.sim` views.

| File | Official outcome | Bytes | Top-level load | Compile only | Smallest heap limit that loads it | Slowest / mean `act` | 6 contexts under `set_time_limit(2 / 3.2)` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| poker v9 `c85b255a…` | admitted | 999,615 | 48–62 ms | 55 ms | 6.2 MiB | 5 / 5 ms | 6 of 6 load |
| poker v10 `9fb1d1cd…` | admitted; hash-verified jobs with 0 decision faults through 2026-11-12 | 1,184,992 | 54–62 ms | 63 ms | 6.7 MiB | 31 / 13 ms | 6 of 6 |
| poker v11 `94f279a8…` (live) | admitted | 215,829 | 14–16 ms | 15 ms | 1.3 MiB | 0.6 / 0.1 ms | 6 of 6 |
| tank v13 `3f7fbae5…` (v10–v12 the same loader) | admitted | 487,860 | 4 ms; the weights decode in the first `act`, 48 ms | 5 ms | 1.3 MiB | not poker | 6 of 6 |
| `730b8586…` | rejected `init_failed` | 3,633,257 | 612–677 ms | 25 ms | 15.6 MiB | 177 / 106 ms | 0 of 6 |
| `c25b7c72…` | rejected `init_failed` | 3,635,222 | 413–437 ms | 24 ms | 15.6 MiB | 179 / 103 ms | 0 of 6 |
| `71cb483c…` | rejected `init_failed` | 3,410,308 | 191–197 ms | 23 ms | 15.1 MiB | 182 / 112 ms | 0 of 6 |

What the table separates:

- **(A) A published cap overflowed: not supported.** All three rejected files
  are under the 4 MiB source cap (3.25–3.47 MiB) and load under a 16 MiB heap
  limit, an eighth of the 128 MiB cap.
- **(B) The weights cost too much CPU at init: supported.** Each rejected
  file spends 3.4–11.4 times admitted v10's top-level CPU, nearly all of it in
  the loader: compiling takes 23–25 ms, less than v10's 63 ms. Every admitted
  file spends at most v10's. The weight volume sets that cost; decoding 3.37 M
  base85 characters alone takes about 92 ms here, more than v10's whole load.
  If admission charges a fixed multiple of this VM's top-level CPU, these
  outcomes put it between about 10 (2 s / 197 ms) and 32 (2 s / 62 ms). The
  tank's 3.2, calibrated on `act` calls, is below that range.
- **(C) Something else: no candidate found, not excluded.** The rejected
  files define `act` as the admitted ones do and need 10 KiB of stack;
  `71cb483c…` is pure ASCII. The receipts say only `init_failed`, so they
  cannot rule out an unpublished limit on source bytes or line length
  (admitted files are at most 1.18 MB with one 1.17 M-character line,
  rejected ones at least 3.41 MB). The gate below holds a file to v10's size
  as well as its CPU, so it covers that case too.

On the seat questions:

- **Parse and load per seat.** In pip quickjs each `Context` is its own
  runtime, so every seat compiles and runs the whole file. Nothing published
  says whether the platform shares one compiled script between seats.
- **CPU or wall time.** pip quickjs's `set_time_limit` compares C `clock()`,
  the CPU time of the whole process across all threads, from the start of
  each `eval` or call, and compiling counts. `eval` releases the GIL, so
  contexts initializing in parallel threads are charged for each other. The
  published budget says "init 2 s" without saying CPU or wall; it calls the
  20 s seat budget CPU.
- **Does `set_time_limit` match admission?** Not as one context at ×3.2: that
  predicts `c25b7c72…` at 1.3 s and `71cb483c…` at 0.6 s, both under 2 s.
  Six contexts loading at once in one process, each under
  `set_time_limit(2 / 3.2)`, reproduce all seven outcomes on the diagnosis
  VM, while `c25b7c72…` and `71cb483c…` each load alone within that limit.
  v10 takes about 0.36 s of the 0.625 s there. That fits a platform that
  initializes a table's seats together in one process. It is a hypothesis:
  nothing published says how seats are scheduled. On the exporting host
  (about 1.5 times slower on `71cb483c…`), six contexts already took 1.95 s
  of process CPU, which leaves no room for any platform factor above 1.

### Gate

The exporter now holds a file to admitted poker v10, the largest and
slowest-loading poker file admission has passed. `export_admitted_v10.js` is
a byte copy of it (sha256 `9fb1d1cd…`, the `042dbe8` blob); the exporter
refuses to run if it changes. Both files run in pip quickjs 1.19.4 under the
128 MiB heap limit, interleaved in one process. The file must:

- be at most v10's 1,184,992 bytes;
- load its weights and define `act` within 1.05 times v10's median top-level
  CPU;
- stay within 1.05 times v10's CPU on its slowest `act` over the three views
  above, and within 1.05 times v10's mean `act` CPU over the 100 views;
- return legal actions on all of them.

The 1.05 is the spread of v10 timed against itself (0.96–1.03). A ratio of
two files on the same machine stays roughly put when the machine is faster
or slower. What remains host-dependent is that v10's load is mostly parsing
number literals and a cash-nn load mostly the base85 loop, which need not
scale the same way between CPUs. Passing means "no heavier than a file
admission passed", not "admission will pass it". The report also prints,
for both files, mean `act` times 270 decisions against the 20 s seat budget,
and the six-context simulation. Neither gates. `--skip-init-check` turns the
gate off, which is not for a file meant for posting.

On the diagnosis VM, v9, v10, and v11 pass. All three rejected files fail
every bound: 2.9–3.1 times v10's bytes, 3.4–11.4 times its load, 5.6–5.9
times its slowest `act`, and 7.9–8.3 times its mean `act`. `--weights auto`
keeps the formats whose file fits v10's size and writes the first that
passes. float16 rarely helps: QuickJS converts it element by element in
JavaScript, so it loads slower than float32 of the same weights.

### Act

The act side fails on its own, apart from init. The full24h forward pass
takes 73–186 ms on the three views and 103–112 ms on average here, against
v10's 31 and 13 ms. v10's official jobs made 266–281 decisions per seat in
240 hands. At 270 decisions the full24h policy spends about 28–30 s of CPU on
this VM, over the 20 s per-seat budget before any platform factor; v10 spends
about 3.6 s. The slowest `act` is 0.58 s at ×3.2, over the 0.2 s per-action
cap. Nearly all of it is the network, 6.7–9.8 MFLOP per decision (section 6),
which QuickJS, an interpreter without a JIT, runs at roughly 30 ns per
multiply-add. No loader change touches it.

So no loader change brings the 2,548,186-parameter export inside what
admission has passed. Its decode alone takes longer than v10's whole init,
and its `act` is 6–8 times v10's. It needs a smaller, cheaper network;
section 17 gives the cut. Re-exporting s011 `best.pt` now stops at the gate
and writes nothing.

## 15. Tests and smokes

| Test | What it proves |
| --- | --- |
| `test_features` | Encodings are byte-identical when only hidden cards differ; own cards do change them; only documented keys are read; no state carries between hands; no trainer source touches operator-only state; shapes, finiteness, batch equals single, token fields, public replay consistency |
| `test_components` | Fast evaluator matches `poker.sim`; preflop table landmarks (AA 0.85, 72o 0.35 heads-up); CRN equity is a pure function; discrete actions and bots are always legal; all-in EV matches enumerated `settle`; raw rewards when nothing is left to deal; masking and padding invariance; GAE matches a reference loop; stale episodes are dropped whole; schedules hit their endpoints; config round-trips; a Slurm CPU request sizes the actors; the sbatch script is the locked `batch` + conda `base` format |
| `test_trainer` | A short in-process run against fold-to-any-bet bots cuts the fold probability on probe spots by more than 4× and raises reward. A multiprocess `smoke` run writes `latest/final/best`, snapshots, logs with banners, 1000-hand blocks, and a final evaluation; refuses to overwrite a run without `--resume`; and resumes with accumulated elapsed time |
| `test_export` | On synthetic checkpoints (final, best, snapshot, and a full24h-shaped model), exported files match PyTorch in Node at float32, float16, and int8 within the section 14 tolerances. A 1e-3 logit nudge or an encoder change makes the check fail, and a failed check writes nothing. Output is byte-deterministic. `runscript.js` and existing files are refused, and the file runs without `module`. Hand ranks, CRN strength, float16 rounding, and erf match Python. The JS reads only the view keys the Python encoder may read. The full24h shape fits 4096 KiB as int8 and matches. With pip quickjs 1.19.4: the base85 decoder round-trips every blob length, on both byte-order paths; a bad character or length leaves `act` defined and legal. The gate's reference is byte-for-byte admitted poker v10 and an edited copy is refused; v10 passes its own gate. The full24h export fails the gate on all four bounds and nothing is written; the rejected files' blob layout fails on size and load; a small file that loads slowly fails on load only, and one that acts slowly fails on act only. The section 17 cut passes as float32 under every bound; `auto` moves to the next format when one fails; an export, and the CLI, write nothing when the gate fails, and the written file's opening action is legal |

## 16. Left out, and why

- **Writing `poker/runscript.js`, tipping, agx.cool posting**: out of scope.
  The exporter (section 14) writes a new file only, live `runscript.js` is
  untouched, and an exported file is not a tip.
- **Nash or exploitability claims**: there is no tractable best response for
  4–6-max no-limit; evaluation reports panel results only.
- **CFR-family blueprints, Deep CFR, decision-time search**: do not fit one
  GPU-day (section 2).
- **Privileged critic** (value from all hole cards): it would put hidden
  information into a network input.
- **Recurrent or cross-hand opponent modeling**: the game refills every hand
  and the brief requires no information between hands; the policy is
  stateless per decision.
- **GPU-vectorized simulator**: would raise throughput but would replace
  `poker.sim` as the rules engine.
- **PFSP and win-rate-weighted matchmaking, population-based training,
  hyperparameter search**: a recency-weighted league is the simpler choice for
  a single-run budget.
- **Continuous bet sizing**: six pot fractions plus all-in cover the useful
  range at this budget.
- **Heat penalty or exploration-jump levers**: features chosen instead
  (section 2).
- **`torch.compile`, fp8**: the GPU is not the bottleneck.
- **A `poker/vN` version folder, MODEL.md, or REPORT.md changes**: this is a
  training stack, not a shipping version.

## 17. Known limits

- The throughput, FLOP, and activation numbers were measured on a CPU-only
  VM. The GPU side is computed from those measurements, not timed on a 4080.
  The startup probe and per-update logs check memory and rates on the real
  machine.
- Self-play PPO in multiplayer games has no convergence guarantee. The magnet
  and the league are damping, not guarantees.
- CRN equity features carry a fixed Monte Carlo error per spot (64 samples,
  about ±0.06 at worst). The error is deterministic per spot, so it is a
  consistent bias the network can absorb, not per-call noise.
- A full24h export plays int8 weights, so it is close to `final.pt`, not equal
  to it. The int8 drift was a mean total variation of 0.017 and 97.5% greedy
  agreement on an untrained random full24h model, and 0.0008 and 99.9% on a
  trained `smoke` run. The 24-hour run's drift is whatever the exporter prints
  for it.
- The full24h network cannot be posted. Three exports of it failed admission
  `init_failed` (section 14), and its `act` in pip quickjs 1.19.4 (73–186 ms,
  103–112 ms on average) is 6–8 times admitted v10's. At v10's 270 decisions
  per job it spends 28–30 s of CPU per seat on the diagnosis VM, over the 20 s
  budget before any platform factor. In Node it took about 3.8 ms per `act`
  (worst 12 ms); Node is not the admission engine. None of these QuickJS
  numbers were measured on agx.cool.
- The gate is an envelope, not a prediction. It passes only what is no
  heavier than admitted v10 on the exporting machine, within v10's own timing
  spread. A file just under it is as close to the limit as v10 was, and
  nothing published shows how close that is. The host difference it does not
  cancel is between parsing number literals (v10) and running the base85
  loop (cash-nn). The 3.2× factor is the tank calibration against
  rsi-quickjs-2 on `act` calls; three rejections show init is charged more.

### Next cut

Random-weight exports through the same runtime, each timed interleaved with
v10 in pip quickjs 1.19.4 on the diagnosis VM, as ratios to v10. `act` cost
does not depend on the weight values. int8 unless noted; the default 9
actions and 64 equity samples.

| Trunk width × blocks, history transformer width × layers | Parameters | Bytes | Load | Slowest `act` | Mean `act` |
| --- | --- | --- | --- | --- | --- |
| 512 × 3, 64 × 2 (full24h) | 2,548,186 | 3,410,019 | 3.4 | 6.0 | 7.6 |
| 256 × 2, 64 × 2 | 621,914 | 1,086,513 | 1.04 | 3.9 | 3.5 |
| 256 × 2, 32 × 1 | 553,178 | 802,860 | 0.78 | 1.27 | 1.83 |
| 256 × 2, 16 × 1 | 541,690 | 745,419 | 0.72 | 0.94 | 1.57 |
| 192 × 2, 16 × 1 | 327,898 | 486,039 | 0.47 | 0.75 | 1.14 |
| 192 × 1, 16 × 1 | 253,402 | 387,845 | 0.35 | 0.69 | 0.95 |
| 160 × 2, 16 × 1 | 240,970 | 426,983 | 0.41 | 0.65 | 0.96 |
| 128 × 3, 16 × 1 | 200,634 | 363,577 | 0.34 | 0.61 | 0.86 |
| **128 × 2, 16 × 1** | 167,354 | 318,503 | 0.28–0.31 | 0.61–0.63 | 0.80–0.85 |
| 128 × 2, 16 × 1, float32 | 167,354 | 841,671 | 0.72–0.75 | 0.62–0.65 | 0.87–0.89 |
| 64 × 1, 16 × 1 | 51,610 | 199,466 | 0.19 | 0.49 | 0.54 |

Load would allow about 550 k int8 parameters. Mean `act` binds much sooner:
most decisions are preflop, where the cost is the trunk. The history
transformer sets the slowest `act`; at width 64 with 2 layers it is 3.9–6
times v10 whatever the trunk. Cutting the equity samples to 32 or 16 saves
1–2 ms per `act`, not worth a feature change.

The cut to train next is trunk width 128 with 2 residual blocks and a
1-layer, 16-wide history transformer with 2 heads: `TrainConfig` `width=128,
blocks=2, token_width=16, token_layers=1, token_heads=2`, everything else as
full24h. That is 167,354 parameters, 15 times fewer, and at most 0.89 of v10
on every bound here as float32, which `auto` picks, with more room as int8.
128 × 3 is the largest shape measured with similar room; 160 × 2 and 192 × 1
sit at 0.95–0.96 on mean `act`, too close to plan a run around. The mean is
over the fixed `poker.sim` sample, so a policy that reaches more postflop
decisions than v10 spends more per job. The trainer has no command-line
flags for the network shape, so that run needs a preset or these overrides,
and section 10's throughput numbers, measured for full24h, need redoing for
it. Passing the gate would still not show that admission passes the file.
