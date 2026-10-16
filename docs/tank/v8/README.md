# Tank v8 — neural self-play

This tree is a separate path from the live rule bot. `tank/runscript.js` is untouched and nothing here is tipped to agx.cool.

v8.2 is a lockstep simulator of rsi-tank-3.1, a factored decision network, and an exporter that writes one AGX `act(o)` file with the weights inlined. Training is self-play in a league of 8 networks, two scripted teachers, and two frozen rule bots. The policy is the only decision maker. A NaN or a throw becomes `{commands:[{type:'wait'}]}`.

v8.3 changes the training reward to `--reward rank` and adds a 200-round warm-to-full bridge.

- Every term is in official points.
- A death costs its life plus `ρ × ticks out of play / 50`: the respawn trip, or every tick left for the final death.
- Place is `+9 / +3 / −3 / −9` on the official standings.
- The simulator plays the platform's one-live-star rules in that mode.
- Each round logs every seat's reward by term.

v8.4 keeps the rank reward and fixes what the live tip did on rsi-tank-3.1:

- The simulator plays the platform's shells (`--shell-rules platform`). It matches both 2026-10-16 TEST replays on every shell tick (`python3 -m tank.v8.replay_check`). Only a diagonal shell that meets steel reflects, at most twice, and a reflected shell can hit its owner. A straight shell stops on steel. Brick and mounds never reflect: they absorb the shell and lose 1. Pierce is the next shell only, at 2 damage, and it destroys the one block it breaks through.
- Fire is masked when the shot is a steel dud or can bounce back onto the shooter (`--fire-guard`). The same guard is in the exported JS.
- Each shell that touches no rival costs 0.05 (`--wasted-shot`).
- The trunk is 348 → 256 → 128 (125,207 parameters). "256 channels" is fc1, the 256 units on the 348 input features. fc2 drops from 256 to 128, and the JS forward pass skips zero inputs. On the 313 calls the tip answered in the TEST traces, a random-init `best.js` (1.454 MiB) projects to 2.6 s of the 10 s seat CPU budget, 3.9 s with the 1.5× load headroom, and at most 5.2 s for any trained weights of that shape. The shipped tip projects to 41.8 s. `python3 -m tank.v8.budget` measures any export.

The rules review, the formulas, the why for each change, and the A/B are in `docs/tank/v8/TRAINING.md`. The [Reward](#reward) section below is the v8.2 reward, still available as `--reward default`.

## One command

From the repo root, on the 4060 box:

```bash
bash tank/v8/run.sh --full
```

That installs `torch` and `quickjs` and runs `python3 -m tank.v8.train --full`: 50 star-curriculum rounds, then exactly 10000 rounds of 1200 ticks on the 348 → 256 → 128 trunk, with no early stop. The curriculum pays +8 per star, fills all five star sites, and pays a signed dense bonus of 0.5 per Manhattan cell closed toward the map center `(10, 10)`. Farmers are not benched. Warm rounds put edge, hunter, v5, and v6 on one table and the eight nets on the other two, and those nets cannot place a bomb. Full rounds shuffle all 12 seats so the teachers sit with the nets, and bombs are legal again. That center term is Jacky's v8.1 lesson: under the 5×5 tile view a corner spawn cannot see the center, so the star term never fires until the walk inward is paid. It is off for the 10000. A held league runs every 20 full rounds. Each of the eight nets keeps its own best 3 weight files. `best.js` is the single file with the lowest checkpoint score. The run ends with the JS export of that file and the parity gate. Always pass `--full`: without it, a CPU-only torch silently runs the 2-round, 100-tick smoke (`bash tank/v8/run.sh` with no flags is that smoke). How to read the log, the reward, the 348 inputs, and every knob are in `docs/tank/v8/TRAINING.md`. Why this cut exists, on top of the PR #40 reward, is in `docs/tank/v8/REVIEW_OPUS.md` (Review 4).

The notebook `tank/v8/train_v8.ipynb` is the same full run. Run All from the repo root trains the 50 + 10000 budget. Set `SMOKE = True` in its train cell for a 2-round check. Jacky is watching the PR #40 1000-round run separately. This cut does not resume it.

Useful flags:

```bash
bash tank/v8/run.sh --full                 # 50 curriculum + 10000 x 1200 (first 200 are the bridge), rank reward, v8.4 shells
bash tank/v8/run.sh --full --device cpu    # same run, forced onto the CPU
bash tank/v8/run.sh --full --shell-rules v8.2 --fire-guard off --wasted-shot 0 --hidden 256  # v8.3 exactly
python3 -m tank.v8.budget --module tank/v8/exports/best.js  # seat CPU budget of an export
bash tank/v8/run.sh --full --reward default --hidden 256  # the v8.2 reward and simulator, as trained on 952d907
bash tank/v8/run.sh --full --forfeit-ema 0 # rank reward with the forfeit rate held at --forfeit-rate (1.0)
bash tank/v8/run.sh --full --reward locked # PR #39 reward (no idle, no star-denied, seat tiebreak)
bash tank/v8/run.sh --full --idle-penalty 0 --star-denied 0   # default reward without the two shaping terms
bash tank/v8/run.sh --reward place_only    # ablation
bash tank/v8/run.sh --reward place_jacky   # ablation
python3 -m tank.v8.calibrate               # reward numbers, no training
python3 -m tank.v8.replay_check docs/tank/traces/*_replay.json  # platform shells vs the TEST replays
python3 -m unittest tank.v8.tests.test_v8
```

Seed is `20261015` (`--seed` overrides it).

## Training strategy

A run trains 50 curriculum rounds and then every one of its `--rounds` (10000 on `--full`). There is no patience stop, no minimum-round floor, and no frozen-place stop; those flags were removed. The held league picks which file ships, one net at a time. Trunk width, the learning rate, and the entropy bonus are below. Formulas, the full knob list, and the source-size budget are in `docs/tank/v8/TRAINING.md`.

- The trunk defaults to 348 → 256 → 128 (`--hidden 256,128`). `--hidden 256` is the v8.3 square trunk, 348 → 256 → 256. A random-init export is 1.454 MiB of JS at 256 → 128 and 1.86 MiB at 256 → 256. The binding limit is the 10 CPU seconds per seat, not the 4 MiB source (`docs/tank/v8/TRAINING.md`, v8.4 size cut).
- Adam's peak is `1e-3`. The 50 curriculum rounds ramp linearly up to that peak (round 1 is `2e-5`, round 50 is `1e-3`). The 10000 then cosine-decays to `1e-4`. The floor is 10× under the peak, the same ratio as the old `3e-4` to `3e-5`. `--warmup` stays 20 and is the ramp only when `--star-warmup 0`. Smoke's cap is 2, so it skips warmup: round 1 is `1e-3` and round 2 is `1e-4`. Each round logs `lr=` and `entropy=`.
- Entropy stays `0.01` through the curriculum, then anneals linearly to `0.001` on full round 10000. Both anneals finish because the run always reaches that round.
- Held league: every 20 full rounds, 3 greedy partitions plus 3 scripted v5/v6 tables. The log prints `scripted table i/3`. Smoke still plays one scripted table. Each net writes its own `checkpoints/net_XX/top{1,2,3}.pt`. `checkpoints/last` is the current weights, one file per net, refreshed on every check.
- Every 20 training rounds (`--sample-every`, `0` disables) a readable dump of that round is written to `tank/v8/exports/samples/rNNNN/round.md` and `round.json`. The leaderboard cell is `1/boost P1 6 (k0 s0 L3 d0)`, with a per-match tally of kills, deaths, and own-bomb suicides. The same console lines are appended to `tank/v8/exports/logs/train_YYYYMMDD_HHMMSSZ.txt` (UTC; `--log` overrides the file). See `docs/tank/v8/TRAINING.md`.

- Review changes (`docs/tank/v8/REVIEW_OPUS.md`): critic targets are return / 50 (`--value-scale`; the v8.3 rank reward uses 10 because its returns are about a fifth as large), two PPO minibatches per epoch (`--minibatches`) with a per-net KL stop (`--target-kl 0.02`), and (Review 2) no early stop at all. Each free net's loadout pick is credited with the match return minus a pre-choice baseline. Scripted held tables simulate only their own match. Non-finite PPO steps are dropped. Each round prints a `ppo-diag` line (KL, clip fraction, explained variance, value loss, grad norm) and a `reward-terms` line (mean return per net seat by reward term). Review 2 adds the idle and star-denied terms and tie-shared place to the default reward. Review 4 is this cut: the star curriculum (including the v8.1 center breadcrumb), the H checkpoint score, per-net top 3, the edge and hunter teachers, and the `1e-3` schedule.

These are capacity, a smaller step size later in the run, and less late policy noise. Deeper nets, recurrence, imitation of the frozen bots, and population-based training are not in this cut. A wider export changes `best.js` size, so the source-size check needs another look after a real export. That check is outside this change.

## Reward

This section is the v8.2 reward (`--reward default`). The v8.3 training default, `--reward rank`, is in `docs/tank/v8/TRAINING.md` (The rank reward).

v8.2 training reward for the 10000 full rounds, match length `T` (1200 in a full run, 100 in smoke). The 50 curriculum rounds use the same terms with the dense star coefficient at +8, five stars a wave, and `+0.5` per Manhattan cell closed toward `(10, 10)` (signed, so a trip back out cancels it). Farmers play on the teacher table, and nets cannot place a bomb. That center term is the v8.1 lesson in `docs/tank/v8/TRAINING.md`. It is off after the curriculum:

**Dense**, every `W = 50` ticks, on the windows that close at ticks 50, 100, … and on the tick the match ends if that tick is not already a window boundary:

```text
+2 × Δstars + 3 × Δkills − 0.5 × hp_lost
```

`hp_lost` is hull points removed inside that window. Shield absorbs add nothing. The killing blow's hull points stay in `hp_lost` (a 3 hp tank that dies in one hit contributes −1.5; a 1 hp tank contributes −0.5). The life counter is a different term.

**Taken-out**, once per death at tick `t`:

```text
−50 × (1 − exp(c × (t/T − 1))) / (1 − exp(−c))    with c = 2
```

`t = 0` is −50. `t = T` is 0. At `t = T/2` the closed form is about **−36.55**. An earlier note said the middle was about −31. That figure does not match `c = 2` (`c ≈ 1` would). Training keeps `c = 2` and the closed form.

**Place**, on the tick the match ends, by the official score `3×kills + 2×stars + 2×lives`. The match ends when fewer than two seats still have lives (one survivor, or a same-tick wipe) or when tick `T` is reached. Taken-out still divides by the scheduled `T`, not by the tick an early finish happens on:

| Place | Default | `place_jacky` ablation |
| --- | ---: | ---: |
| 1st | +50 | +100 |
| 2nd | 0 | −20 |
| 3rd | −40 | −80 |
| 4th | −60 | −100 |

The official order breaks ties by kills, then stars, then lives, then fewer deaths, then lower seat index. The default reward does not use that last step: seats tied on score, kills, stars, lives, and deaths share the mean of their places' bonuses (a four-way tie is −12.5 each). `--reward locked` keeps the seat-index tiebreak.

**Idle**, default reward only, −0.5 (`--idle-penalty`) for each full 50-tick window in which the seat was alive on every tick, never came within 3 cells (Chebyshev) of a live star or a living rival, and had no star, no kill, and no hull damage dealt. At most −12 per 1200-tick match.

**Star denied**, default reward only, −0.25 (`--star-denied`) for each star a rival picks up while this seat still has lives, paid when the window closes. At most −6 per 1200-tick match.

Why those magnitudes, and what was rejected, is in `docs/tank/v8/REVIEW_OPUS.md` (Review 2). Measured sizes on full-length rounds are in `docs/tank/v8/TRAINING.md`.

Lives still move the official score, so they still move place. They are not subtracted again inside the dense window. A scripted check (`python3 -m tank.v8.calibrate`) kills seat 0 for 3 hull points at tick 10 of a 100-tick match:

| Mode | Seat 0 total | Split |
| --- | ---: | --- |
| default | −110.2673 | taken-out −48.2673 + dense −1.50 + place −60 + idle −0.50 (window 2) |
| default, 1 hp chip, no death | −14.00 | dense −0.50 + place −12.50 (four-way tie) + idle −1.00 (two windows) |
| `locked` | −109.7673 | taken-out −48.2673 + dense −1.50 + place −60 |
| `place_only` | −60 | place only |
| `place_jacky` | −100 | place only |

Charging the lost life a second time (the official 2 life-points, or 1 life) would move the default kill total off that split. The unit test `test_kill_does_not_charge_the_life_in_the_dense_window` locks the split. Hull loss is applied once: the window that closes at tick 50 consumes it, and the window at tick 100 does not replay it.

Ablations, `--reward`:

- `locked` — the PR #39 reward: dense, taken-out, and the place table with the seat-index tiebreak
- `place_only` — the +50 / 0 / −40 / −60 table only
- `place_jacky` — the +100 / −20 / −80 / −100 table only

## League

Twelve seats. Warm rounds put the four teachers on one table and the eight nets on the other two. Full rounds and held-league greedy rounds shuffle all twelve, so the teachers sit with the nets.

| Slot | Who | Loadout |
| --- | --- | --- |
| 0–3 | networks, one locked loadout each | shield, boost, pierce, cloak |
| 4–7 | networks, loadout head sampled once per match | one of those four |
| 8 | scripted `tank/v8/frozen/edge.js` | pierce (edge patrol, shoot the nearest visible rival) |
| 9 | scripted `tank/v8/frozen/hunter.js` | boost (chase the scoreboard leader) |
| 10 | frozen `tank/v8/frozen/v5.js` | shield (agx version 5 star-farm) |
| 11 | frozen `tank/v8/frozen/v6.js` | shield (agx version 6 low-hp D1–D5) |

Seats 8 and 9 replaced the two extra free nets. They are deterministic, they do not path to stars, and they are not tip candidates. The live PR #40 run showed why: frozen v5 and v6 vacuum the stars (v5 at 19–23 stars, about 40 points) while a kill-taking net scores 12–18, and the nets pay star-denied without ever getting the +2. Two more free nets in that vacuum do not teach contact. Edge clears the ring and shoots. Hunter chases the current leader. v5 and v6 stay. Warm rounds seat all four teachers together, so the two net tables have no farmer and no edge teacher, and nets 0–7 cannot place a bomb. Full rounds mix the four teachers back in with the nets and turn bombs back on. Farmers are not benched.

Slot 10 is blob `847ca076f91201ce2d027fda0edeefc7f5dca1af` from commit `a8f39f54b89b13abf9d84cfbb7949ffca04092fa`. Slot 11 is blob `11fd023abc580c6b5b2f3596857c3ea98fdc1484` from commit `3c5a8fb880395a6585b9bbd3fec49919831a62a6`. File hashes and the check commands are in `docs/tank/v8/frozen.md`. `tank/runscript.js` on this branch is not those files and is not modified. Edge and hunter are new files in this cut, not copies of a tipped blob.

Locked nets ignore the loadout head. Free nets see a feature vector with the skill one-hot empty, sample once, then play that skill for the match. Export bakes one legal string into each JS file (the locked skill, or the greedy loadout head on a zero vector for a free net).

## Net inputs

The policy input is the 348-float `encode_obs` vector. It is documented by purpose in `docs/tank/v8/TRAINING.md`, one range per group: clock, loadout, own position and status, nearest rivals, stars and other pickups, shells, bombs, the 5×5 tile view, the table scoreboard, and this step's events. Star and rival coordinates live inside those object slots. Masks (move, aim, fire, util) are separate 0/1 vectors. Warm rounds turn the bomb bit off for nets 0–7. Heads are move, aim, fire, util, loadout, and value.

## Training log

Every line is flushed. A round prints when it starts and when PPO finishes, then a compact board. `P1` is first place. The score on each seat is the official points `3×kills + 2×stars + 2×lives`, followed by `(k kills, s stars, L lives, d deaths)`. The next line is that match's kill / death / suicide tally. A net with fewer than two transitions is `skip` on the PPO line. The block below is the line shape.

```text
round 1/10000 start  lr=1.000e-03  entropy=0.0100  star_coef=2 stars_per_wave=1 center_coef=0 bench=none seating=mixed net_bomb=on
round 1/10000 end  2.1s  transitions=221  lr=1.000e-03  entropy=0.0100
  m1  0/shield P2 6 (k0 s0 L3 d0) | 10/shield P1 8 (k0 s1 L3 d0) | 4/cloak P4 4 (k0 s2 L0 d3) | 11/shield P3 6 (k0 s0 L3 d0)
  m1 tally  kills=0 deaths=3 suicides=3
  m2  1/boost P1 8 (k0 s1 L3 d0) | 2/pierce P3 4 (k0 s2 L0 d3) | 5/shield P2 6 (k0 s0 L3 d0) | 8/pierce P4 2 (k0 s1 L0 d3)
  m2 tally  kills=0 deaths=6 suicides=6
  m3  3/cloak P1 9 (k1 s0 L3 d0) | 7/boost P2 6 (k0 s0 L3 d0) | 6/pierce P3 4 (k0 s2 L0 d3) | 9/boost P4 2 (k0 s1 L0 d3)
  m3 tally  kills=1 deaths=6 suicides=5
  ppo  0:1.234 1:skip 2:0.812 3:0.440 4:0.220 5:skip 6:0.105 7:0.331
```

Seats 8 and 9 appear on the board as pierce and boost. They do not appear on the PPO line. Curriculum rounds use the prefix `warm N/50` and log `star_coef=8 stars_per_wave=5 center_coef=0.5 bench=none seating=teacher-table net_bomb=off`. Full rounds log `seating=mixed net_bomb=on`.

After training, the post-train eval prints `eval round i/n` and `scripted table i/3` (smoke prints one scripted table, `i/1`). Export prints `export net i/8`. Parity prints `parity start` and `parity done feature=… forward=…`.

## Checkpoints (no early stop)

The full default is 50 curriculum rounds plus `--rounds 10000`, and the run trains every one of them. Smoke stays 2 rounds × 100 ticks and skips the curriculum. `--full` and `--smoke` still select those defaults. Passing `--rounds` yourself sets the full-phase budget.

Every `--eval-every` full rounds (default 20) the trainer rebuilds `Random(seed + 10007)` and plays a fixed greedy league: `--eval-rounds` partition rounds (3 when not smoking, 1 when smoking) plus `--scripted-tables` scripted tables against frozen v5 and v6 (default 3; smoke's default is 1). The three full-run tables are `[0, v5, v6, 1]`, `[1, v5, v6, 2]`, and `[2, v5, v6, 3]`. The log prints `scripted table i/3`. Curriculum rounds are not checked.

The score, lower better, is `H = mean_place − 0.05×mean_score − 0.15×mean_kills`. Place is tie-shared: seats tied on score, kills, stars, lives, and deaths share the mean of their places, so seat index does not decide it. The old key was place first and score only as a tiebreak, which is how round 55 of the CUDA run shipped a no-kill net. The formula and the numeric table are in `docs/tank/v8/TRAINING.md`. `vs_teacher_place` is logged. It is not a gate.

Each check keeps that net's own best three held rounds. One file is one net:

```text
tank/v8/exports/checkpoints/net_00/top1.pt
tank/v8/exports/checkpoints/net_00/top1.json
tank/v8/exports/checkpoints/net_00/top2.pt
tank/v8/exports/checkpoints/net_00/top3.pt
…
tank/v8/exports/checkpoints/net_07/top1.pt
tank/v8/exports/checkpoints/tip.json
tank/v8/exports/checkpoints/nets_index.json
tank/v8/exports/checkpoints/last/net_00.pt
```

There is no `checkpoints/best` directory and no `rNNNN` pack of every net. A file under `net_03/` is net 3's `state_dict` only. Teachers (seats 8–11) are scripts and have no checkpoint. `tip.json` names the rank-1 file with the lowest H. That is the only file `best.js` loads. Equal H keeps the earlier round. Every check, and the end of training, also overwrites `checkpoints/last/` with the current weights, one file per net. `last/` is not ranked and is not the tip. Adam moments are not stored, so there is no resume. A check whose global tip does not improve logs `since_best=N` and still updates each net's own top 3. Nothing stops the run before its last full round. `--patience`, `--min-rounds`, and `--frozen-place-ceiling` were removed and exit at startup if passed.

`--skip-eval` skips both the periodic checks and the final league, so no top file is written. `--eval-every 0` turns off only the periodic checks.

Before the final eval and the JS export, the run loads each net from its own `checkpoints/net_XX/top1.pt` when this run wrote a tip. Those eight files can come from different rounds. `best.js` is the stored tip net, not whoever wins the mixed re-eval. A smoke run is shorter than `eval_every`, so it exports the last training weights and says so.

`summary.json` records `cut` (`v8.2`), `star_warmup`, `star_warmup_ran`, `rounds_cap`, `rounds_ran`, `best_round`, `rounds_since_best`, `stop_reason` (always `rounds`), `early_stop` (false), `checkpoint_formula`, `tip`, `reward`, `idle_penalty`, `star_denied`, `last_checkpoint`, `value_scale`, `minibatches`, `target_kl`, `eval_every`, `eval_rounds`, and `scripted_tables`. The field `rounds` is the full-phase budget.

## Network and actions

Trunk: two ReLU layers, 256 then 128 units by default (`--hidden 256,128`). Every weight matrix starts Gaussian, and every bias starts at 0. The trunk uses He normal `N(0, 2/fan_in)`, and the six output heads use `N(0, 0.01²)`, so the policy starts near uniform and the critic near constant. Std values and the audit are in `docs/tank/v8/TRAINING.md` (Weight initialization). Factored categorical heads:

| Head | Values |
| --- | --- |
| move | wait, face north, east, south, west, then one `go` when the cell is legal |
| aim | turret 0..7, emitted when it changes |
| fire | no, yes (only with ammo and `fireCd` clear; with `--fire-guard`, not a steel dud or a shot that can bounce back onto the shooter, given the drawn move and aim) |
| util | none, skill, bomb |
| loadout | shield, boost, pierce, cloak (free nets, once per match) |
| value | critic |

Illegal logits are set to −1e9. Training samples, in the order move, aim, fire, util, so the fire mask can depend on the move and aim. Export is greedy argmax in the same order. Log probability is the sum of the four decision heads under the masks that were applied. PPO, γ = 0.999 per tick inside a decision interval, λ = 0.95, clip 0.2. The place bonus lands on the tick the match ends, inside whichever decision interval covers that tick.

Commands are `go`, `turn` (`left`/`right`), `aim` (`dir` 0..7), `fire`, `skill`, `bomb`, `wait`. At most 16. A plan that would step onto steel, brick, mound, water, a rival, or a bomb becomes `wait`. An empty plan becomes one `wait`.

### `act(o)` and `onIdle`

The platform calls `act(o)` and takes `{commands, speech, loadout?}`.

- `commands` is a non-empty list of at most 16 of the command types above.
- `speech` is a list. The exported net sends `[]`. The frozen kit sends at most one string, trimmed to 40 characters.
- `loadout` is one of `shield`, `boost`, `pierce`, `cloak`, and it is present only when `o.first` is true. Later decisions omit it. If a first observation omits the field, the kit fallback is shield. The exporter always sends one of the four names.
- In the exported net, a NaN feature, a non-finite pre-activation, hidden unit, or logit, a layer shape that does not match its weight, or a throw becomes `{commands:[{type:'wait'}], speech:[]}`. ReLU does not turn NaN or −Infinity into 0.

Frozen v5 and v6 do not hand-write `act`. Their entry is `act(o) = TankKit.step(o, onIdle)`. The kit calls `onIdle(me, rivals, game)` once per decision. `onIdle` queues with `me.go(n)`, `me.turn('left'|'right')`, `me.face(0..3)`, `me.aim(0..7)`, `me.aimAt(x, y)`, `me.fire()`, `me.useSkill()`, `me.bomb()`, `me.wait(n)`, and `me.speak(text)`. The kit throws if that queue would pass 16; both tipped scripts cap their own plans at 14, and an empty plan becomes one `wait`. `o.first` is not an argument of `onIdle`. Each frozen file wraps `TankKit.step` and clears its match state when `o.first` is set, because that flag never reaches `onIdle`.

`game` is the kit view of the same observation: `tick`, `size`, `center`, the cached `map`, `tile(x, y)` (out of bounds reads as steel), `passable`, `headings` (dir 0..7), `dirTo`, `pickups`, `shells`, `bombs`, and `scoreboard`. The kit turns the tuple rows below into `{kind,x,y}`, `{x,y,dir,owner}`, `{x,y,fuse,owner}`, `{seat,score,lives,alive}`, and events `{type,a,b}` before `onIdle` sees them.

### Observation fields

`Match.observation` in `tank/v8/sim.py` is the object both `encode_obs` and the frozen `act(o)` receive. Rows are tuples, which is the shape the kit indexes. The Python encoder also accepts the dict form of those rows.

| Field | Contents |
| --- | --- |
| `tick` | int, the decision tick |
| `first` | true only on that seat's first consumed observation of the match. Respawn does not set it again |
| `size` | 21 |
| `center` | `[x, y]` |
| `map` | 21 strings, row `y`, characters `. g w s b m`. The kit caches this between calls |
| `me` | `seat`, `x`, `y`, `cell` `[x, y]`, `moving`, `hull` 0..3, `turret` 0..7, `hp`, `ammo`, `fireCd`, `reload`, `skill`, `skillCd`, `effects` (`shield`, `cloak`, `boost`, `spawn_guard`, `pierce`, ticks left), `shieldHp`, `pierce`, `bombCd`, `bombActive`, `lives`, `score`, `kills`, `deaths`, `stars` |
| `rivals` | visible seats only, nearest not yet sorted: `seat`, `x`, `y`, `cell`, `moving`, `hull`, `turret`, `hp`, `effects` |
| `board` | four rows `[seat, score, lives, alive]` with `alive` 0 or 1 |
| `shells` | `[x, y, dir, owner]` |
| `pickups` | `[kind, x, y]`, `kind` one of `star`, `repair`, `ammo` |
| `bombs` | `[x, y, fuse, owner]` |
| `events` | `[type, a, b]`, consumed on read. `hit_taken` (`a` hull points removed, `b` shooter or −1), `hit_dealt` (`a` hull points, `b` victim), `pickup` (`a` kind), `died` (`a` lives left), `respawn` (`a`, `b` cell), `kill` (`a` victim), `rejected`. A shield absorb that removes no hull writes no hit event |

Rivals are filtered with the visibility rule before this object is built: line of sight (water does not block; a diagonal is blocked when both side cells are solid), grass hides past Chebyshev 1 unless the target fired within 5 ticks, cloak hides past Chebyshev 1. The map itself is always present.

## Features

`encode_obs` in `tank/v8/features.py` is the training encoder. The JS file reimplements the same layout. `feature_names()` is the schema (348 floats).

| Block | Width | Scaling |
| --- | ---: | --- |
| tick | 1 | `/ 1200` |
| loadout | 4 | one-hot, empty until a skill is chosen |
| self | 25 | position `/ size`, hull `/ 3`, turret `/ 7`, hp `/ 3`, ammo `/ 4`, cooldowns over their maxima, effects over their durations, kills `/ 10`, stars `/ 10`, deaths `/ 3`, score `/ 60` |
| rivals | 3 × 13 | nearest visible rivals, Chebyshev |
| pickups | 8 × 6 | nearest star / repair / ammo |
| shells | 6 × 7 | nearest, plus a closing scalar |
| bombs | 4 × 4 | fuse `/ 20` |
| tiles | 5 × 5 × 6 | one-hot `. g w s b m`, out of bounds as steel |
| board | 4 × 4 | score `/ 60`, lives `/ 3`, alive, self |
| events | 7 | hit_taken, hit_dealt, pickup, died, respawn, kill, rejected |

The encoder reads the observation fields above. Partial observability is the rival list. Training and export call the same Python encoder; the shipped file is the JS copy, checked to 1e-9 on holdout observations. The JS bot caches `o.map` the way the kit does.

## Simulator

`tank/v8/sim.py` steps one match. The trainer runs three matches lockstep. Each net's forward runs on CUDA when it is present, one decision at a time, because the eight nets sit in different matches. Movement, shots, and the four teachers stay in Python / Node. That is the honest 4060 split: the MLP and PPO update are the GPU part; the tick loop is not a CUDA kernel.

Trace-backed (see `docs/tank/v8/data_manifest.json`, blobs on `main`):

- Map 21×21, tiles exactly `. g w s b m`, tick cap 1200 (the match also ends when fewer than two seats still have lives), 3 lives, hp 3, each hit removes 1 hull hp, ammo 4, fire cooldown 5, reload 12, skill cooldown 120
- Normal speed 1/3 cell per tick, boost 1/2, stored as 2 and 3 cell-sixths
- Shells move one Chebyshev cell per tick and deal 1 hull damage
- Shield 30 ticks, shield hp 2, absorb 1, and that absorb is not hull `hp_lost`
- Spawn guard 20, first observation after respawn reads 19; respawn delay 30
- Stars at tick % 50 == 0, one live star in the full league, one of the five sites (center plus the axial ring). The 20-round curriculum fills every empty site
- Supplies at tick % 150 == 75, ammo then repair, and a kind does not respawn while that kind is still on the map
- Repair pickup is +1 hp
- Score field is `2×lives + 3×kills + 2×stars`. Three lives and an empty board is 6. A kill is +3 for the shooter. A star is +2. Zero lives is taken out
- Spawns: seat `s` uses index `(s+2)%4` of `(2.5,2.5), (18.5,2.5), (18.5,18.5), (2.5,18.5)`; hull `(index+1)%4`; turret `hull*2+1`
- No spawn guard on the opening spawn, only after a death
- Decision observations are the start of the tick, which is the end of the previous tick (a skill cast this tick is already counted down once on the next decision)

`IRON_RING_21` is the static map from replay `8f76e226` (铁环-21). It is 4-fold symmetric, and so is `generate_arena(seed)`. The official Arena RNG is not in this repo, so a generated map will not match a live seed cell for cell. Calibrate movement and combat on `iron`. `python3 -m tank.v8.calibrate` prints the reward split. `python3 -m unittest tank.v8.tests.test_v8` checks speeds, the illegal `go`, the star wave, reload, respawn, the platform shells against the TEST replays, the seat CPU budget, and the JS parity.

## Weights hash

After a run, `tank/v8/exports/summary.json` lists each net. The hash is SHA-256 over `state_dict` order of the parameter name (UTF-8) followed by the little-endian float32 bytes of that tensor. The same function is `tank.v8.model.weights_sha256`. A smoke hash and a full-run hash differ; both use this procedure. The JS file embeds the same float32 values as JSON, so the forward pass can be checked without loading a sidecar at match time.

On its first call, `act` builds every layer into a `Float64Array` and checks its shape and that every weight is finite. After that it checks only each pre-activation, hidden unit, and logit. A NaN or an infinity in `fc1` / `fc2` (including a bias of NaN or −Infinity) and a layer shape that does not match its weight, bias, and input all return `{commands:[{type:'wait'}]}` before any aim or move is decoded. ReLU does not map those values to 0. After that, each linear layer multiplies only the nonzero entries of its input. A skipped term is `w × 0` with a finite `w`, so the sums and the actions are the dense ones. Loading the default 256 → 128 file takes about 14 ms on Node and 60 ms on QuickJS, and the first call about 40 ms on Node (layer setup). Later calls are about 0.55 ms on Node, about 2 ms with `--jitless`, and 1.25 ms on QuickJS (`python3 -m tank.v8.budget`).

Parity gate, fail the process on a miss:

- JS `encodeObs` vs `encode_obs`, max abs ≤ 1e-9
- JS `forwardNet` vs a float64 PyTorch forward, max abs ≤ 1e-5, including the loadout head

## What a 4060 run costs

The 348 → 256 → 128 policy is small next to the tick loop. Rollout forwards are batch 1 per decision; there is no cross-net policy batch. Each decision makes one device-to-host copy. CUDA mainly speeds the PPO update.

Measured on the review sandbox (4 CPU cores, no GPU, torch 2.14.1+cpu), one 1200-tick training round including PPO takes about 2 s (1.8 to 2.0 s over three v8.4 rounds), and one full held check takes about 12 s. This cut plays 10050 rounds and 500 held checks, about 7 hours of that CPU time, assuming matches keep their untrained length. The three matches, and the Node processes for the four teachers, stay on CPU.

A full run is 50 curriculum rounds plus 10000 rounds, each 1200 ticks × 3 matches, and it always runs all of them. A held check every 20 full rounds plays `--eval-rounds` greedy partitions (3 in the full setting) and 3 scripted tables. A greedy partition simulates 3 matches. A scripted table simulates only its own match. The PR #40 CUDA run measured 2592 s for 105 rounds with a check every 5 rounds (24.7 s a round, checks included). This cut checks every 20 rounds, so that blend does not transfer. Read `round 1/10000 end`. If that CUDA round is well above 5 s, `bash tank/v8/run.sh --full --device cpu` is likely faster on that box. Smoke is still 2 rounds × 100 ticks, one greedy round, and one scripted table, and with the default `eval_every` of 20 it does not run a periodic check.

On this CPU sandbox (no CUDA, torch 2.14) the v8.4 2×100 smoke on the 348 → 256 → 128 trunk took 0.36 s and 0.40 s for the two training rounds. Feature parity was 0. Forward parity was 2.5e-16. The best smoke net was `net_05` (pierce). Its parameter hash is `fdd0a8c9c0d8a7c22735a75d3311669de82f42bc09536dff481a43c7db939485`. The exported `best.js` hashed to `bfc3c09651b2a9546515ef83f51c6dcbdad8957caaf4ef41e6840c7247669512` and was 1,527,971 bytes (1.457 MiB). `python3 -m tank.v8.budget --module` on it gives 1.26 ms a call on QuickJS, 2.62 s of the 10 s seat budget, and 3.93 s with load. Those digests are that smoke, not a 1200-tick run. A 1200-tick round is about twelve times the tick count before the frozen bots' pathfinding is counted, so a full round is seconds of CPU simulation, and one held check is many such rounds. The 4060 runs that same tick loop on CPU and moves the MLP and the PPO update onto CUDA. The network is 256 → 128 on a 348-vector, so the GPU share is still the small part of the wall clock.

## Assumptions still open

Tagged `ASSUME` in `tank/v8/constants.py`. They are implemented and tested, and they are not an AD lock:

- Cloak, boost, and pierce last 30 ticks, the same family as the measured shield
- Bomb cooldown is 40; fuse starts at 20 (the place-tick observation in the v3 trace read 19 after the end-of-tick decrement)
- An ammo crate fills the rack to 4. The traces did not separate a crate from the +1 reload tick
- Platform shells (v8.4 default) are checked against both 2026-10-16 TEST replays, not assumed: 1701 shell steps, 216 blocks, and 99 terrain events with no mismatch (`python3 -m tank.v8.replay_check`, `docs/tank/v8/TRAINING.md`). The open case is a pierce shell squeezed between two brick or mound sides, which no replay has; the simulator treats it as a normal shell, which stops there and takes 1 off each side
- v8.2 shells (`--shell-rules v8.2`): pierce shells damage brick and mound and keep going, including a point-blank shot and including through tanks, and steel stops them; brick and mounds reverse a shell, at most 2 bounces; own shells do not hit the owner; shells expire after 24 cells. The replays contradict each of these, so they are kept only to reproduce v8.3
- Spawn guard is damage immunity
- Own bombs hit the owner
- One star per wave in the full league. The 20-round curriculum fills all five sites
- The local arena generator is symmetric and seeded, and it is not the official Arena RNG

## PA checklist

- Sim, train, export, and `tank/v8/train_v8.ipynb`
- Feature and action schema above, plus the `act(o)` / `onIdle(me, rivals, game)` contract and the raw observation fields
- Loadouts: shield, boost, pierce, cloak
- Default reward (dense, taken-out, tie-shared place, idle, star denied), the PR #39 `locked` reward, and the two place-only ablations
- League: 8 nets (4 locked, 4 free) + edge and hunter teachers + frozen v5/v6
- Data manifest with JSONL hashes: `docs/tank/v8/data_manifest.json`
- Seed `20261015`
- Weights hash procedure above; the run writes the digests
- Holdout parity and league eval against v5 and v6, printed in `summary.json`
- Per-round leaderboard with kills, stars, lives, and deaths on each seat, plus an own-bomb suicide tally (`FLAG` if a death has no killer and no suicide). A match ends at the tick cap or when fewer than two seats still have lives. v8.2 budget: 50 star-curriculum rounds, then 10000 full rounds, no early stop, held league every 20 full rounds, each net's own top 3, `tip.json` for `best.js`, width 256, learning rate `1e-3` to `1e-4`, entropy anneal (`docs/tank/v8/TRAINING.md`)
- Arena 21×21, tiles `. g w s b m`, the five star sites, the four spawns, 4-fold symmetry, and the 348-float encoder (`docs/tank/v8/TRAINING.md`)
- AGX drop-in: `tank/v8/exports/best.js` and `net_00.js` … `net_07.js`, weights inline, legal commands only
- v8.4: platform shell rules checked against the TEST replays, the fire guard in Python and JS, the wasted-shot term, the 348 → 256 → 128 trunk with the zero-skipping JS forward pass, and `python3 -m tank.v8.budget` against the seat CPU, init, per-call, and source limits on the recorded platform calls (`docs/tank/v8/TRAINING.md`)
