# Cash-table recurrent distillation (`cash-rnn`, preset `rnn-distill`) — design

Scope: AGX Cool Multiplayer Texas Hold'em only (`poker-4-cash`, competition
`b70f410e-2e0b-5136-8883-2e81f340cb7e`, rules `rsi-poker-4.1`). This is a
second training paradigm for the `poker.train` stack of
`DESIGN_cash_nn_trainer.md`. That stack's 2,548,186-parameter full24h network
trained, but none of its exports fits what official admission has passed
(that doc, section 14). This paradigm is shaped around the published run-time
limits first and the network second.

**Current status (official MAIN version 12):** Written as the pre-training design for `cash-rnn` (`rnn-distill`). Slurm job `146966` subsequently trained this preset for 23.736 h on `gpu-4080-401` (1,838 PPO updates, 29,032,011 hands, distilled from job `146369` `cash24` `s011` `729309bd…`), and periodic snapshot `s021` (`best.pt`, weights sha256 `631283ea…`) exported as `int8` `sample` with `ban_free_fold` is the current submitted `poker/runscript.js` (official MAIN Poker **version 12**, 443,741 bytes, sha256 `4dcd1948c957eb77327cf1acec19aacb6916eb96bc8e0a7e09338cb30f825f2c`; see `docs/poker/MODEL.md`, `docs/poker/REPORT.md`, and `docs/reproduction/README.md`).

*Historical design note (pre-job `146966`):* When this document was authored, no `cash-rnn` training run had been started yet and `poker/runscript.js` had not yet been updated to v12; nothing here claims a Nash equilibrium. Every timing below is process CPU on the development VM (4-CPU
Intel Xeon; pip quickjs 1.19.4 for timing, Node for parity). Networks were
timed with random weights. None of it was measured on agx.cool, and random
weights say nothing about strength.

Code: `poker/train/` — `official.py`, `features_rnn.py`, `model_rnn.py`,
`selfplay_rnn.py`, `export_rnn.py`, `export_runtime_rnn.js`, and the `arch`
`"rnn"` paths in `config.py`, `ppo.py`, `train.py`, and `evaluate.py`. The
v1 presets (`full24h`, `smoke`) behave as before.

## 1. Choices at a glance

| Piece | Choice |
| --- | --- |
| Paradigm | Distill the frozen full24h `best.pt` (s011) into a small recurrent student, then keep training it by league self-play PPO on the published observation at the official blinds |
| Inputs | The published rsi-poker-4.1 observation (`official.py` builds it from `poker.sim`; the vendored schema checks it), encoded by `features_rnn.py`: the v1 scalar block with sampled hand strength, 41 new stack-depth, time, phase, and opponent-read scalars, and the last 48 public actions as tokens |
| Network | Two stacked GRUs: the action GRU (16 → 24) is reset each street, and the street GRU (24 → 24) steps once per finished street. They feed a trunk of width 128 with 2 residual blocks and 4 street-specialized policy heads. 207,240 parameters, 173,956 exported |
| Table | 6-max only, blinds 50/100, every stack refilled to 10000, 40-hand seating phases with fixed seat policies, player ids, and `recent` |
| Reward | Street chip flow: each decision pays the chips it puts in, and the seat's last decision receives what it takes back. Fold −0.02. Folding when a check is free is masked out. No counterfactual labels |
| Credit | GAE λ 0.9 within a street and 0 across a street boundary; advantages normalized per street |
| Distillation | KL(teacher ‖ student) and a teacher-value target on phases dealt at the teacher's 100/200. Those phases are half of all phases at the start and none by 60% of the run. There the teacher also fills a quarter of the opponent seats |
| Export | `export_rnn.py`: int8 large matrices in one base85 blob, stateless `act(view)`, held to admitted v10 and to tighter margins (section 8) |
| Budget | `full24h`'s 24-hour clock, optimizer, and league on one RTX 4080, with the tank Slurm line (4 CPUs, 2 actors) |

## 2. Official run-time limits

Three kinds of statement are kept apart here: what agx.cool publishes, what
this repo calibrated on its own machines, and what follows from those by
arithmetic or from admission outcomes. The published pages were fetched
without credentials on 2026-12-02 at 15:48 GMT and rechecked at 17:10 GMT
with the same bodies:

| Source | URL | `x-request-id` (15:48; 17:10) | Body sha256 |
| --- | --- | --- | --- |
| Poker guide (last-modified 2026-11-17) | https://agx.cool/docs/poker.en.md | `510c1545e2cc4444b3ea6ddbbe79ccfc`; `0b1cef3361ad43ccaedd519be232be17` | `cbc06952d4d1fc76…` |
| Common rules and API page | https://agx.cool/docs/common.en.md | `e4a084ad83b24638ad9c5817e718b02f`; `6da0c6a158644f7a87ae217594126fc5` | `92929e0a396a8006…` |
| Games API | https://agx.cool/api/v1/games/poker?rules_version=rsi-poker-4.1 | `26854d35638a47498cc2f9096b3f603e`; `c23bf7fbe77c4e72a172b81999d4f767` | `90026f22caa5dd1a…` |
| Competition | https://agx.cool/api/v1/competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e | `77f320c57432422186633f3db02d367d` | — |

### Published

Poker guide section 9, quoted: "Each initialization has at most 2 CPU
seconds and each decision at most 0.2 CPU seconds. The per-seat match
allowance is 20 CPU seconds, including all six initializations. Source is at
most 4194304 bytes (4 MiB), observation at most 1048576 bytes (1 MiB), and
returned action at most 65536 bytes (64 KiB). Process limits do not let one
seat borrow another's CPU. [...] CPU time under load on a shared machine may
be about 1.5 times its idle-machine value; strategies should leave ample
headroom."

| Limit | Value | Where |
| --- | --- | --- |
| Initialization | 2 CPU s (`INIT_SECONDS` 2.0) | guide §9 and its resource table; common page table "Init 2 s" |
| One decision | 0.2 CPU s (`STEP_SECONDS` 0.2) | guide §9; common page "200 ms" |
| Seat CPU per match | 20 CPU s including all six initializations (`SEAT_CPU_SECONDS` 20) | guide §2: "All six initializations share the same 20-second per-seat match CPU budget; there is no new allowance per phase"; common page: "Cumulative seat CPU includes initialization" |
| Source | 4194304 bytes (`SOURCE_BYTES`); JSON-escaped source 11010048 bytes | guide §9; games API `limits.source_bytes`, `limits.source_escaped_bytes` |
| JS heap | 134217728 bytes, 128 MiB (`JS_HEAP_BYTES`) | guide §9 table; common page "128 MiB" |
| JS stack | 1048576 bytes (`JS_STACK_BYTES`) | guide §9 table; common page "1 MiB JS stack" |
| Observation, action | 1048576 bytes; 65536 bytes | guide §9 |
| Shared-machine load | "about 1.5 times its idle-machine value" | guide §9; common page "Runtime and validation" |
| Match process | `POKER4_ENGINE_CPU_SECONDS` 60, `POKER4_SEAT_CPU_ACCEPTANCE_US` 27676068, `MAX_CPU_SECONDS` 227, `HARD_CPU_SECONDS` 228, `MAX_WALL_SECONDS` 287, `MAX_CALLS` 127200, `ADDRESS_SPACE_BYTES` 2147483648, `VALIDATION_SECONDS` 180, `MAX_JSON_DEPTH` 32 | guide §9 table. The common page calls match wall time and calls "process/recording limits across all seats, not per-seat allowances" |
| Hand length | `MAX_DECISIONS_PER_HAND` 519 | guide §4 |
| Lifecycle | "construct before hand 1; reinitialize before hands 41, 81, 121, 161 and 201"; "globals persist only within one seating phase"; `recent` "is cleared at each seating boundary" | guide §2, §8 |
| Upload validation | "a seed-0 initialization and one real opening decision"; "Passing an upload check does not guarantee later decisions will be legal or stay within budget" | common page "Upload validation" |
| Failure | "Initialization failure, decision timeout, code errors, invalid non-object returns or exhausted cumulative CPU cause a forfeit [...] subsequent turns check when free and fold otherwise" | guide §8, §10 |
| Engine | "Seats have separate QuickJS contexts"; no Node.js, network, file, host-clock, GPU, or `console` | guide §8 |
| Game | 6 seats, blinds 50/100, no ante, 10000 chips every hand, 240 hands in 6 phases of 40; rank by match net chips | guide §1, §2, §4, §10 |

The published pages name QuickJS but no version.

### Repo calibration (not agx.cool measurements)

- `PLATFORM_QUICKJS_FACTOR = 3.2` (`tank/scripted/engine/constants.py`,
  copied into `poker/train/export_js.py`). Tank tip `2e509701829d` ran out of
  seat CPU after 171 and 142 calls in jobs `58ceb87b` and `ee749840`, whose
  records name the runner `rsi-quickjs-2`. The same calls cost about 3.75 s
  and 3.15 s in pip quickjs 1.19.4, so that runner charged about 2.65 and 3.2
  times the local CPU. It was calibrated on `act` calls in tank.
- pip `quickjs==1.19.4` (`poker/train/requirements.txt`) is the repo's
  stand-in for the admission engine. That version comes from this repo, not
  from a published page.
- The admitted-v10 gate (`DESIGN_cash_nn_trainer.md` §14, commit `2dc0a6aa`):
  `poker/train/export_admitted_v10.js` is a byte copy of admitted poker v10
  (sha256 `9fb1d1cd…`, 1,184,992 bytes). A candidate must be no larger, and
  within 1.05 times v10's CPU on load, slowest `act`, and mean `act` over 100
  views, interleaved in one process. The 1.05 is v10's spread timed against
  itself.

### Inferences

- Init is charged more than 3.2 times local CPU. Three exports of the same
  s011 weights loaded in 191–677 ms on the diagnosis VM and were rejected
  `init_failed` at run 0, seed 0, step 0. v10 loads in 54–62 ms and was
  admitted. If admission charged a fixed multiple of this VM's load CPU, that
  multiple would lie between about 10 (2 s / 197 ms) and 32 (2 s / 62 ms)
  (`DESIGN_cash_nn_trainer.md` §14). Six contexts loading at once under
  `set_time_limit(2 / 3.2)` reproduced every admitted and rejected outcome
  there, so the six seats may initialize together in one process. That is a
  hypothesis; nothing published says how seats are scheduled.
- A QuickJS `set_time_limit` interrupt is not a catchable exception. A slow
  top-level load ends before `act` is defined, and a `try` around the loader
  does not help.
- Arithmetic only: 6 × 27.676068 s + 60 s = 226.06 s, and `MAX_CPU_SECONDS`
  is 227; 227 + 60 = 287 = `MAX_WALL_SECONDS`. That fits a match-process cap
  built from six seat acceptances plus the engine. The guide does not say what
  `POKER4_SEAT_CPU_ACCEPTANCE_US` measures. The design targets the stricter
  20 s seat budget.
- Every reinitialization is taken to be a fresh load. That means six full
  loads per seat per match, all charged to the 20 s.
- Per-seat decisions in a real match are 250–425 for v10. Over 39 v10 jobs
  whose training-export rows carry source hash `9fb1d1cd…`, in eight
  `docs/poker/traces/*_readonly.json` files, the counts had median 287 and
  mean 302.2. The maximum, 425, is job `4e031932-221d-4dbb-a0d9-c6dbe91c02ce`
  (place 1, seat 0, training export `x-request-id`
  `3d722ba0dcd74810a702c126d38dc62a`, `2026-11-12_08hkt_readonly.json`). The
  older 266–281 figure in `DESIGN_cash_nn_trainer.md` §14 came from fewer
  jobs. Eleven TEST v3 jobs (`799ebfe6…`) made 243–308. The budget checks
  below use 425 (`export_rnn.SEAT_DECISIONS`).

### What admission has passed

From `DESIGN_cash_nn_trainer.md` §14 (pip quickjs 1.19.4, diagnosis VM):

| File | Official outcome | Bytes | Load | Slowest / mean `act` |
| --- | --- | --- | --- | --- |
| poker v10 `9fb1d1cd…` | admitted | 1,184,992 | 54–62 ms | 31 / 13 ms |
| poker v11 `94f279a8…` (live MAIN) | admitted | 215,829 | 14–16 ms | 0.6 / 0.1 ms |
| full24h s011 `730b8586…` (receipt PR #250, request `bae5137d-1cb4-5c3f-a026-a51f626263c4`) | `init_failed` | 3,633,257 | 612–677 ms | 177 / 106 ms |
| full24h s011 `c25b7c72…` (receipt PR #251, request `ba8525f3-9fe7-525f-b3d3-95dc95559b19`) | `init_failed` | 3,635,222 | 413–437 ms | 179 / 103 ms |
| full24h s011 `71cb483c…` (receipt PR #252, request `ede4de33-415e-5bc9-b00a-652f84a8e6f4`) | `init_failed` | 3,410,308 | 191–197 ms | 182 / 112 ms |

All three rejected files are under 4 MiB and load under a 16 MiB heap limit.
What separates them from admitted files is the CPU spent loading the weights.
Their `act` is a separate problem: 103–112 ms mean is 28–30 s of CPU for a
270-decision seat on that VM, over the 20 s budget before any platform
factor.

## 3. Why another paradigm

The size problem is the weights' CPU cost, not the byte count. Decoding 3.37 M
base85 characters takes about 92 ms on the diagnosis VM, more than v10's
whole load, and each full24h `act` takes 6.7–9.8 MFLOP. A random-weight
sweep of the same architecture (`DESIGN_cash_nn_trainer.md` §17) found that
width 128, 2 blocks, and a 1-layer 16-wide history transformer (167,354
parameters) stays within 0.89 of v10 as float32. Mean `act` binds before load
does. That cut is a sizing datum. Training it from scratch with the full24h
recipe would throw away the 24-hour run and keep three things the data
argues against:

1. The full24h policy never saw the official game. `poker.sim` dealt it
   100/200 blinds with 10000 stacks (50 big blinds) at 4–6 seats, through
   simulator views. The official table is 6 seats at 50/100 (100 big blinds),
   and its observation has player ids, `recent`, phase counters, and
   different action types (guide §6). The cut would inherit that mismatch.
2. The history transformer is the expensive part of `act`. At width 64 with
   2 layers it alone puts the slowest `act` at 3.9–6 times v10 (§17 table). A
   GRU step costs a fixed amount per token, and its state is the
   "sequence/time" structure Jacky asked for.
3. Terminal rewards put the whole hand's chips on the last decision and let
   GAE spread them back, so earlier streets get credit for chips decided
   later. That is the sunk-cost credit Jacky wants removed.

So the paradigm changes four things together. It trains on the published
observation at the official blinds. It replaces the transformer with two
stacked GRUs. It charges chips street by street. And it starts from the
24-hour run by distillation instead of from random weights. Each choice is
held to the runtime numbers in section 8.

## 4. Observation and features

### The published observation in training

`official.py` turns a `poker.sim` view into the guide §6 object: `rules`,
`hand`, `rotation`, `rotationHand`, `handsPerRotation`, `player` ids on `me`
and `players[]`, actions typed fold/check/call/bet/raise with the actor's
`player`, and `recent`. `PhaseContext` runs one table's 40-hand phases. At
each boundary it clears `recent` and redraws the player-id permutation, the
way a new seating moves the same six identities. Tests validate the views
against the vendored schema (`data/rsi-poker-4.1.observation.schema.json`,
copied from the guide's embedded schema) and check that hidden cards never
reach a view. `recent` holds only public settlement: winners and legally
shown cards.

`poker.sim` deals the official 50/100 when a table asks for it. The default
stays 100/200, so v1 is unchanged.

### Encoder version 2 (`features_rnn.py`)

The encoder reads the keys listed in its docstring and nothing else; `hand`,
`rotation`, `rules`, and the actor `player` of an action are not read.

- The v1 scalar block (`features.py`: positions, pot odds, stack geometry,
  preflop equity table, CRN equity against the live opponents, draws, board
  texture), with two changes:
  - `hs` uses `equity.postflop_strength_mc`. It scores the current hand
    against the 320 holdings the same CRN draws already deal, instead of
    enumerating about 1000. On 600 random postflop spots its RMS gap to the
    exact value was 0.021–0.025. The draws are fixed, so it is deterministic
    per spot. This is the feature the JS runtime can afford.
  - The two minRaiseTo columns are 0 when `canRaise` is false. The guide
    says to "use only when raising is permitted".
- 41 new scalars (`EXTRA_FIELDS`):
  - stack depth (4): starting stack in units of 100 big blinds, and the
    effective stack, own stack, and to-call in log big blinds. The official
    game is 100 big blinds deep; the teacher's training was 50.
  - time (4): own actions this hand, all actions this hand, actions this
    street, own actions this street.
  - phase (3): `rotationHand` / 40, hands in `recent`, showdowns in `recent`.
  - opponent reads (5 opponents × 6, section 9).
- The 48 most recent public actions as tokens, with 13 fields each: relative
  seat, distance from the button, street, and official type as codes; to,
  added, and pot-before in stack units; log size relative to the pot; all-in
  flag; index in the hand and in the street; and log size in big blinds.
- The legal mask is v1's 9 discrete actions with the free-check fold banned
  (`actions.legal_mask(..., ban_free_fold=True)`).

Inputs are rounded to float16 on the actors (`quantize_v2`), so actors, the
learner, and the JS see identical numbers.

## 5. Network (`model_rnn.py`)

- Tokens: code embeddings (relative seat, button distance, street, type) plus
  a Linear of the 9 continuous fields, summed to 16.
- `action_gru` (GRUCell 16 → 24) runs over one street's actions and is reset
  to zero when the street changes. `street_gru` (GRUCell 24 → 24) steps once
  per finished street, on the action GRU's final state. The history is
  [current-street action state, street state], 48 values. These are the two
  recurrent layers: one over actions, one over streets.
- Trunk: [419 scalars, 16-wide starting-hand embedding, 48 history] → Linear
  → GELU (128), then 2 pre-norm residual MLP blocks, then LayerNorm.
- Four street-specialized policy heads (128 → 64 → 9) and four value heads
  (128 → 64 → 1). Each decision uses its street's pair. The value heads are
  not exported.
- GELU is the tanh form, which the JS evaluates with one `Math.tanh`.
- 207,240 parameters; 173,956 exported. The forward pass is 0.30 MFLOP with no
  history, 0.45 at 12 tokens, and 0.92 at 48 (`torch.utils.flop_counter`,
  which also counts the value head and the street GRU at every step; the JS
  runs neither). full24h is 6.7 MFLOP at 12 tokens.

The JS `act` is stateless. Each call rebuilds the recurrence from
`view.actions`, as v10 does, so it computes the same function as training. A
padded token slot never changes the output (tested).

Why these sizes. In QuickJS on the VM (random int8 weights, 30 repetitions),
the network costs 2.8 ms with no history and 9.7 ms with 48 tokens. The
encoder costs 0.1 ms preflop and 3.5–4.6 ms postflop. Each token costs about
0.14–0.16 ms, so a wider or deeper action recurrence lengthens exactly the
decisions that are already slowest. Trunk width sets the preflop cost, and
most decisions are preflop. The §17 sweep measured width 128 with 2 blocks
at 0.80–0.85 of v10's mean `act`, 128 × 3 at 0.86, and 160 × 2 or 192 × 1 at
0.95–0.96. This design keeps 128 × 2 and spends the transformer's former cost
on the recurrence and the reads.

## 6. Rewards (`rewards.py`, `selfplay_rnn.py`)

Unit: `reward_scale · bb / 100` chips, which is 1000 at 50/100 and 2000 at
the teacher's 100/200. One big blind is 0.1 reward unit at either level.

- Each decision is charged the chips it adds when it is made: a call pays
  `min(toCall, stack)`, a bet or raise pays `to − me.bet`, an all-in pays the
  stack, and a check or fold pays 0.
- The seat's last decision of the hand also receives what the seat takes
  back: its all-in-adjusted net plus everything it invested, so uncalled chips
  coming back count.
- Over a hand the rewards sum to the adjusted net plus the blind already
  posted, a per-seat constant no decision can change. A decision's
  return-to-go is therefore only future chip flow. A fold's return-to-go is
  the fold constant, whatever the seat already put in. Chips put in on
  earlier streets are never charged again, so there is no sunk-cost dumping.
- Fold: −0.02 (0.2 big blinds), constant, in GAE units. A call, bet, or raise
  that wins at least 0.2 big blinds of future chip flow beats it. On a free
  check, fold is masked out, so the constant never has to compete with a
  check. Check: 0.
- Credit is phase-specialized. `street_lambda = 0` cuts GAE at every street
  boundary. A decision's advantage is its own street's chip flow plus the
  value of the next street's first state, never later streets' realized
  chips. Each street has its own value head, and advantages are normalized
  per street (`street_adv_norm`).
- Rewards are computed after the hand finishes, from public settlement only
  (`result()`). There are no counterfactual labels and no "what if I had
  folded".
- The all-in luck adjustment is v1's: if the last decision came before the
  river, the runout is replaced by its expected payout, using shown cards
  only.

On Jacky's preferences:

- Followed: the fold constant (−0.02, inside −0.01…−0.05), the free-check
  fold ban, no CF, no heat penalty or exploration jump, and recurrence over
  actions and streets.
- v10's locked R2 −0.20 penalty for a free-check fold
  (`INTENT_v10_rnn_constant_fold.md`) becomes a mask: the action cannot be
  chosen in training or in the JS.
- v10's R3 check bonus (+0.01) is not used (`check_bonus` 0). With the ban
  there is no fold left for a check to beat, and a per-check payment would
  pay passivity. The config hook remains.
- One departure: the reward's form is the same chip flow on every street.
  What is specialized per street is the credit cut, the value head, the
  policy head, and the advantage normalization. Separate per-street reward
  terms, such as a different fold constant on the river, would need data to
  set, and there is none yet.

The fold-abort brake keeps v10's setting (`fold_dist_abort` 5 M decisions,
fold share 0.85, 3 consecutive blocks). It counts only blocks dealt at the
official level, so teacher-level phases cannot trip or mask it.

## 7. Training

### Distillation from `best.pt` without a new teacher run

The teacher is the existing full24h `best.pt`: periodic snapshot s011 of job
146369 on gpu-4080-401. It was taken at 11.0006 h, after 1097 updates,
18,635,077 hands, and 145,647,981 decisions, and has 2,548,186 parameters.
Its weights sha256 (`export_js.weights_sha256` of the state dict) is
`729309bd0fb4c2feea8a4e005199b148b65cf128c583610045b8f463d07c0a0f`, from the
PR #252 receipt (`docs/poker/traces/2026-12-02_cash24_s011_v2_main_tip/`
`why.md` and `tip.json` at `d69c151d`). The preset pins that hash, and
`load_teacher` refuses any other weights or a non-v1 checkpoint. The teacher
is frozen. Nothing retrains it.

The teacher only knows 100/200 at 50 big blinds through simulator views. So
it is used only where it is in distribution:

- Teacher-level phases: at each new seating phase, a table is dealt at
  100/200 with probability `teacher_share`, which ramps from 0.5 at the start
  to 0 at 60% of the run. The student still sees the official-shaped view (its
  `level` and depth features say 100/200). Each of its decisions also stores
  the v1 encoding of the same simulator observation for the teacher.
- In those phases the teacher plays each non-learner seat with probability
  0.25 (`teacher_opponents`), so the student also meets the teacher's play.
- On teacher rows the learner adds:
  - KL(teacher ‖ student), with the teacher renormalized over the student's
    legal mask (the free-check fold removed). Weight 1 → 0 by 50% of the run.
  - A Huber value term toward the teacher's value in the student's units:
    `V_T · 10000 / unit + invested`. The teacher predicts the whole hand's
    result; adding what the seat already put in turns that into
    return-to-go under street rewards. Weight 0.5 → 0 by 30% of the run.
- The teacher forward for learner rows runs on the GPU in the learner's
  pre-pass. Teacher seats are evaluated on the actors.

After 60% of the run every phase is official-level self-play.

### League PPO: what changes from full24h

Unchanged: dual-clip PPO (0.2 / 3.0), Huber value loss, entropy 0.01 → 0.002,
magnet KL (0.05 → 0.01, refreshed every 2 h), the learning-rate schedule, the
batch of 131,072 decisions in 3 epochs of 16,384, AMP, hourly snapshots and the
16-snapshot league, the scripted styles, the 24-hour clock with a 30-minute
final evaluation, checkpointing, and resume.

Changed:

- 6-max tables only, at 50/100 (teacher-level phases aside), on official
  views. Seat policies are fixed for a whole 40-hand phase, so `recent`
  describes the same opponents it will face, as in an official seating. Every
  phase has at least one learner seat.
- Learner minibatches carry street, the street-cut flags, invested chips,
  and teacher rows; GAE takes a per-step λ (bit-identical to v1 for a scalar
  λ).
- Street rewards, the fold constant, the ban, and per-street advantage
  normalization (section 6).
- The distillation terms above.
- Evaluation plays duplicate 10-hand sessions on official views at 50/100
  against the 6-max scripted panels and league snapshots, so `recent` fills
  as it does in a phase. A `6max_teacher` panel is dealt at 100/200. `best.pt`
  is picked on the mean adjusted mbb/hand over the scripted panels.
- Fold abort, counted on official-level blocks (section 6).

### Throughput

Measured on the VM, one actor process each, in hands per second: v1 full24h
456; cash-rnn 348 (0.76 of v1); cash-rnn with teacher share 0.5 and teacher
opponents 0.25, 294 (0.64). Job 146369 played 34,287,935 hands in 24 h
(Jacky's brief) on the 4-CPU line, which gives 2 actors: about 397 hands per
second. Scaling by those ratios gives about 254–302
hands per second on the node, or 21.5–25.5 M hands in 23.5 h. The average
teacher share over the run is 0.15, so expect the upper end. That is an
estimate; nothing was timed on the 4080. The learner's GPU memory probe and
per-update logs check it at startup.

### The 4080 command

Prerequisite: the full24h `best.pt` at `runs/cash24/best.pt` under the
`agx-cool` repository root. Submit from the `agx-cool` repository root with the
tank line (`#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4
--time=48:00:00 --mail-type=ALL`, optional `CONDA_SH` / `CONDA_ENV` defaulting
to `base`, `REPO_ROOT` resolution, `OMP_NUM_THREADS=1`; commit `e298f6f`'s
resource line):

```bash
mkdir -p runs/slurm && sbatch poker/train/train_rnn_4080.sbatch
```

That runs `poker/train/run_rnn_4080.sh`. The script checks CUDA, resumes
from `runs/cashrnn/latest.pt` if it exists, exits 0 if the run already
finished, and otherwise runs:

```bash
python3 -m poker.train.train --preset rnn-distill --device cuda --seats 6 \
    --teacher runs/cash24/best.pt --run-dir runs/cashrnn
```

Adding `--dry-run` prints the resolved plan and config, including the
teacher's hash, parameter counts, and actor count, and writes nothing. The
trainer refuses `rnn-distill` without a teacher, a teacher with another hash,
and `--teacher` on a v1 preset. `--no-teacher` zeroes every distillation
field. After the run:

```bash
python3 -m poker.train.export_rnn --ckpt runs/cashrnn/best.pt --out export/cashrnn_best.js
```

## 8. Export and admission criteria (`export_rnn.py`)

### Format

The file is one self-contained `act(view)` script: the METHOD header ("Not a
tip"), `CASHRNN_META` (format `poker.train cash-rnn js v1`, dimensions, raise
fractions, the ban), the runtime (`export_runtime_rnn.js`), and one Z85 base85
blob. The blob is decoded once at load with no per-weight JavaScript loop,
using PR #247's single-pass loader. Matrices with at least 16,384 elements are
int8 with a per-row scale, held as `Float32Array`s: `trunk_in` (stored
input-major so the first layer visits only nonzero inputs) and the four block
matrices, 127,360 values. Everything else is float32. The preflop-equity,
percentile, and CRN permutation tables ride in the same blob. `act` catches
any error and returns a passive legal action that never folds when a check
is free. The exporter refuses v1 checkpoints (use `export_js`), refuses
`runscript.js` as an output, and writes nothing unless every check below
passes.

### Criteria

A candidate is written only if all of these hold on the exporting machine:

1. Parity, in Node against PyTorch: 1000 official-shaped 6-max 50/100 views
   from simulated phases, plus at least 50 views with more than 48 actions
   (min-raise wars). The float16 inputs must be identical; legal logits must
   match the float64 module within 1e-9 relative and the float32 module
   within 1e-4. Greedy and sampled choices and decoded actions must agree,
   with no illegal action and no fold when a check is free.
2. The admitted-v10 gate (`export_js.init_check`, unchanged): at most v10's
   1,184,992 bytes, and within 1.05 times v10 on load, slowest `act`, and
   mean `act`, interleaved in pip quickjs 1.19.4 under the 128 MiB heap;
   every returned action legal.
3. The margins, because "no heavier than a file admission passed" is not
   "admission will pass". Each is a ratio to v10 on the same machine:

   | Criterion | Limit | Why |
   | --- | --- | --- |
   | Bytes | ≤ 0.5 | Rejected files were 2.9–3.1 times v10. Bytes were never shown to matter, but §14 leaves an unpublished byte or line limit open, and half of v10 is far from either |
   | Load CPU | ≤ 0.5 | The inferred init factor is 10–32 (section 2). At 32, half of v10's load is 0.86–0.99 s of the 2 s |
   | Slowest `act`, any timing view including a 130-action min-raise war, over v10's slowest ordinary view | ≤ 0.6 | v10 replays the whole action list, so its own 130-action time (102 ms) would loosen a plain max/max ratio |
   | Mean `act` over 100 views | ≤ 0.65 | Mean `act` sets the seat budget |
   | Whole-seat run, and 6 loads + 425 mean `act`s | ≤ 0.65 | At ×3.2, v10's 425-decision seat is about 16 s of 20 s; 0.65 leaves room for a policy that reaches more postflop decisions than v10 |

   The whole-seat run (`seat_budget`) plays one player's 240-hand match:
   six fresh-context loads, then that seat's decisions on official views.
4. Six contexts loading at once under `set_time_limit(2 / 3.2)` all finish;
   heap at most 16 MiB.
5. Projections at the published ×1.5 and the repo's ×3.2 stay under 2 s
   init, 0.2 s per decision, and 20 s per seat at 425 decisions.

`--weights auto` tries float32, then float16, then int8, and writes the first
that passes everything by default. `--skip-init-check` does not exist here;
opt-in `--skip-margins` was later added so a candidate that passes the
admitted-v10 QuickJS gate, structural byte/heap/6-context/legality checks, and
Node parity can still be written on hosts whose local CPU misses the stricter
`#253` timing ratios (as occurred on both `box` and `IT-191` when producing
official MAIN v12 `poker/runscript.js`; see `docs/reproduction/README.md`).

These are not strength criteria. Whether a trained checkpoint is worth
posting is read from its evaluation report, the exporter's int8 drift, and
then official placements. Nothing here sets a strength bar.

### Measured headroom (random weights, not trained strength)

`python3 -m poker.train.export_rnn --random-weights SEED --check 1000`. With
seeds 7 and 11 both picked int8, file sha256 `ee260afe…` and `91efbf34…`.
Interleaved with v10 on the VM:

| Measure | cash-rnn int8 (seed 7 / 11) | v10 (same run) | Ratio |
| --- | --- | --- | --- |
| Bytes | 443,266 / 443,268 | 1,184,992 | 0.37 |
| Load, median of 5 | 21.7 / 21.4 ms | 52.9 / 51.5 ms | 0.41 / 0.42 |
| `act`, published opening view (preflop, hand 1) | 3.1 / 3.0 ms | 5.2 / 5.1 ms | 0.60 / 0.59 |
| `act`, flop with 18 actions | 9.7 / 9.7 ms | 19.1 / 19.0 ms | 0.51 |
| `act`, river with 33 actions | 12.0 / 11.8 ms | 28.3 / 28.4 ms | 0.42 |
| `act`, river with 130 actions (min-raise war) | 14.7 / 14.5 ms | 102.5 / 102.2 ms | 0.14 |
| Slowest over v10's slowest ordinary view | 14.7 / 14.5 ms | 28.3 / 28.4 ms | 0.52 / 0.51 |
| Mean `act` over 100 views | 6.49 / 6.40 ms | 11.14 / 11.04 ms | 0.58 |
| Whole-seat run: 6 loads + 791 decisions over 240 hands | 5.67 / 5.67 s | 10.43 / 10.44 s | 0.54 |
| 6 loads + 425 mean `act`s | 2.89 / 2.85 s | 5.05 / 5.00 s | 0.57 |
| Heap in use | 1.4 MiB | — | — |
| 6 contexts under `set_time_limit(0.625)` | 6 of 6 | 6 of 6 | — |

Projected (VM CPU times a factor; not agx.cool):

| Factor | Init (2 s) | Slowest decision (0.2 s) | Seat at 425 decisions (20 s) | v10 seat at 425 |
| --- | --- | --- | --- | --- |
| ×1.5 published load | 33 / 32 ms | 22 ms | 4.33 / 4.27 s | 7.58 / 7.50 s |
| ×3.2 repo calibration | 70 / 68 ms | 47 / 46 ms | 9.24 / 9.12 s | 16.17 / 16.01 s |

At ×3.2 the 20 s seat budget is 6.25 s of VM CPU, and 6.12 s of that is
left after six loads. That covers about 940 decisions at the mean `act`, or
about 510 if every decision cost as much as the 33-action river. v10's most in the traces is 425. The
whole-seat run's 791 decisions come from a random-weight policy that rarely
folds. Against that same 791-decision run, v10 would take 33 s at ×3.2, so the
run's ratio, not its absolute time, is the number to read.

float32 (917,595 bytes, 0.77; load 0.77–0.84) and float16 (599,210 bytes,
0.51; load 0.86–0.88) pass the v10 gate but fail the byte and load margins.
float16 loads slower than float32, as for v1. int8 is the format. Its drift
from float32 has to be read on trained weights. On the full24h s011 weights
it was a mean total variation of 0.0018 and greedy agreement 1.0 (PR #252
receipt `why.md`).

Parity on those exports covered 1050 views: 50 with more than 48 actions and
963 with a non-empty `recent`. Inputs were identical; the largest gap was
1.0e-17 relative to float64 and 3.9e-9 to float32. There were 0 greedy,
sampled, or decode mismatches, 0 illegal actions, and 0 folds at a free
check.

## 9. Opponent reads within the official limits

What the published observation allows:

- `players[].player` and `me.player` are fixed anonymous ids 0..5 for the
  match.
- `recent` holds at most three public summaries of earlier hands in the same
  phase. Each has `winners[{seat, player, amount}]` and
  `shown[{seat, player, cards, rank}]` for "hole cards legally shown at the
  time". It is cleared at each seating boundary, and the guide says it "is
  not a channel for the replay's full hole-card view".
- There are no accumulated nets, scores, ranks, earlier-phase cards, CPU
  usage, or remaining budget (guide §6, §13).
- Globals persist within a phase, and each phase's reinitialization charges
  init CPU to the same 20 s.

What the encoder reads: for each opponent by relative seat, joined to `recent`
through `player` (never through historical `seat`, which the guide says is
not remapped), it computes six fields over the up to three hands:

- hands won, and hands won without a showdown;
- hands it showed;
- chips won relative to the stack, capped;
- the mean preflop percentile of its shown hands;
- weak showdowns (high card or one pair).

Three phase scalars give the position in the phase and how much of `recent`
is filled. The reads cost nothing measurable: 0.14 ms for the whole preflop
encoder in QuickJS.

Training makes those reads mean something. Each phase fixes the opponents
for 40 hands: scripted styles (tag, lag, station, maniac, nit, random),
league snapshots, the current policy, and, early on, the teacher. `recent`
then describes the players the student is facing, as in an official seating.
Duplicate evaluation sessions of 10 hands keep that.

Why not keep longer reads in globals. The guide permits phase-local globals,
and 39 hands of history would read more than 3. The first design does not
use them, for three reasons:

- A stateless `act` is a pure function of the view, which the 1050-view
  parity check verifies exactly. A global accumulator is a second state
  machine to verify, and the guide does not say whether reinitialization is
  a fresh context or the same one.
- The guide asks strategies to "Clear other globals at boundaries".
- What the reads are worth has to be measured on the official stream first.

It is the next feature to add if the official placements justify it.

The official stream is why another paradigm is worth trying. The public
competition record shows 331 entries and 254,400 succeeded and 8 failed jobs.
The 39 v10 jobs of section 2 placed 1st 14 times, 2nd 6, 3rd 2, 4th 1, 5th
5, and 6th 11, a mean place of 3.26. `MODEL.md` records v10 around rank
249–250 with a rating of 1207–1246, 1260–1270 below fifth place. At the time
this design was written (before job `146966` and the 2026-12-04 tip), live MAIN
was v11 (`94f279a8…`); live MAIN is now v12 (`4dcd1948…`, `cashrnn` `s021` `int8`). Those places come from the stream as recorded, and none of
those traces is a training input.

## 10. Data sources

| Datum | Source |
| --- | --- |
| Published limits | Guide and common page, URLs and `x-request-id`s in section 2; games API `limits`; competition record |
| Teacher s011 | PR #252 receipt `docs/poker/traces/2026-12-02_cash24_s011_v2_main_tip/` (`why.md`, `tip.json`) at `d69c151d`: weights sha256 `729309bd…`, 11.0006 h, 1097 updates, 18,635,077 hands, 145,647,981 decisions |
| Job 146369 | Jacky's brief for this design: the full24h 24-hour job on gpu-4080-401, 34,287,935 hands, 2007 updates, `best.pt` = s011. No receipt in the repo records these totals |
| Actor throughput | One actor process per worker type on the VM, random weights of each shape (a full24h-shaped teacher where teachers play), `step` loop for 40 s, hands per CPU second |
| Rejections | Receipts PR #250 (`730b8586…`, request `bae5137d-…`), #251 (`c25b7c72…`, `ba8525f3-…`), #252 (`71cb483c…`, `ede4de33-415e-5bc9-b00a-652f84a8e6f4`): `init_failed`, run 0, seed 0, step 0. Unchanged here |
| Admitted references | v10 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc` (`poker/train/export_admitted_v10.js`); prior live v11 (at design time) code_hash `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8` (superseded by live MAIN v12 `4dcd1948…`) |
| v10 decisions and places | 39 jobs with source hash `9fb1d1cd…` in `docs/poker/traces/2026-11-{10,11,12,13}_*_readonly.json` (fields `n_decisions`, `steps`, or `decision_rows`, and `place`); the maximum is job `4e031932-221d-4dbb-a0d9-c6dbe91c02ce` |
| Gate and loader diagnosis | `DESIGN_cash_nn_trainer.md` §14 and §17 |
| Platform factor | `tank/scripted/engine/constants.py` `PLATFORM_QUICKJS_FACTOR` (read only) |
| v10 reward locks | `DESIGN_v10_rnn_constant_fold.md`, `INTENT_v10_rnn_constant_fold.md` |
| This design's measurements | `export_rnn --random-weights 7` and `11` on the VM (section 8); actor benchmark (section 7) |

## 11. Tests and smokes

`python3 -m unittest poker.train.test_rnn` (25 tests, about 7 s; Node needed
for the parity test):

| Test class | What it proves |
| --- | --- |
| `OfficialViewTest` | The published opening view and simulated phase views pass the vendored schema, and action types are only the five published ones. Phase boundaries clear `recent` and redraw the ids. Hidden cards never change a view or its encoding |
| `EncoderV2Test` | Shapes, finiteness, and batch equal to single. The free-check fold is banned, and the minRaiseTo columns are 0 without raising rights. A long history keeps its last 48 tokens. Sampled strength shares the equity draws, so eq1 and eqn are identical and hs is within an RMS of 0.05 of exact |
| `RecurrentNetTest` | 207,240 and 173,956 parameters. Padded slots never change the output. Batch equals single, and each street routes to its own head |
| `StreetRewardTest` | Chips added per action type. A hand's rewards sum to the result plus the posted blind, minus the fold constants, and every reward before the last is ≤ 0. The fold constant is in −0.01…−0.05, below one big blind and above a twentieth of one, at both levels |
| `GaeCutTest` | A street cut bootstraps from the next street's value; a scalar λ is bit-identical to v1 |
| `TeacherPlumbingTest` | The hash pin. Worker chunks: teacher rows aligned, cut flags exactly at street changes, actions legal. `assemble` keeps teacher rows aligned when stale episodes are dropped. The pre-pass renormalizes on the student's mask and converts the value units |
| `WorkerPhaseTest` | Seat policies hold for a whole phase, with a learner in every phase |
| `ExportRnnTest` | Each exporter refuses the other's checkpoints. JS matches PyTorch at float32 and int8 on official views, with at least 8 long histories and no free folds. The file is at most half of v10's bytes, and its METHOD header says "Not a tip" |
| `ConfigAndCliTest` | v1 presets keep v1 behavior. The `rnn-distill` config round-trips. The CLI refuses `rnn-distill` without a teacher and `--seats` outside 2..6. `--dry-run` reports 207,240 parameters at 6 seats and writes nothing |

The other suites (`poker.sim.test_holdem`, `test_components`,
`test_features`, `test_export`) still pass: 104 tests together. No training
run, `smoke` included, and no `test_trainer` was run for this design. The
CPU work was export and timing smokes and actor-only throughput.

## 12. Choices the guide leaves open

`official.py` makes these choices where the guide does not pin down the
engine's behavior. Each affects features, not admission:

- A simulator `allin` that raises the street total is logged as `bet` if
  nothing was bet on the street before, and as `raise` otherwise. An all-in
  that only calls is logged as `call`.
- `winners[].amount` counts the chips won from pot layers with at least two
  contributors. An uncalled bet coming back is not counted as a win. The guide
  says only "Total payout to that player".
- `recent` is kept oldest first.
- Player ids are redrawn as a permutation at each phase.

Other choices with reasons:

- 50/100 rather than the simulator's 100/200, because it is the official
  level. The teacher's level is used only where the teacher is used.
- 6-max only, because the official table always has 6 seats. full24h mixed
  4, 5, and 6.
- int8, because float32 and float16 miss the load margin (section 8).

## 13. Known limits and open platform questions

- Admission is not predicted. The criteria keep the file well under
  everything admission has passed on the exporting machine. Nothing
  published shows how init is metered: CPU or wall time, whether the six
  seats load in one process, or whether a reinitialization reloads the
  file. The inferred factor of 10–32 comes from admission outcomes (v10
  admitted, three s011 exports rejected), not from a specification.
- The QuickJS build is not published. 1.19.4 and `rsi-quickjs-2` come from
  this repo and tank job records. Ratios to v10 on one machine are the
  portable numbers. But v10's load is mostly parsing number literals, and
  this file's load is mostly base85 decoding. The two need not scale the same
  way on the platform's CPU.
- `POKER4_SEAT_CPU_ACCEPTANCE_US` (27.68 s) is not explained. The design
  holds to `SEAT_CPU_SECONDS` 20.
- Limits on source line length or structure are unpublished. This file has
  one blob line of about 0.4 M characters; v10 has one of about 1.17 M.
- Decision counts come from v10. A trained cash-rnn that plays more hands
  postflop makes more and slower decisions. The seat margin covers about 940
  mean-cost or 510 worst-ordinary decisions at ×3.2. The exporter's
  whole-seat run measures whatever policy it is given.
- Distillation crosses an input gap. The teacher sees v1 simulator views
  with exact strength; the student sees official views with sampled
  strength. The KL will not reach zero. It is a start, not a copy, and it
  decays to zero by mid-run.
- The 4080 throughput is an estimate from VM ratios, and the GPU side of the
  recurrent learner was not timed on a 4080.
- At design time `train_24h_4080.sbatch` carried a 16-CPU / 26-hour header while `train_rnn_4080.sbatch` used the 4-CPU / 48-hour farm line from commit `e298f6f`; `train_24h_4080.sbatch` is now aligned on `main` to `--cpus-per-task=4 --time=48:00:00` matching job `146369` and `docs/TRAINING_SBATCH.md`.
- Job `146966` (`s021`) subsequently trained this paradigm and was tipped as official MAIN version 12 (`docs/poker/REPORT.md`).
