# Tank v8 training

This is how `python -m tank.v8.train` and `bash tank/v8/run.sh` train. `tank/runscript.js` is not touched, and nothing here is tipped.

## Start the run

From the repo root on the 4060 box:

```bash
bash tank/v8/run.sh --full
```

That trains exactly 1000 rounds of 1200 ticks at hidden width 256. There is no early stop. Every 5 rounds a held league is played, and `checkpoints/best` is saved whenever its metric improves. At the end the run restores `checkpoints/best`, plays the held league once more, exports `best.js` and `net_00.js` … `net_09.js`, and fails the process if the JS parity gate misses.

Pass `--full` every time. Without it, `run.sh` only runs the long loop when `torch.cuda.is_available()` is true, so a CPU-only torch wheel silently turns the slot into a 2-round smoke.

Time budget: the last CUDA run trained for 2592 s over 105 rounds (21 held checks included), about 24.7 s a round. At that rate 1000 rounds is about 6.9 hours. On the review sandbox (4 CPU cores, no GPU) a 1200-tick round is 2.1 s and a held check about 9.5 s, which projects to about 67 minutes for 1000 rounds. If `round 1/1000 end` on CUDA prints more than about 5 s, `bash tank/v8/run.sh --full --device cpu` is likely the faster run on that box. Rollouts are batch-1 forwards, so the GPU mostly helps the PPO update.

There is no resume. If the process dies, `checkpoints/best` and `checkpoints/last` still hold weights, but a restart begins again at round 1.

## Why the run no longer stops early

Jacky's last full CUDA run ended with `rounds_ran=105 stop=patience best_round=55`. The held metric did not beat its round-55 value for 50 rounds, so patience fired. 105 rounds is about 10% of the budget. The cosine learning rate was still at 2.93e-4 of its 3e-4 peak and the entropy bonus at 0.0091 of 0.01, so the low-step, low-noise phase that both schedules are built for never ran. The round-55 checkpoint that shipped had no kill-taking. The kill-taking nets in that log (net 3, cloak, 4–6 kills a match) were not what shipped, and the run kept no copy of its final weights. `checkpoints/last` now keeps them.

The held metric is noisy: it is the best of 10 nets' mean place over 12 fixed matches, and a lucky early check can hold it for a long time. Patience on that metric ended the run, but it never made the shipped net worse, because the shipped net is always `checkpoints/best`. So the run now spends the whole budget and keeps the best checkpoint as before.

## Rounds, schedule, and checkpoints

One training round shuffles the 12 seats (10 nets, frozen v5, frozen v6) into three 4-seat matches, plays them lockstep for up to 1200 ticks, and runs one PPO update per net on that net's match.

| Piece | Full run | What it does |
| --- | --- | --- |
| Rounds | exactly `--rounds` (1000) | No patience stop, no `--min-rounds` floor, no frozen-place stop. |
| Learning rate | 5-round linear warmup to `3e-4`, then cosine to `3e-5` on round 1000 | Big steps early, small steps at the end. |
| Entropy bonus | linear from `0.01` on round 1 to `0.001` on round 1000 | Explore early, a quieter policy late. |
| Held league | every `--eval-every` rounds (5) | 3 greedy partitions plus 3 scripted v5/v6 tables, the same 12 matches each time. |
| `checkpoints/best` | when the held metric improves | All 10 nets, plus a `checkpoints/rNNNN` copy. The export loads this. |
| `checkpoints/last` | every held check, and at the end | The current weights, overwritten. Not exported. |

The held metric is the best net's mean place, then its mean score. Lower place wins. Place here is tie-shared: seats that tie on score, kills, stars, lives, and deaths share the mean of the places they cover, so a four-way tie is 1.5 for each seat. Seat index no longer decides a held place. A higher score breaks a tie in the metric.

The first check (round 5) always saves `best`. Each later check either saves or logs `since_best=N`, the number of rounds since the last improvement. That number is information only. It never stops the run.

`--patience`, `--min-rounds`, and `--frozen-place-ceiling` were removed. Passing one exits at startup with a message rather than being silently ignored.

`--skip-eval` turns off the held league entirely (nothing is saved to `best`, and the export uses the last weights). `--eval-every 0` turns off only the periodic checks. A smoke run is shorter than 5 rounds, so it never checkpoints `best` and exports its last weights.

## Reward

The default (`--reward default`) is the PR #39 reward plus two small shaping terms and tie-shared place. Every term below is per seat. `T` is the scheduled match length (1200, or 100 in smoke).

| Term | When | Value |
| --- | --- | --- |
| Dense | every 50-tick window, and on the tick the match ends | `+2×Δstars + 3×Δkills − 0.5×hp_lost` (hull damage only, shield absorbs excluded, no life charge) |
| Taken-out | each death at tick `t` | `−50 × (1 − e^{2(t/T − 1)}) / (1 − e^{−2})`, from −50 at `t = 0` to 0 at `t = T` |
| Place | on the tick the match ends | `+50 / 0 / −40 / −60`; seats tied on (score, kills, stars, lives, deaths) share the mean of their places' bonuses |
| Idle | each full 50-tick window that is idle | `−0.5` (`--idle-penalty`) |
| Star denied | each star a rival picks up while this seat still has lives | `−0.25` (`--star-denied`), paid when the window closes |

A window is idle only when all of these hold: the seat was alive on every tick of the window, it never came within 3 cells (Chebyshev) of a live star or a living rival, and it picked up no star, took no kill, and dealt no hull damage. A window with a death or a respawn in it is never idle; the death already pays taken-out. The short last window of a match that ends early is never idle. Firing at walls does not clear it.

Magnitudes, measured on the first 10 full-length rounds (untrained nets, seed 20261015, mean per net seat per match):

| Term | Mean | Range over rounds 1–10 | Ceiling per match |
| --- | ---: | ---: | ---: |
| taken-out | −80 | −65 to −91 | −150 (three deaths at t = 0) |
| place | −25 | −20 to −25 | −60 |
| idle | −6.5 | −5.3 to −7.8 | −12 (24 windows) |
| star denied | −2.9 | −0.8 to −3.6 | −6 (24 stars) |
| dense | −2.5 | −1.3 to −3.8 | |

Both shaping terms stay under one tenth of the return and well under the smallest place step (20 points, 3rd to 4th). A seat that survives the whole match while camping is still far ahead of one that dies: in round 10, net 0 camped for 20 idle windows and finished at −16, while net 2 in the same match died twice and finished at −139. Idle can nudge survivors toward stars and rivals. It cannot make dying worth it.

Other modes:

- `--reward locked` is the PR #39 reward, term for term: dense, taken-out, and the place table with the seat-index tiebreak. No idle, no star-denied.
- `--reward place_only` is the `+50 / 0 / −40 / −60` table only.
- `--reward place_jacky` is `+100 / −20 / −80 / −100` only.

`--idle-penalty 0` or `--star-denied 0` turns off that one term and keeps the rest of the default. `python -m tank.v8.calibrate` prints the split for a scripted kill and a scripted chip in every mode. The reasoning for each magnitude, and what was rejected, is in `docs/tank/v8/REVIEW_OPUS.md` (Review 2).

## Reading the log

Every line goes to the console and to `tank/v8/exports/logs/train_YYYYMMDD_HHMMSSZ.txt` (UTC). The first line names that file. The second line lists the settings. Check `rounds=1000 ticks=1200 hidden=256 early_stop=off idle_penalty=0.5 star_denied=0.25`.

One training round prints this block. This one is round 10 of the 10-round measurement above, cut to one match; a full run prints `/1000` and its own schedule values:

```text
round 10/10 start  lr=3.000e-05  entropy=0.0010
round 10/10 end  2.11s  transitions=2189  lr=3.000e-05  entropy=0.0010
  m1  2/pierce P3 2 (k0 s0 L1 d2) | 0/shield P2 6 (k0 s0 L3 d0) | 8/boost P4 0 (k0 s0 L0 d3) | 11/shield P1 52 (k2 s20 L3 d0)
  m1 tally  kills=2 deaths=5 suicides=3
  ppo  0:-0.009 1:0.047 2:0.120 3:0.173 4:2.412 5:-0.021 6:-0.393 7:0.019 8:-0.004 9:-0.056
  reward-terms net-seat mean  dense=-2.35 taken_out=-80.80 place=-25.00 idle=-6.10 star_denied=-2.88 total=-117.13 idle_windows=12.2 n=10
  ppo-diag mean/max  kl=0.0001/0.0001 clipfrac=0.0000/0.0000 ev=0.0582/0.2725 v_loss=0.0823/0.2343 gnorm=1.6863/6.2831 H=4.0147/4.1852 kl_stop=0 nonfinite=0
```

- `round N/1000 end` gives the wall time of that round. Multiply by 1000 and add about 200 held checks for the run time.
- Each `mN` cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`. Bots 0–9 are nets, 10 is v5, 11 is v6. `P1` is first by the official order (score, kills, stars, lives, fewer deaths, seat index). The reward shares a full tie; the printed `P` does not.
- `mN tally` sums kills, deaths, and own-bomb suicides. `deaths == suicides` with `kills=0` means the nets are killing themselves with their own bombs. That should fall over the first hundred rounds.
- `reward-terms` is the mean undiscounted return per net seat this round, split by term, and the mean number of idle windows (out of 24). Taken-out and place should dominate. If `idle` ever rivals `place`, or `idle_windows` stays near 24, lower `--idle-penalty`. If `star_denied` sits near −5, v5 is farming every star at the nets' tables.
- `ppo-diag` is the update. `kl` above about 0.03 or `clipfrac` above 0.3 for long stretches means the steps are too big. `ev` (explained variance of the critic) should climb above 0 over the first tens of rounds. `gnorm` in the tens means the value scale is wrong. `kl_stop` and `nonfinite` should be 0.

Every 5 rounds the held league prints progress and one result line:

```text
held round 5 improved  net=08 mean_place=0.833 mean_score=8.000 vs_v5_v6_place=1.500  checkpoint tank/v8/exports/checkpoints/r0005
held round 10 no improvement  net=05 mean_place=1.167 mean_score=6.000 vs_v5_v6_place=1.167  best_round=5 since_best=5
```

`mean_place` is tie-shared, 0 is first. `vs_v5_v6_place` is the same net's mean place on the matches that include v5 or v6, the number that says whether the league is beating the frozen bots. `since_best` grows until the next improvement, and the run carries on regardless.

The end of the run prints `training done  rounds_ran=1000/1000`, `restored best checkpoint round R`, the final held league, `export net i/10`, `parity done feature=… forward=…`, and one line with the shipped net, its loadout, its hash, `rounds_ran=1000 stop=rounds best_round=R`. The process exits non-zero on `PARITY FAIL`.

`tank/v8/exports/summary.json` records `rounds_ran`, `best_round`, `rounds_since_best`, `stop_reason` (always `rounds`), `early_stop` (false), `reward`, `idle_penalty`, `star_denied`, `last_checkpoint`, the schedule, the final held report per net, the export hashes, and both parity numbers.

## Knobs

PPO is factored across move, aim, fire, and util. The loadout head is trained once per match for the six free nets; its advantage is the match's discounted Monte Carlo return minus the value head on the pre-choice features. Illegal logits are −1e9. γ = 0.999 per tick inside a decision interval. GAE λ = 0.95 per decision. Clip 0.2. Four epochs per round, each split into `--minibatches` shuffled minibatches, with advantages normalized over the whole round. Value loss weight 0.5 on targets divided by `--value-scale`. Gradient clip 0.5. A step with a non-finite loss or grad norm is dropped.

| Flag | Full default | Smoke default | Role |
| --- | --- | --- | --- |
| `--rounds` | 1000 | 2 | Training rounds. The run trains all of them. |
| `--ticks` | 1200 | 100 | Match length. |
| `--hidden` | 256 | 256 | Trunk width. 512 does not fit the 4 MiB export. |
| `--reward` | `default` | `default` | `default`, `locked`, `place_only`, `place_jacky`. |
| `--idle-penalty` | 0.5 | 0.5 | Charge per idle window, default reward only. `0` disables. |
| `--star-denied` | 0.25 | 0.25 | Charge per rival star, default reward only. `0` disables. |
| `--lr` | `3e-4` | `3e-4` | Adam peak. |
| `--lr-end` | `3e-5` | `3e-5` | Learning rate on the last round. |
| `--warmup` | 5 | skipped (2 rounds) | Linear ramp to `--lr`. |
| `--entropy` | 0.01 | 0.01 | Entropy bonus on round 1. |
| `--entropy-end` | 0.001 | 0.001 | Entropy bonus on the last round. |
| `--gamma` | 0.999 | 0.999 | Per-tick discount. |
| `--lam` | 0.95 | 0.95 | GAE λ. |
| `--clip` | 0.2 | 0.2 | PPO clip. |
| `--epochs` | 4 | 4 | PPO epochs per round. |
| `--minibatches` | 2 | 2 | Shuffled minibatches per epoch. |
| `--target-kl` | 0.02 | 0.02 | A net stops its remaining PPO steps for the round past 1.5× this approx-KL. `0` disables. |
| `--value-scale` | 50 | 50 | Critic target is return / this. The reward is unchanged. |
| `--eval-every` | 5 | 5 | Held-league period. `0` disables periodic checks. |
| `--eval-rounds` | 3 | 1 | Greedy partitions inside each held league. |
| `--scripted-tables` | 3 | 1 | v5/v6 tables inside each held league. |
| `--sample-every` | 20 | 20 | Readable dump of that training round. `0` disables. |
| `--device` | `auto` | `auto` | `cuda` when present, else `cpu`. |
| `--seed` | 20261015 | 20261015 | |
| `--out` | `tank/v8/exports` | same | Exports, checkpoints, samples, logs. |
| `--log` | `{out}/logs/train_YYYYMMDD_HHMMSSZ.txt` | same | Console tee, UTC. |

`--full` and `--smoke` pick the round, tick, eval-round, and scripted-table defaults. Passing any of those flags overrides the default. CPU with no flags is smoke.

### Learning-rate and entropy formulas

Round `t` runs from 1 to the cap `C`, peak `η`, floor `η_min`, warmup `W`.

- When `C > W` (full run, `W = 5`): for `t ≤ W`, `η_t = η · t / W`, so round 1 is `6e-5` and round 5 is `3e-4`. For `t > W`, `p = (t − W) / (C − W)` and `η_t = η_min + ½ (η − η_min)(1 + cos(π p))`. Round `C` is `3e-5`.
- When `C ≤ W` (smoke, `C = 2`): no warmup, `p = (t − 1)/(C − 1)`. Round 1 is `3e-4`, round 2 is `3e-5`.
- `--warmup 0` is pure cosine on any cap.

The entropy bonus is `0.01 + (0.001 − 0.01) · (t − 1)/(C − 1)`. Both schedules use `C = --rounds`, and the run now always reaches `C`.

## Round samples

Jacky reads these by hand and sends them back for strategy notes. They are not a score.

Every `--sample-every` training rounds (default 20) the trainer writes that round under `tank/v8/exports/samples/rNNNN/`:

- `round.md` — the page to read. A reward-terms line (the same means as the console `reward-terms` line), then three matches. Each match opens with the same board line as the console (`1/boost P1 6 (k0 s0 L3 d0)`) and a tally of `kills`, `deaths`, and `suicides`. Then a table: bot, loadout, place, official points, kills, stars, lives, deaths, suicides, ending hp, idle windows, and that seat's training return for the match (all reward terms, undiscounted). Then a short highlight list: kills, deaths (an own-bomb death is marked `own_bomb`), and the first 8 star pickups.
- `round.json` — the same facts, plus the training seed, the reward mode and shaping magnitudes, the three-match partition, each match seed, each seat's reward split by term, the PPO line (`skip` when a net had fewer than two transitions), and the round's learning rate and entropy.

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

A match ends when fewer than two seats still have lives, or when the tick cap is reached. One seat left is the sole survivor. Zero seats left is a same-tick wipe. Either way that tick finalizes the scoreboard: the open dense window closes, and the place bonus is paid, the same as on tick `T`. That short last window is never charged as idle.

Taken-out still uses `t/T` with the scheduled cap (`T` is 1200 in a full run and 100 in smoke). An early finish does not rescale those deaths onto the shorter match. A seat that is dead this tick but still has lives left is respawning, and the match continues. Two seats with lives left is still a match.

## Arena and features

Training maps are 21×21. The characters are exactly `. g w s b m`, in that order in the feature one-hot.

- `.` and `g` are passable. `w` blocks hulls, does not block shells, and does not block line of sight. `s`, `b`, and `m` are solid. Out of bounds is steel, and so is any other character.
- The border is steel. `IRON_RING_21` and `generate_arena` are both 4-fold symmetric. The generator is not the official Arena RNG.
- Spawns are `(2, 2)` and its three clockwise rotations, `(18, 2)`, `(18, 18)`, `(2, 18)`. Seat `s` uses index `(s+2) % 4`. The tank stands on the cell center, so the coordinates are `(2.5, 2.5)` and the matching rotations.
- Star sites are the floored center `(10, 10)` plus the axial ring of 3: `(10, 7)`, `(13, 10)`, `(10, 13)`, `(7, 10)`. One live star per wave.
- The 5×5 tile block is 150 floats, one-hot in the charset order above. Width stays 348: tick 1, loadout 4, self 25, rivals 39, pickups 48, shells 42, bombs 16, tiles 150, board 16, events 7.

The JS encoder used to leave an unknown tile on the mound channel. It now uses steel, matching `encode_obs`.

Shield absorbs up to 2 hits and that absorb is not hull `hp_lost`. Boost moves at 1/2 cell per tick. A pierce shell keeps going through brick, mound, and tanks, including a point-blank shot; steel stops it. Cloak hides a tank past Chebyshev 1 and drops when that tank fires. Cloak, boost, and pierce last 30 ticks, the same family as the measured shield, and that duration is still an assumption. The reward is in [Reward](#reward) above.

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

Parameters are `H² + 373H + 23` at feature width 348 (two hidden layers, six heads). A 4 MiB source budget fits width 256 and does not fit width 512. An earlier note of about 1.9 MiB for width 256 does not match this JSON encoding. A width-256 smoke export of `best.js` on this branch is 3,570,725 bytes (3.41 MiB). Width 256 is still the one under 4 MiB. The reward change does not touch the network or the export.

Changing the width changes `best.js`, and the source-size check has to be run again on a real export.

## Why this schedule

The held league decides which checkpoint ships, so late PPO updates cannot replace a better earlier snapshot. That is what makes it safe to train the whole budget. Cosine decay keeps the early search at `3e-4` and the late updates near `3e-5`, and the entropy anneal does the same for action noise. Both only finish if the run reaches its last round, which it now always does. The warmup exists so a 1000-round run does not take a full-size step on round 1. Smoke is too short for that ramp, so its first round stays at the peak.
