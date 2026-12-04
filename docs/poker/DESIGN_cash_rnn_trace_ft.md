# Fine-tuning cash-rnn on collected official traces (`rnn-trace-ft`) — design

Scope: AGX Cool Multiplayer Texas Hold'em only (`poker-4-cash`, MAIN
competition `b70f410e-2e0b-5136-8883-2e81f340cb7e`, rules `rsi-poker-4.1`,
6-max, 50/100). This is a code mechanism that fine-tunes the current official
poker network from official match traces collected for our own account. It
builds on the cash-rnn paradigm of `DESIGN_cash_rnn_distill.md` (PR #253) and
its exporter (PR #247).

What this document is not. No fine-tune run was started; only a CPU dry run
on synthetic fixture files was run. Nothing was posted to agx.cool, nothing
here is a tip, `poker/runscript.js` and tank code are untouched, and no PR
was merged. Live MAIN poker is version 12, the int8 sampled export of the
cash-rnn `runs/cashrnn/best.pt` (snapshot s021 of slurm job 146966), code
sha256 `4dcd1948c957eb77327cf1acec19aacb6916eb96bc8e0a7e09338cb30f825f2c`,
request `bd3920fd-ac65-5b2e-93b7-e6967f0a09c5`, confirmed 11:01:21 HKT
4 Dec 2026 (receipt PR #257, open and unmerged). Jacky's 13:14 HKT note that
the poker "looks playing validly" is an observation. It is not a G1/G2/G3
official-window pass, not a KEEP or ROLLBACK decision, and not a measured
improvement over v11 (`94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`).
Nothing below claims any of those, and nothing below is an official result.

Code: `poker/train/` — `traces.py` (load, verify, attribute, re-simulate),
`trace_data.py` (labels, rewards, behavior identification, dataset),
`trace_ft.py` (the `build` / `train` / `fixture` entrypoint), `trace_fixture.py`
(synthetic files for tests), the `rnn-trace-ft` preset in `config.py`, the
trace provenance in `export_rnn.py`, `train_trace_ft_4080.sbatch` and
`run_trace_ft_4080.sh`, and `test_traces.py`.

## 1. Choices at a glance

| Piece | Choice |
| --- | --- |
| Init | `runs/cashrnn/best.pt`, weights sha256 `631283ea…` (pinned; `--expect-init-sha256` names another cash-rnn checkpoint explicitly). Never a fresh net, never a cash-nn v1 checkpoint |
| Data | Official public files only: job JSON, training export (v2 or v3), public replay, and the corpus `manifest.json`. Synthetic fixture files are refused unless `--allow-synthetic` is passed, and then everything built from them says so |
| Attribution | Export metadata participant (v2) or top-level `seat` (v3), the job JSON's `is_mine` participant, every row's `seat`, `observation.player` and `observation.me.player`, and the replay `player` must agree. Display names, participant 0, chair index and file order are never used (section 4) |
| Verification | Trailer row count, bytes and sha256; manifest sha256 and size; replay event-stream digest; per-participant net across export, job and replay; every replay hand re-simulated in `poker.sim`; every own view rebuilt from the replay must equal the export's observation |
| Trained rows | Our own decisions only, from matches whose behavior policy is identified (section 7), so the PPO ratio uses the probabilities the shipped file actually sampled from |
| Studied rows | Every other seat's decisions, labelled with the nearest discrete action, in per-spot tendency tables (fold / call / raise / jam by spot), each cell with record citations. Not trained on in stage A |
| Reward and credit | Unchanged from #253: street chip flow, reward unit 1000 chips, fold −0.02, free-check fold masked, GAE λ 0.9 within a street and 0 across streets, per-street advantage normalization, 4 street heads. No sunk-cost credit: blinds posted before a decision are not charged to it |
| Objective | `ppo.PPOLearner` unchanged: clipped surrogate against the recorded behavior log-probability (clip 0.1, dual clip 3), value loss, entropy 0.002, and the magnet pinned to the init, so `0.05 * KL(pi ‖ init)` anchors every step |
| Critic | Value heads fitted first with every other weight frozen; the policy is bit-identical to the init until the first policy step (tested) |
| Selection | Whole jobs held out. Stop when held-out KL(pi ‖ behavior) exceeds 0.02 (the violating pass is undone). `best.pt` = the pass whose held-out gain lower bound over the init is highest and above 0, else the init |
| Export | `export_rnn` unchanged, same gates. Same network shape (207,240 parameters, 173,956 exported). Only the METHOD "Data & training" line and `CASHRNN_META.source.trace_ft` name the fine-tune |

## 2. Commands

On the 4080 (the repo root is `~/poker`, as for `train_rnn_4080.sbatch`):

```bash
cd ~/poker && mkdir -p runs/slurm && sbatch poker/train/train_trace_ft_4080.sbatch
```

The job needs:

- `runs/cashrnn/best.pt`, the s021 checkpoint of job 146966. `trace_ft`
  refuses any init whose weights sha256 is not `631283ea…`.
- The official corpora under `~/poker-official-traces/<window>/`, each with
  `manifest.json`, `jobs/`, `training/` and `replay/`. Replay files are not in
  git. The 2026-12-04 corpus says so in `what.md` ("Replay files stay on the
  box under replay/ and are not in git"). That box keeps them under
  `/workspace/poker-official-traces/<window>/`, the `save_path` in the
  corpus manifest. Copy each window folder whole, `replay/` included.
- Optional: `TRACE_FT_BEHAVIORS="path/a.pt path/b.pt"` in the environment, for
  other cash-rnn checkpoints that may have played some of the matches.

It runs `run_trace_ft_4080.sh`, which builds `runs/trace_ft/data` once (CPU,
one worker per Slurm CPU) and fine-tunes into `runs/trace_ft/run` on the GPU.
The resource line is the tank line, unchanged. Re-submitting reuses the
dataset and exits 0 if `runs/trace_ft/run/final_report.json` exists.

By hand, step by step:

```bash
python3 -m poker.train.trace_ft build --traces ~/poker-official-traces --init runs/cashrnn/best.pt \
    --out runs/trace_ft/data --require-manifest --workers 4
python3 -m poker.train.trace_ft train --data runs/trace_ft/data --init runs/cashrnn/best.pt \
    --out runs/trace_ft/run --device cuda
python3 -m poker.train.export_rnn --ckpt runs/trace_ft/run/best.pt --out export/cashrnn_trace_ft.js
```

The CPU dry run, on synthetic files only:

```bash
python3 -m poker.train.trace_ft fixture --out /tmp/trace_ft_fixture   # prints the next three commands
python3 -m poker.train.trace_ft build --traces /tmp/trace_ft_fixture/traces --init /tmp/trace_ft_fixture/random_init.pt \
    --out /tmp/trace_ft_fixture/data --competition any --allow-synthetic --require-manifest
python3 -m poker.train.trace_ft train --data /tmp/trace_ft_fixture/data --init /tmp/trace_ft_fixture/random_init.pt \
    --out /tmp/trace_ft_fixture/run --expect-init-sha256 any --dry-run
python3 -m poker.train.export_rnn --ckpt /tmp/trace_ft_fixture/run/best.pt --out /tmp/trace_ft_fixture/export.js
```

The fixture is a `poker.sim` match written in the official file formats.
Our seat is played by a random-init cash-rnn checkpoint through its int8
sampled export policy; the other five seats are scripted bots with
off-grid sizes. Every file carries a `synthetic` note. Its export's METHOD line reads
"SYNTHETIC trace_fixture matches (test data, not official traces, not a
posting candidate)". On the development VM the fixture, build and dry run took
about 7 seconds, and the export of the dry-run `best.pt` took 71 seconds. The
export passed the existing int8 gates there (443,865 bytes, 0 illegal actions,
0 folds at a free check). Those local timings are reference only.

### Pointing it at traces

`--traces` takes any mix of corpus folders, job folders and single files, and
searches folders recursively. A file belongs to a job by the job uuid in its
name: `jobs/<job>.json`, `training/<job>_training.jsonl`,
`replay/<job>_replay.json`, or the older single-folder names such as
`2026-10-14_<job>_training.jsonl`. Every `manifest.json` in or above an input
is read, and a file it lists must match its sha256 and size.
`--require-manifest` also refuses files no manifest lists. The run script
passes it. `excluded/` subtrees, for example the corpus's
`excluded/unknown/` own-entry exports without `source_hash`, are skipped unless
`--include-excluded` is given. `--competition` is `main` (default), `any`, or a
competition uuid. `--limit N` reads the first N jobs. `build --dry-run`
checks and counts without encoding or writing anything.

## 3. Which traces can train today

A match's own decisions can train the policy only if its behavior policy is
one of the candidates: the init, plus any `--behavior` checkpoints
(section 7).

- v12 matches, live since 11:01 HKT 4 Dec 2026, have `source_hash`
  `4dcd1948…`. The PR #257 receipt records that the int8 sampled render of
  `best.pt` has that sha256. `build` renders the init again (sampled and
  greedy × int8, f16 and f32) and lists all six hashes in `dataset.json`, so on
  the 4080 it checks the match itself. If the render did not reproduce, every
  v12 job would be refused with "is not a rendering of", and `train` would
  stop.
- v11 matches have `source_hash` `94f279a8…`. v11 is a 215,829-byte file with a
  0.1 ms mean act (`DESIGN_cash_rnn_distill.md`, section 2). It is not a
  cash-rnn export, and no checkpoint here renders to it. The two official
  corpora collected so far hold only v11 own matches. By `$.jobs[*]`
  (`version`, `training_schema`, `source_hash`) of each `manifest.json`:
  `docs/poker/traces/2026-12-03_08hkt/` (branch
  `cursor/docs-official-main-traces-2026-12-03-08hkt-c29d`) has 143 v2 exports
  with `94f279a8…` and 1 v3 export without a hash, and
  `docs/poker/traces/2026-12-04_08hkt/` (branch
  `cursor/docs-official-main-traces-2026-12-04-08hkt-5fc0`) has 141 and 2.
  From these, own decisions are refused for policy training, and the other
  seats' decisions still fill the tendency tables.
- Until a corpus holding v12 matches is collected, `train` stops with "no
  usable own decisions". That is expected and is not an error in the traces.

## 4. Attribution

Rule (`traces.load_match`): our participant is the export metadata's
`participants[0].seat` (v2) or its top-level `seat` (v3), and the job JSON's
single participant with `is_mine` true. When both files are present they must
agree. Every decision row must then have `seat`, `observation.player` and
`observation.me.player` equal to that participant, and in the replay each act
event's `player` is `A[chair]` for the hand's seating `A`.
`observation.seat` is the chair. It changes every 40-hand phase and is never
used as the participant. Display names, participant 0 and file order are
never read.

Real examples (every value below was read from the file named):

| Job | File | Record | Value |
| --- | --- | --- | --- |
| `191812ca-e626-4dbc-bc34-4a3b3d5bb53f` (2026-10-14, v2) | `docs/poker/traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_training.jsonl` at commit `d19c8c8` (removed from the tree in `31484ec`), sha256 `e5bdfc54…` | line 1 `$.participants[0].seat` | 4 (with `source_hash` `b20e3f7f…`) |
| same | same | line 2 (hand 1) `$.seat`, `$.observation.seat`, `$.observation.player`, `$.observation.me.player` | 4, **3**, 4, 4 |
| same | same | `$.observation.seat` at line 42 (hand 41), 84 (hand 81), 124 (hand 121), 167 (hand 161), 207 (hand 201) | chairs 1, 0, 2, 4, 5: participant 4 is in a different chair in every phase |
| `02af2a98-57d0-47e2-b28f-e970fbeec0bb` (v11, v2) | `docs/poker/traces/2026-12-04_08hkt/training/02af2a98-57d0-47e2-b28f-e970fbeec0bb_training.jsonl` on branch `cursor/docs-official-main-traces-2026-12-04-08hkt-5fc0` at `35661d9` | line 1 `$.participants[0].seat`; line 2 (hand 1) `$.observation.seat`, `$.observation.player` | 0; chair **2**, player 0 |
| same | `…/2026-12-04_08hkt/jobs/02af2a98-57d0-47e2-b28f-e970fbeec0bb.json` | `$.participants[0].is_mine` | true |
| `bee9c254-5eb1-45c8-86c1-fa7513fabd55` (v3) | `…/2026-12-04_08hkt/excluded/unknown/training/bee9c254-5eb1-45c8-86c1-fa7513fabd55_training.jsonl` (same branch) | line 1 `$.seat`; `$.participants[*].display_name`; no `source_hash` | 3; "Participant 1" … "Participant 6" |
| same | `…/excluded/unknown/jobs/bee9c254-5eb1-45c8-86c1-fa7513fabd55.json` | `$.participants[3].is_mine` | true |

So the chair at hand 1 was 3 for participant 4 (191812ca) and 2 for
participant 0 (02af2a98). A v3 export's display names are anonymized
(bee9c254), so they could not attribute rows even if they were read. The
fixture gives our account's display name to a participant that is not ours
(`trace_fixture.DECOY_NAME`). The attribution tests pass only because the
loader ignores it.

## 5. Re-simulation, `recent`, and hidden information

Each replay hand is played again in `poker.sim` with the deck the replay
implies: the `holes` of `hand_start` in chair order, then the final board, no
burns. Each act's view is `Hand.observation(chair)` through
`official.official_view`, with `recent` rebuilt from earlier hands of the same
phase only. Acts, amounts, logged action types and `to`, boards, blinds,
settlement against `end_stacks`, net movement, and `award` amounts must all
agree with the simulator. A view that contains another chair's hole card
raises an error. For job `191812ca`, all 240 hands and 1652 acts re-simulated.
All 246 of our views rebuilt from the replay equal the export's
`$.observation` (canonical JSON equality, field by field).

What the official `recent` publishes, from that job's files
(`2026-10-14_191812ca-…_training.jsonl` and `…_replay.json` at `d19c8c8`):

- A fold-out publishes no board, even when cards were dealt. In hand 3 the
  replay deals the flop, turn and river (`$.streams.public_events[38]`, `[41]`,
  `[44]`: Ah Ks Ts, 6h, 4d) and awards at `[48]`. Our next view, training line
  5 (hand 4), has `$.observation.recent[2]` =
  `{"hand":3,"board":[],"winners":[{"seat":5,"player":2,"amount":1960}],"shown":[]}`.
  Over the job, all 13 showdown hands appear in our `recent` with their
  five-card board, and all 221 fold-outs that appear (27 with a dealt board)
  appear with `[]`. The other 6 fold-outs were the last hands of their phases,
  which no later `recent` shows. `traces.py` follows this rule. #253's
  `official.hand_summary` copies the board for every hand. The v2 encoder
  never reads `recent[].board` (`features_rnn.py` reads only `winners` and
  `shown`), so #253's self-play encodings are unaffected. This loader needs
  the official rule only for exact parity.
- `shown` follows the order of the show events. Hand 142 shows player 1
  (`public_events[2025]`), then player 5 (`[2026]`). Training line 147
  (hand 143) has `$.observation.recent[2].shown` in chair order 4, 1 (players
  1, 5).
- Mucked hands are not shown. In hand 28 player 1 shows (`public_events[424]`)
  and player 3 mucks (`[425]`).
- The uncalled part of a bet is refunded, not awarded. Hand 1 has
  `public_events[11]` `uncalled` 120, then `[12]` `award` `[0,0,200,0,0,0]`.
  `awards` counts only pots with two or more contributors.

Hidden information. An own row is the acting seat's own view at act time. A
field row is also that seat's own view, so its own hole cards are in it,
and nobody else's. The all-in EV adjustment (#253's `hand_rewards`) uses only
cards that were shown publicly, and only when every live eligible seat
showed. In job 191812ca it applied to 10 of 240 hands. `recent` is cleared at
every phase boundary, and an episode is one seat-hand, so nothing crosses a
40-hand phase. Validation holds out whole jobs, so no match, and no phase,
spans the train and validation sets.

## 6. Labels, masks, rewards

`trace_data.own_label` inverts `actions.decode`. Fold, check or call
(whichever `legal` offers), a bet or raise to exactly one clamped pot-fraction
target, or all-in. The resulting index must be legal under `legal_mask` with
the free-check fold ban. Anything else gets no label, and the whole seat-hand
is left out: a fold when checking is free, an off-grid size, or an all-in
where all-in equals the call (cash-rnn masks that duplicate). A cash-rnn
behavior can never produce these. In job 191812ca, played by a non-cash-rnn
version (`b20e3f7f…`), 6 of 246 own requests had no label. Five are preflop
raises to 300, for example training line 57 (hand 56) `$.action`
`{"type":"raise","to":300}`, whose targets were 200, 225, 288, 350, 475 and
725. The sixth is line 193 (hand 187) `$.action` `{"type":"allin"}` with
`toCall` 9950 equal to the stack, which the platform applied as a call
(`$.applied_action`).

Field decisions use `field_label`: the nearest legal discrete action, with
all-in when the act was all-in. They are tallied by spot: preflop
unopened / vs open / vs 3-bet / vs 4-bet+, and postflop checked-to / vs bet /
vs raise / vs jam. Example from job 191812ca: other seats facing a single
preflop open folded 322, called 31, raised 63 and jammed 19 times. One cited
example is hand 10, `…_replay.json:$.streams.public_events[141]`. Every cell
of `dataset.json`'s `tendencies` carries up to three such citations, and
`rows.jsonl` cites every row's export line and replay event.

Rewards are #253's `street_rewards` at the init's settings (reward scale
1000, so one unit is 1000 chips or 10 bb; fold −0.02; check bonus 0). The
recurrent net is reset per street. GAE uses λ 0 across a street cut, so a
street's last decision bootstraps from the critic, not from later streets'
realized chips.

## 7. Behavior identification

The PPO ratio needs μ(a | s), the probability that the shipped file gave the
action it played. `trace_data.identify`:

- With a `source_hash` (v2), it must equal the code sha256 of one of the
  candidates' six renders (`export_rnn.render`: sampled or greedy × int8, f16,
  f32). μ is then that render's policy, computed with the exact tensors the
  file holds (int8-dequantized for int8).
- Without one (v3), each sampled render is tested on the job's own decisions.
  Every requested action must be in support (log μ > −30). The log-likelihood
  must sit within |z| ≤ 4 of its own expectation (the negative entropy), which
  also refuses a greedy player, whose likelihood is far above it. When several
  candidates pass, the best must lead the next by 10 nats in total, else the
  job is "ambiguous". Within one checkpoint, int8 is kept unless another
  render leads it by 10 nats.
- A greedy behavior is refused for policy training (no support off its
  argmax).

On synthetic fixture matches (VM runs, not official), a v2 match is
identified by hash, and a v3 match by likelihood at z ≈ 0.5. Two
near-identical random candidates are refused as ambiguous. A greedy-played
match is refused at z ≈ 13.6. The tests assert the same outcomes.

## 8. Stage A training (`trace_ft train`)

Configuration: the init checkpoint's config with the `TRACE_FT_FIELDS` of
`rnn-trace-ft` on top (lr 3e-5 → 1e-5, epochs 2, minibatch 4096, clip 0.1,
entropy 0.002, magnet 0.05 constant, teacher and distillation off, 40
passes). Every other field comes from the init and is checked against the
dataset: encoder, action set and free-check fold ban, rewards, and model
shape. `train.py --preset rnn-trace-ft` refuses to run, because that is not
a self-play preset.

Steps:

1. Load the dataset (file sha256s checked against `dataset.json`) and the
   init (weights sha256 pinned). Check that the dataset was built for this
   init.
2. Split the jobs that have usable own decisions, by sha256 of the job id:
   25% held out, at least one when there are two or more jobs.
3. Load the init into the learner and pin the magnet to it
   (`refresh_magnet`, never refreshed again).
4. Critic warm-up: 8 passes fitting only `value_heads.*` to the GAE returns
   (street λ) of the training rows.
5. Freeze a copy of the warmed critic. Its advantages A, and the init's
   log-probabilities, are the fixed yardstick for every later pass.
6. Each pass is `PPOLearner.update` on all training rows. Then, on training
   and held-out rows: KL(pi ‖ μ), KL(pi ‖ init), the mean probability of fold
   where fold is legal (pi and μ, to watch for fold collapse), and the gain
   over the init per seat-hand, sum_t (min(pi/μ, 2) − min(pi_init/μ, 2)) · A_t,
   in bb, with its standard error over seat-hands and the lower bound
   mean − 1.645 se.
7. If the held-out KL(pi ‖ μ) passes `trace_max_kl` (0.02), undo the pass and
   stop.
8. `best.pt` is the pass with the highest held-out lower bound above 0, else
   the init (with no held-out jobs it is always the init). `final.pt` is
   the last pass kept.

The gain is a first-order importance-weighted estimate on recorded decisions
with a fixed critic (the TRPO surrogate). It is an offline selection signal.
It is not an official result, not a tip, and not evidence of a better
placement on agx.cool. `final_report.json` says so in its `caveat`.

Outputs in `--out`: `best.pt` and `final.pt` (the same checkpoint layout as
`train.py`, with `meta.trace_ft` naming the init sha256, the dataset sha256,
and the job and decision counts), `train.jsonl` (one line per pass),
`config.json`, and `final_report.json` (plan, split job ids, warm-up, stop
reason, best and final metrics, output weight hashes, and the export
command). `--dry-run` runs on CPU, with one warm-up pass and one update on at
most 512 rows. It writes the same files, marked `dry_run`. `--out` may not be
the init's folder or a finished run.

On the fixture (synthetic), the stop and selection logic behaved as intended
(test runs on the VM, not official). At lr 3e-3 the held-out KL settled near
0.007 and the lower bound rose. With `--max-kl 0.003`, update 2 went over
(0.00486) and was undone, and `best.pt` = `final.pt` = update 1.

## 9. Export

`python -m poker.train.export_rnn --ckpt runs/trace_ft/run/best.pt` runs the
existing path with the existing gates, unchanged. A fine-tuned checkpoint
has the init's shape (207,240 parameters, 173,956 exported). No larger net is
possible because the model config is the init's. `export_rnn.load_source`
refuses cash-nn v1 (`arch` mlp) checkpoints. So the rejected full24h exports
`730b8586…`, `c25b7c72…` and `71cb483c…` (receipts #250–#252) cannot come back
as an init or as an output. The METHOD "Data & training" line adds the
fine-tune clause (decision and match counts, init weights prefix), and
`CASHRNN_META.source.trace_ft` carries the provenance. A checkpoint without
`trace_ft` metadata renders byte-identically to #253's exporter. The 12
renders (2 checkpoints × sampled/greedy × int8/f16/f32) of the base commit
`5197070` and this branch were compared and are equal, so v12's
`4dcd1948…` still reproduces from s021. Local timing margins are reference
only and do not block training. The exporter's gates are unchanged.

## 10. Relation to `rnn-distill` and live v12

`rnn-distill` trains a fresh recurrent student by distillation and league
self-play in `poker.sim`. `rnn-trace-ft` starts where that run ended (s021,
the live v12 weights) and moves it a short, KL-bounded distance using only
what official matches recorded. It does not use simulated opponents, the
cash-nn v1 teacher, or any private source. Every #253 choice Jacky set is
kept: the multi-layer recurrent net, phase- and street-specialized credit
with no sunk-cost credit, the small negative fold reward with the free-check
fold mask, engineered features over heat penalties or exploration jumps,
6-max 50/100, and legal actions only. No `--skip-init-check`-style escape
exists. Labels, masks and the export gates have no bypass.

Not done here (stage B, possible next steps): a self-play league whose
opponents are fitted to the field tendency tables, and behavior cloning of
field rows. Field rows are stored and tabulated, not trained on.

## 11. Tests

`python3 -m unittest poker.train.test_traces` (28 tests, about 10 seconds;
`RealTraceTest` also runs when `POKER_TRACE_DIR` names an official corpus or
job folder):

- attribution: v2 and v3, a decoy display name, our participant ≠ 0, our
  chair moving between phases, and disagreeing sources refused
- integrity: synthetic files refused by default, the competition filter, a
  tampered decision row (trailer sha256), a tampered job JSON (manifest),
  and `excluded/` skipped unless asked
- replay: every hand re-simulated, own-view parity, `recent` never crossing a
  phase (empty at hand 41), fold-outs without a board, and the leak guard
- labels: free-check fold unlabelled and masked (also in the encoder), an
  off-grid raise unlabelled, and `own_label` inverting `decode` on every legal
  index
- dataset: identification by hash and by likelihood, greedy and ambiguous
  refused, usable rows as whole seat-hands, free checks masked in the arrays,
  row citations pointing at the right export line, and tampered arrays
  refused
- trainer: the config keeps the init's shape, the job split is deterministic,
  critic warm-up leaves the policy bit-identical, the dry run trains and
  exports through `export_rnn` (same parameter count, SYNTHETIC in METHOD,
  unchanged METHOD for the init), the guards (pin, dataset/init mismatch,
  writing into the init's folder, `train.py --preset rnn-trace-ft`), and the
  CLI fixture → build → train path

`POKER_TRACE_DIR` pointed at the 191812ca files (training export and replay
from `d19c8c8`) passed: 240 hands and 246/246 own views equal. The existing
`test_features`, `test_components`, `test_rnn` and `test_export` suites pass
with these changes.
