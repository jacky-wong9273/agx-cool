# Tank v8 training strategy

This is the schedule behind `python -m tank.v8.train` and `bash tank/v8/run.sh`. The reward, the non-finite `wait` gate, and `tank/runscript.js` are unchanged. Nothing here is tipped.

## Cut A

Three levers, on top of the held-league early stop already in this branch:

| Lever | Default | What it does |
| --- | --- | --- |
| `--hidden` | 256 | Wider trunk. `--hidden 128` is the previous width. |
| Adam + cosine | peak `3e-4`, floor `3e-5` | Large steps early, small steps by the end of the cap. |
| `--entropy` | `0.01` → `0.001` | Explore early. The late policy that gets checkpointed is less noisy. |

Deferred, not in this cut: a deeper trunk, a recurrent policy, imitation of frozen v5/v6, and population-based training.

## Review changes

The review in `docs/tank/v8/REVIEW_OPUS.md` adds these on top of Cut A. The reward is unchanged.

| Lever | Default | What it does | Previous behaviour |
| --- | --- | --- | --- |
| `--value-scale` | 50 | The critic regresses return / 50. Raw returns made the value-loss gradient 15–130× the policy gradient in the shared trunk. | `--value-scale 1` |
| `--minibatches` | 2 | Two shuffled minibatches per epoch, so 8 steps per net per round. | `--minibatches 1` |
| `--target-kl` | 0.02 | A net stops its remaining steps for the round once minibatch approx-KL passes 0.03. | `--target-kl 0` |
| `--min-rounds` | 200 | Patience and the frozen ceiling cannot stop the run before this round. Their streaks still count from round 1. | `--min-rounds 0` |
| loadout credit | always | A free net's loadout pick is credited with the match's Monte Carlo return minus the critic on the pre-choice features. | none (bug fix) |
| scripted tables | always | Each scripted held table simulates only its own match. Same seed, same report. | none (speedup) |
| non-finite guard | always | A PPO step with a non-finite loss or grad norm is skipped and counted. | none |

Each round prints a `ppo-diag` line after the leaderboard. See "Reading `ppo-diag`" in the review.

## Knobs

PPO is factored across move, aim, fire, and util. The loadout head is trained once per match for the six free nets. Its advantage is the match's discounted Monte Carlo return minus the value head on the pre-choice features, and that baseline is fitted to the same return. Illegal logits are −1e9. γ = 0.999 per tick inside a decision interval. GAE λ = 0.95 per decision. Clip 0.2. Four epochs per round, each split into `--minibatches` shuffled minibatches, with advantages normalized over the whole round. Value loss weight 0.5 on targets divided by `--value-scale`. Gradient clip 0.5. A step with a non-finite loss or grad norm is dropped. The place bonus lands on the tick the match ends.

| Flag | Full default | Smoke default | Role |
| --- | --- | --- | --- |
| `--rounds` | 1000 cap | 2 | Training rounds. Early stop can end sooner. |
| `--ticks` | 1200 | 100 | Match length. |
| `--hidden` | 256 | 256 | Trunk width. |
| `--lr` | `3e-4` | `3e-4` | Adam peak. |
| `--lr-end` | `3e-5` | `3e-5` | Learning rate on the last round of the cap. |
| `--warmup` | 5 | skipped (cap is 2) | Linear ramp up to `--lr` when the cap is longer than this. |
| `--entropy` | 0.01 | 0.01 | Entropy bonus on round 1. |
| `--entropy-end` | 0.001 | 0.001 | Entropy bonus on the last round of the cap. |
| `--gamma` | 0.999 | 0.999 | Per-tick discount. |
| `--lam` | 0.95 | 0.95 | GAE λ. |
| `--clip` | 0.2 | 0.2 | PPO clip. |
| `--epochs` | 4 | 4 | PPO epochs per round. |
| `--minibatches` | 2 | 2 | Shuffled minibatches per epoch. `1` is one full-batch step. |
| `--target-kl` | 0.02 | 0.02 | Per-net early stop at 1.5× this approx-KL. `0` disables it. |
| `--value-scale` | 50 | 50 | Critic target is return / this. The reward is unchanged. |
| `--patience` | 50 | 50 | Rounds without a better held place. |
| `--min-rounds` | 200 | 200 | No early stop before this round. `0` disables the floor. |
| `--eval-every` | 5 | 5 | Held-league period. `0` disables periodic checks. |
| `--eval-rounds` | 3 | 1 | Greedy partitions inside each held league. |
| `--scripted-tables` | 3 | 1 | v5/v6 tables inside each held league. |
| `--seed` | 20261015 | 20261015 | |
| `--sample-every` | 20 | 20 | Readable dump of that training round. `0` disables. |
| `--log` | `{out}/logs/train_YYYYMMDD_HHMMSSZ.txt` | same | Console tee. UTC. Override with a file path. |

`--full` and `--smoke` select the round and tick defaults. Passing `--rounds`, `--ticks`, `--hidden`, or `--scripted-tables` overrides that default. CPU with no flags is smoke.

## Learning rate

Adam is constructed at `--lr` (`3e-4`). Each round overwrites the param-group rate before the PPO update and prints it on the round start and end lines (`lr=`).

Let the round index `t` run from 1 to the cap `C`, peak `η`, floor `η_min`, warmup `W`.

When `C > W` (the full cap, `W = 5`):

- For `t ≤ W`, `η_t = η · t / W`. Round 1 is `η/5` (`6e-5`). Round 5 is `η` (`3e-4`).
- For `t > W`, progress `p = (t − W) / (C − W)` and `η_t = η_min + ½ (η − η_min) (1 + cos(π p))`. Round `C` is `η_min` (`3e-5`).

When `C ≤ W` (smoke, `C = 2`), warmup is skipped:

- `p = (t − 1) / (C − 1)`
- Round 1 is `η` (`3e-4`). Round `C` is `η_min` (`3e-5`).

`--warmup 0` is pure cosine on any cap: round 1 is `3e-4`, the last round is `3e-5`.

## Entropy

Linear over the same cap, independent of the learning-rate warmup:

```text
bonus(t) = 0.01 + (0.001 − 0.01) · (t − 1) / (C − 1)
```

Round 1 is 0.01. The last round of the cap is 0.001. Smoke therefore uses 0.01 then 0.001. The round log prints `entropy=`.

## Held loop

Every `--eval-every` rounds (default 5) the trainer rebuilds `Random(seed + 10007)` and plays a fixed greedy league: `--eval-rounds` shuffled partitions (3 on a full run, 1 on smoke) plus the scripted tables. The metric is the best net's mean place, then its mean score. A lower place index wins. A tied place with a higher score wins.

The three full-run tables are `[0, v5, v6, 1]`, `[1, v5, v6, 2]`, and `[2, v5, v6, 3]`. The log prints `scripted table i/3`. Smoke's one table is `[0, v5, v6, 4]` and prints `scripted table i/1`. Each scripted table simulates only its own match, with the seed it had as the first table of a forced partition, so the report is the same as when all three matches were played. A full-length held check takes 9.3 s on the sandbox CPU, down from 16.7 s.

The first check saves all 10 nets under `tank/v8/exports/checkpoints/rNNNN/` and `checkpoints/best/`. Later checks save only when the metric improves. If the best round is unchanged for `--patience` rounds (50), training stops, but never before `--min-rounds` (200). A lucky early check therefore cannot end a 1000-round slot at round 55. Before the final eval and the JS export, the run loads `checkpoints/best` when it exists.

`--skip-eval` skips periodic checks and the final league. A smoke run is shorter than `eval_every`, so it does not checkpoint and exports the last weights.

## Round samples

Jacky reads these by hand and sends them back for strategy notes. They are not a score.

Every `--sample-every` training rounds (default 20) the trainer writes that round under `tank/v8/exports/samples/rNNNN/`:

- `round.md` — the page to read. Three matches. Each match opens with the same board line as the console (`1/boost P1 6 (k0 s0 L3 d0)`) and a tally of `kills`, `deaths`, and `suicides`. Then a table: bot, loadout, place, official points, kills, stars, lives, deaths, suicides, and ending hp. Then a short highlight list: kills, deaths (an own-bomb death is marked `own_bomb`), and the first 8 star pickups.
- `round.json` — the same facts, plus the training seed, the three-match partition, each match seed, the PPO line (`skip` when a net had fewer than two transitions), and the round's learning rate and entropy.

`P1` is first. The directory is under `tank/v8/exports/`, which is gitignored. `--sample-every 0` writes nothing. A smoke run of 2 rounds does not hit the default of 20, so it does not write a sample unless you pass `--sample-every 1`.

The log line is `sample round N wrote <path>`. The dump is one round's three matches. It does not keep a tick trace. Hits that do not kill are omitted. Star pickups after the first 8 are omitted, and the markdown says so.

## Scoreboard and own-bomb suicides

Official points are `3×kills + 2×stars + 2×lives`. A seat at 6 with an empty board is three lives and nothing else (`k0 s0 L3`). A seat at 0 is fully dead (`k0 s0 L0`). Early nets often print a board like:

```text
m3  1/boost P1 6 (k0 s0 L3 d0) | 4/pierce P3 0 (k0 s0 L0 d3) | 8/pierce P2 6 (k0 s0 L3 d0) | 3/cloak P4 0 (k0 s0 L0 d3)
m3 tally  kills=0 deaths=6 suicides=6
```

That is expected. It is not a missing kill credit.

`_die` is only reached from `hurt` when hull hp hits 0. Kill credit is incremented only when the shooter is a different seat.

- A rival shell that kills credits `killer.kills` and decrements `victim.lives`. Own shells never resolve against their owner, so a shell cannot be a suicide.
- A bomb hurts every living tank in the blast, including the owner. If the owner dies, `shooter == victim`: `deaths` and `lives` move, `suicides` increments, and nobody's `kills` moves. A rival caught in that blast is a normal kill for the bomber.
- `shooter is None` is not a production path. That death is marked `unattributed`. It does not count as a suicide.

Each match log line is followed by `mN tally  kills=.. deaths=.. suicides=..`. The line adds `FLAG deaths>kills+suicides` when some death was neither a rival kill nor an own-bomb suicide. A 0-kill wipeout whose tally is `deaths == suicides` is the early-net pathology: the net sat on its own bomb. The same board string and tally are written into `round.md` and `round.json`.

## Match end

A match ends when fewer than two seats still have lives, or when the tick cap is reached. One seat left is the sole survivor. Zero seats left is a same-tick wipe. Either way that tick finalizes the scoreboard: the open dense window closes, and the place bonus is paid, the same as on tick `T`.

Taken-out still uses `t/T` with the scheduled cap (`T` is 1200 in a full run and 100 in smoke). An early finish does not rescale those deaths onto the shorter match. A seat that is dead this tick but still has lives left is respawning, and the match continues. Two seats with lives left is still a match.

## Arena and features

Training maps are 21×21. The characters are exactly `. g w s b m`, in that order in the feature one-hot.

- `.` and `g` are passable. `w` blocks hulls, does not block shells, and does not block line of sight. `s`, `b`, and `m` are solid. Out of bounds is steel, and so is any other character.
- The border is steel. `IRON_RING_21` and `generate_arena` are both 4-fold symmetric. The generator is not the official Arena RNG.
- Spawns are `(2, 2)` and its three clockwise rotations, `(18, 2)`, `(18, 18)`, `(2, 18)`. Seat `s` uses index `(s+2) % 4`. The tank stands on the cell center, so the coordinates are `(2.5, 2.5)` and the matching rotations.
- Star sites are the floored center `(10, 10)` plus the axial ring of 3: `(10, 7)`, `(13, 10)`, `(10, 13)`, `(7, 10)`. One live star per wave.
- The 5×5 tile block is 150 floats, one-hot in the charset order above. Width stays 348: tick 1, loadout 4, self 25, rivals 39, pickups 48, shells 42, bombs 16, tiles 150, board 16, events 7.

The JS encoder used to leave an unknown tile on the mound channel. It now uses steel, matching `encode_obs`.

Shield absorbs up to 2 hits and that absorb is not hull `hp_lost`. Boost moves at 1/2 cell per tick. A pierce shell keeps going through brick, mound, and tanks, including a point-blank shot; steel stops it. Cloak hides a tank past Chebyshev 1 and drops when that tank fires. Cloak, boost, and pierce last 30 ticks, the same family as the measured shield, and that duration is still an assumption. The reward lock is unchanged: dense `+2×Δstars + 3×Δkills − 0.5×hp_lost` every 50 ticks, taken-out with `c = 2`, and place `+50 / 0 / −40 / −60`.

## Console log

Every line printed by a training run is also appended to a text file, so an AFK run still has the full record. Stdout and stderr both go to the terminal and to the file. That includes round start and end lines, the leaderboard, held-league progress, sample paths, export and parity lines, and a traceback if the process crashes.

The default file is

```text
tank/v8/exports/logs/train_YYYYMMDD_HHMMSSZ.txt
```

The stamp is UTC. The `Z` is that label. The first line of the run prints the path once:

```text
log file tank/v8/exports/logs/train_20261015_045200Z.txt timezone=UTC started=2026-10-15T04:52:00Z
```

`--log path/to/file.txt` uses that path instead and still appends. `--out` changes the default directory because the default log lives under the export directory. `tank/v8/exports/` is gitignored, and so is `tank/v8/exports/logs/`.

## Source budget

AGX takes one JS file with the weights inlined. The export is `json.dumps` of the float lists plus `tank/v8/js_policy.js`, not a packed binary. Measured on an untrained net (the digit count is the same order after training):

| Width | Parameters | JS size |
| --- | ---: | ---: |
| 128 | 64,151 | 1.36 MiB |
| 256 | 161,047 | 3.41 MiB |
| 512 | 453,143 | 9.58 MiB |

Parameters are `H² + 373H + 23` at feature width 348 (two hidden layers, six heads). A 4 MiB source budget fits width 256 and does not fit width 512. An earlier note of about 1.9 MiB for width 256 does not match this JSON encoding. A width-256 smoke export of `best.js` was 3,570,371 bytes (3.40 MiB). Width 256 is still the one under 4 MiB.

Changing the width changes `best.js`. The source-size check has to be run again on a real export. That re-check is not part of this change.

## Why these three

The held league already decides which checkpoint ships, so the late PPO updates should not thrash it. A wider trunk is the capacity gain that still lands in one file. Cosine decay keeps the early search at `3e-4` and the late updates near `3e-5`. The entropy anneal does the same for action noise: the bonus is there while the league is still moving, and it is an order of magnitude smaller on the last round. The warmup exists so a 1000-round run does not take a full-size step on round 1; smoke is too short for that ramp, so its first round stays at the peak.
