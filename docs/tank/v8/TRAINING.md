# Tank v8.4 training

This is how `python3 -m tank.v8.train` and `bash tank/v8/run.sh` train the v8.4 cut. v8.4 is stacked on v8.3 (`cursor/tank-v8-3-rank-reward-402d`, `6b14f13`). It keeps the v8.3 rank reward and fixes the three things Jacky saw on the live TEST tip (v8.2 `best.js`, `net_05` at r9640, hash `2e509701829d`). The evidence is the tip's two TEST matches of 2026-10-16, 10:25 and 10:30 HKT, whose job records, training exports, and replays are in `docs/tank/traces/` (see [the replay check](#the-replay-check-2026-10-16-test-matches)).

1. **Total execution budget exceeded.** rsi-tank-3.1 allows 10 CPU seconds per seat for the whole match (3.0 allowed 30). In both TEST matches the tip's seat was forfeited `budget_exhausted`: after 171 calls at tick 785, and after 142 calls at tick 663. Its forward pass costs 21.6 ms a call on QuickJS here, and the platform's runner (`rsi-quickjs-2`) charged about 3.2 times that. v8.4 makes the JS forward pass skip zero inputs and narrows the second layer. The trunk is 348 → 256 → 128: "256 channels" is fc1, the 256 units that read the 348 input features. That projects 2.6 s of the 10 s for a 600-call match, 3.9 s with the page's 1.5× load headroom, and at most 5.2 s with the headroom for any trained weights of that shape. See [v8.4 size cut](#v84-size-cut-and-the-seat-cpu-budget).
2. **Self-destruct off steel.** The replays confirm Jacky's reading on every shell of both matches. Shells reflect only when they fly diagonally into steel. A straight shell into steel stops. Brick and mounds never reflect: the shell takes 1 durability off the block and is gone. A shell that has bounced hits its owner. The v8.2 and v8.3 simulator had this backwards: brick and mounds reversed shells, steel killed them, and own shells passed through their owner. The nets were trained in a world where firing into steel is safe. v8.4 plays the platform rules, which now match the replays tick for tick. It also masks any shot that can bounce back onto the shooter, which would have stopped all 15 self-hits in the two matches. See [Shell rules](#shell-rules-platform-traces-and-the-simulator).
3. **Busy-nothing.** In the 10:25 match the tip fired 71 shells and hit no rival. 37 of them were straight into adjacent steel. The idle term is about contact and progress, so firing into walls next to a rival is never idle, and a shell cost nothing. v8.4 masks the steel duds and charges 0.05 per shell that touches no rival tank or shell. See [Bounce-safe firing](#bounce-safe-firing-the-v84-paradigm).

`--shell-rules v8.2 --fire-guard off --wasted-shot 0 --hidden 256` trains v8.3 exactly. The rest of this page from [What v8.3 changes](#what-v83-changes-and-why) on is the v8.3 guide, updated where v8.4 changes a default.

v8.3 is stacked on the v8.2 warm-50 revise (`952d907`, PR #41) and changes the reward, not the network. Training defaults to `--reward rank`:

- every term is in official points;
- a death costs its life plus the farming time it forfeits, so being taken out early is expensive and a mid-match death is cheap;
- the place bonus is linear and zero-sum on the platform's standings;
- a 200-round bridge anneals the warm star curriculum into the full game, so round 51 is not a reward cliff.

In rank mode the simulator plays the platform's star, pickup, and standings rules. The console and the log print every seat's reward by term on every round. The Gaussian init, the export, the parity gate, and the 4 MiB source cap are unchanged. `--reward default --hidden 256` is the v8.2 reward on the v8.2 simulator, bit for bit, so the run Jacky started on `952d907` can still be reproduced. Without `--hidden 256` it trains the v8.2 game on the v8.4 trunk. `tank/runscript.js` is not touched, and nothing here is tipped.

## Start the run

From the repo root on the 4060 box:

```bash
bash tank/v8/run.sh --full
```

That plays 50 star-curriculum rounds and then exactly 10000 rounds of 1200 ticks on the 348 → 256 → 128 trunk, on the platform shell rules with the fire guard on and the wasted-shot charge at 0.05. The first 200 of the 10000 are the [warm-to-full bridge](#warm-to-full-the-bridge). There is no early stop. Held checks run every 20 full rounds. Each net keeps its own best 3 weight files. `best.js` is the single best of those files.

The second log line must read `tank v8.4 … reward=rank shell_rules=platform fire_guard=on wasted_shot=0.05 … hidden=256,128 features=348`. v8.4 weights do not load into a v8.3 run, or the reverse (fc2 differs), so this is a fresh start, not a resume. `run.sh` installs `tank/v8/requirements.txt`, which now pins `quickjs==1.19.4` for the budget check. Before shipping a file, check it against the seat budget:

```bash
python3 -m tank.v8.budget --module tank/v8/exports/best.js
```

It must print `ok` and exit 0. A CPU smoke export of this trunk (`python3 -m tank.v8.train --device cpu`) prints `platform 2.63 s, seat 3.94 s of 10 … ok`.

To train v8.3 exactly on this branch:

```bash
bash tank/v8/run.sh --full --shell-rules v8.2 --fire-guard off --wasted-shot 0 --hidden 256
```

Checked against `6b14f13` (seed 20261015, `--star-warmup 2 --rounds 2 --eval-every 0 --device cpu`, `OMP_NUM_THREADS=1`), and again on this branch's head after the trunk change: those flags give the v8.3 rank run's eight weight hashes (net 0 `607e005308ad25ce`), and `--reward default --hidden 256` gives the v8.2-reward run's eight (net 0 `c12b70b8dff6f94e`). The logs match line for line once the new shot and wasted columns are dropped. `--hidden 256` is the square v8.3 trunk, 348 → 256 → 256.

Pass `--full` every time. Without it, `run.sh` only runs the long loop when `torch.cuda.is_available()` is true, so a CPU-only torch wheel silently turns the slot into a 2-round smoke. Smoke skips the curriculum.

Time budget: the PR #40 CUDA run trained for 2592 s over 105 rounds with a held check every 5 rounds, about 24.7 s a round. This cut checks every 20 rounds instead, and it plays 10050 rounds (50 + 10000). On the review sandbox a 1200-tick v8.4 round is about 2 s (1.8 to 2.0 s over three rounds) and a held check about 12 s, which is about 7 hours for the whole cut (10050 rounds plus 500 checks). If `round 1/10000 end` on CUDA is well above 5 s, `bash tank/v8/run.sh --full --device cpu` is likely the faster run on that box. Rollouts are batch-1 forwards, so the GPU mostly helps the PPO update.

There is no resume. If the process dies, the per-net top files and `checkpoints/last` still hold weights, but a restart begins again at the curriculum.

## What v8.4 changes, and why

| Piece | v8.3 | v8.4 | Why |
| --- | --- | --- | --- |
| Shells (`--shell-rules`) | `v8.2`: brick and mounds reverse a shell (up to 2 times), steel kills every shell, own shells pass through their owner, pierce lasts 30 ticks at 1 damage and passes through tanks, shells fly 24 cells | `platform`: diagonals bounce off steel (at most 2 times), straight shells stop on steel, brick and mounds absorb, a bounced shell hits its owner, pierce is the next shell only, at 2 damage, and destroys the one block it breaks through, no range limit | The rules page, 157 platform matches, and both TEST replays, which `replay_check.py` matches on every shell tick. v8.3 nets never saw a steel bounce or a self-hit. |
| Fire mask (`--fire-guard`) | ammo and cooldown | also illegal: a steel dud, or a shot whose path bounces back to the shooter | The bounce is a deterministic function of the map, so a mask removes the self-hit without the net having to learn it from rare penalties. |
| Wasted shot (`--wasted-shot`) | none | −0.05 per shell that ends without touching a rival tank or shell | Fire into walls was free, and the idle test cannot see it. |
| Trunk (`--hidden`) | 348 → 256 → 256, 161,047 parameters | 348 → 256 → 128, 125,207 | "256 channels" stays: fc1 keeps 256 units on the 348 features. fc2 halves, so the worst case for trained weights fits the 10 s with the 1.5× headroom. |
| JS forward | dense multiply-adds, with a `finiteNum` call on every weight and input in the loop | typed arrays checked once at load, zero inputs skipped, shortest float32 text | 21.6 → 1.09 ms per `act` on QuickJS for the tip's own weights, with the same 313 recorded platform actions. |
| Rank reward | | unchanged | None of the three reports points at a rank term. |

`train.py` prints `tank v8.4` and the three new settings on its second line. `summary.json` records `cut: v8.4`, `shell_rules`, `fire_guard`, and `wasted_shot`. Seat rows, `round.md`, and `reward-terms` add `shots`, `wasted_shots`, and `self_hits`.

## Shell rules: platform, traces, and the simulator

### Sources

- **Rules page.** agx.cool/docs/tank is rendered on the client. Its text is the `rules_markdown` record for `rsi-tank-3.1` in the site bundle `https://agx.cool/assets/index-Bwz3KOrf.js`, record sha256 `184cc0bfa73ce9c3aae310880385b4617f5d675fcadc72ec75d090524a3b5340`. The same bundle carries an `rsi-tank-3.0` record (`3ccfe8a1cac66fc9a950c1ba4d18f0b62bbe76d39490ca348fb0233fce2fcf2d`). Its shell text is identical. Only the compute budget differs (see [the size cut](#v84-size-cut-and-the-seat-cpu-budget)).
- **Platform JS.** The bundle has the kit, the rules text, and the tank replay viewer (`assets/CnVgEk9g.js`), which reads a `bounces` count and a `kind` for every shell in a replay frame. So the engine keeps a bounce count and a shell kind per shell. The flight code itself is not in the bundle; it runs on the server.
- **Traces.** 157 platform matches on branch `cursor/overnight-2026-10-15-traces-5911` (`58f5003`), `docs/tank/traces/2026-10-15_overnight_*_training.jsonl`. Shell rows there are `[x, y, dir, owner]` with no bounce count, so a bounce is read from where a shell is, and which way it heads, in the next observation.
- **Replays.** The tip's two TEST matches of 2026-10-16 (jobs `58ceb87b`, 10:25 HKT, our seat 0; `ee749840`, 10:30 HKT, our seat 3), read from the platform's job API (`/jobs/{id}`, `/jobs/{id}/training.jsonl`, `/jobs/{id}/replay.json`), are in `docs/tank/traces/2026-10-16_test_v2_2e509701829d_*`. The replays (`agent-tournament.replay.v2`) are the authority state of every tick: each shell's cell, heading, kind, and **bounce count**, the full map, and events for each shot, ricochet, block (with the tile, or `bounce_limit`), hit, clash, and terrain damage. That settles what the observations could only infer. See [the replay check](#the-replay-check-2026-10-16-test-matches).

The page, verbatim:

> `s` steel (indestructible; diagonal shells bounce off it), `b` brick (2 durability), `m` earth mound (1 durability), `g` grass (concealment), `w` water (blocks tanks, not shells).
>
> Shells travel 1 cell per tick (√2 cells diagonally) and deal 1 damage (2 for piercing shells).
>
> A shell that hits brick or an earth mound deals 1 durability damage and disappears; a piercing shell can break through one block and keep flying. Diagonal shells bounce off steel (at most 2 times); straight shots are stopped by steel. Two shells from different owners that collide cancel each other.
>
> Pierce (pierce): within 60 ticks, your next shell deals 2 damage and can break through (110).

### The answers

| Question | Answer | Source |
| --- | --- | --- |
| Which tiles reflect a shell? | Steel `s` only (black on the board), and the map edge, which is a steel ring. Only diagonal shells reflect. All 92 replay ricochets are diagonal with steel among the three cells ahead; none is off brick or mound alone. | DOCS, TRACE, REPLAY |
| Which absorb or break? | Brick `b` (2 durability) and mound `m` (1), the sand-colored breakables. The shell takes 1 durability and is gone. It never reflects: all 94 replay shells that met brick or mound stopped there, and every one of the 92 normal-shell blocks lost exactly 1 durability. Water and grass do not stop shells. | DOCS, TRACE, REPLAY |
| Does the angle matter? | There are only 8 headings, so the only angles are straight and diagonal. A straight shell into steel stops (102 of 102 in the replays). A diagonal one bounces, and where it goes depends on which of the three cells ahead are solid (next table). | DOCS, TRACE, REPLAY |
| Can an own shell hit its owner after a bounce? | Yes, and only after a bounce. The replays have 15 self-hits: 10 by a shell that had bounced on an earlier tick and 5 point-blank, a diagonal that reversed off adjacent steel on its fire tick. No unbounced own shell ever hit its owner. Clashes are only between shells of different owners. | TRACE, REPLAY |
| Pierce against normal? | Pierce is the next shell after the skill, within 60 ticks. It deals 2 damage to a tank and stops there. It bounces off steel like a normal diagonal and stops on steel straight on. Its one break-through destroys the block, a full brick included, and the next brick or mound stops it and takes 1. | DOCS, REPLAY (3 break-throughs, 1 ricochet, 1 hit) |
| Is there a range limit? | No. Replay shells flew 25 to 32 cells before steel or the bounce cap stopped them. A third steel contact is blocked as `bounce_limit` (20 times). | REPLAY |

### Diagonal geometry, from the traces

A shell at cell `(x, y)` heading `(dx, dy)`. `A` is the diagonal cell ahead. `X = (x + dx, y)` and `Y = (x, y + dy)` are the two side cells. "Solid" is `s`, `b`, or `m`. Counts are traced shell steps whose next observation shows the outcome. A shell that is simply not seen again (out of view, into a tank, or stopped) is not counted as either outcome. That happens to about a third of shells in plain straight flight too (547 of 1603 diagonal steps), so it is visibility, not a rule.

| A | X, Y | Outcome | Traced |
| --- | --- | --- | --- |
| any (straight shell, next cell steel) | | stops | 306 of 306 |
| any (straight shell, next cell brick or mound) | | absorbed, the tile takes 1 | 27 brick, 19 mound |
| brick or mound | any | absorbed on A | 25 of 25, none reflected |
| steel | both open (a convex corner) | reverses, stays in its cell this tick | 52 |
| steel | X solid, Y open (a wall along x) | `dx` mirrors, the shell moves to Y | 37 with X steel, 3 with X brick or mound |
| steel | Y solid, X open | `dy` mirrors, the shell moves to X | 35 with Y steel, 4 with Y brick or mound |
| steel or open | both solid, steel among A, X, Y | reverses in place | 32 |
| open | at most one solid | flies on to A, no deflection | 267 of 268 |
| open | both brick or mound | gone, and each side loses 1 durability | 1, and 2 in the replays |

`tank/v8/ricochet.py` is that table. Replayed over every traced bounce, it finds the shell where it predicts on 28 of 32 single bounces of shells tracked from their fire tick, and on 189 of 291 (65%) of shells first seen mid-flight. 65% is the plain-flight visibility rate (66%), so the misses are shells out of view. The traces never show a third bounce. The replays do: a shell's third steel contact is blocked as `bounce_limit`, 20 times, so the cap is 2.

### The replay check: 2026-10-16 TEST matches

`python3 -m tank.v8.replay_check docs/tank/traces/*_replay.json` steps every shell of a replay through `ricochet.step` on the replay's own map (updated as blocks break), with the simulator's pierce break-through and block damage, and compares the result with the platform's next tick: the shell's cell, heading, and bounce count, or the event that ended it. It exits 1 on any mismatch. `PlatformReplayTests` pins the counts below.

| | 10:25 HKT (`58ceb87b`) | 10:30 HKT (`ee749840`) | Total |
| --- | ---: | ---: | ---: |
| shell steps matched (cell, heading, bounces) | 948 | 753 | 1701 |
| blocks matched (tile, or `bounce_limit`) | 132 | 84 | 216 |
| ricochets, all diagonal, all with steel among A, X, Y | 48 | 44 | 92 |
| straight shells stopped by steel | 72 | 30 | 102 |
| shells absorbed by brick or mound | 46 | 48 | 94 |
| third steel contact, blocked as `bounce_limit` | 14 | 6 | 20 |
| terrain events predicted (tile and durability) | 47 of 47 | 52 of 52 | 99 of 99 |
| hits, all in the shell's cell | 42 | 40 | 82 |
| self-hits, all by a shell that bounced | 7 | 8 | 15 |
| mismatches | 0 | 0 | 0 |

What that settles:

- **Steel reflects, sand does not.** No shell ever reflected off brick or mound, whatever the angle. A straight shell into steel stops; it never reflects. A diagonal into steel reflects as the geometry table says, on all 92.
- **Breakables lose 1 per shell.** Each of the 92 shells that stopped on a brick or mound took exactly 1 durability off it: a brick goes 2 → 1 → gone, a mound 1 → gone. A diagonal squeezed between two breakable side cells is gone too, and both sides lose 1 (`58ceb87b` t463 and `ee749840` t6; `ricochet.squeeze_sides`). A brick or mound next to steel is never damaged by a shell that bounces off that steel (15 ricochets and 7 `bounce_limit` stops had one there).
- **Own shells.** 10 self-hits came from a shell that had bounced on an earlier tick. The other 5 were point-blank: a diagonal fired into adjacent steel reverses inside the shooter's cell on its fire tick (`ee749840` seat 3 at t410, t504, t514, t555, t563). No shell that had not bounced hit its owner. All 43 clash events were between shells of different owners.
- **Pierce.** 5 pierce shells, all in `ee749840`. One hit a tank for 2 damage and was gone. Two stopped straight on against steel, and one bounced off steel. There were 3 break-throughs (1 full brick, 2 mounds): the block is destroyed, a full brick included, and the shell flies on into that cell. After it, a pierce shell is a normal shell: the next brick stopped it and took 1, both times.
- **Range.** None. 4 shells flew 25 to 32 cells, past the old 24-cell `SHELL_RANGE`. Every shell ended on a block, a hit, a clash, or the bounce cap.

The job records also name the runner, `rsi-quickjs-2`, and the forfeits: our seat `budget_exhausted` at tick 785 (171 calls) and tick 663 (142 calls). See [the size cut](#v84-size-cut-and-the-seat-cpu-budget).

### Self-hits on the platform

All 26 self-hits are 1 damage. Six are the geometry above with no other own shell in flight:

- point-blank, a diagonal shot with steel on A, which reverses inside the shooter's cell on the fire tick: `852a100d` t778, `dfd0a00e` t228, `c8de4d9a` t241;
- steel two cells out, which reverses one cell away and comes back: `3e8cea45` t987, `b4873e9a` t79, `dfd0a00e` t206.

`1b24b71b` t262 is the same point-blank shot, with an older own shell also in flight. The other 19 had an own shell in flight when the hit came. That fits a bounced return, but the traces carry no bounce count to confirm each one.

### A shell fired mid-move

The platform calls `act` while a tank is moving (16,163 of 29,407 traced decisions), and `me.cell` is then the destination. A shell fired mid-move leaves the cell that holds the hull's center: the cell being left until the hull is halfway (401 of 416 traced fires), the destination after that (10 of 11). The fire guard therefore traces from `floor(me.x, me.y)`, not `me.cell`. The simulator never decides mid-move, so in training the two are the same cell.

### What the v8.2 simulator got wrong, and what v8.4 changes

`Match(shell_rules="platform")` (the default for `--reward rank`) fixes these. `shell_rules="v8.2"` keeps the old code path, bit for bit.

| v8.2 behavior | Where | Platform, as v8.4 plays it |
| --- | --- | --- |
| Brick and mounds reverse a shell, up to 2 times | `sim.py` `_shell_terrain` | absorbed, the tile takes 1 (`_advance_platform`) |
| Steel kills every shell | `_shell_terrain` | a diagonal bounces per the table (`ricochet.step`); a straight shell stops |
| A diagonal squeeze between two solid sides kills the shell | `_advance_shell` | reverses when steel is among A, X, Y; gone between two breakables, and both lose 1 (`ricochet.squeeze_sides`) |
| Own shells pass through their owner | `_resolve_shell` | a shell that has bounced hits its owner; the death is noted `own_shell` and counts as a suicide |
| Two own shells in one cell cancel | `_clash` | only shells of different owners cancel |
| The shell spawns on the adjacent cell, and a solid adjacent cell spawns nothing | `_fire` | the shell starts in the shooter's cell and runs one step on the fire tick, so a diagonal into an adjacent steel corner reverses into the shooter (`_fire_platform`) |
| Pierce lasts 30 ticks, 1 damage, through any number of tanks | `_fire`, `_resolve_shell` | the next shell only, 2 damage (`PIERCE_DAMAGE`), stops on the first tank; it breaks through one brick or mound and destroys it, a full brick included (`_advance_platform`) |
| A shell flies at most 24 cells (`SHELL_RANGE`) | `_move_shells` | no range under platform shells; a shell ends on a block, a hit, a clash, or the bounce cap |

The last two rows and the squeeze damage were found by the replay check, after the first v8.4 commit had pierce damage a full brick by only 1 and kept the 24-cell range. `ShellRuleTests` pins every row against the traced and replayed geometry, plus self-hits, the clash rule, pierce, and the wasted-shot accounting.

### Still different from the platform

Not changed in v8.4. None of these changes how a shell flies.

- **Decision cadence.** `seats_to_act` (`sim.py`) asks a seat on any tick its queue is empty and it is not moving. The page says calls are at least 2 ticks apart, and 55% of traced platform decisions are mid-move. For the v8.2 tip in the two TEST matches it was 162 of 171 and 114 of 142 calls, mostly 5 ticks apart. The simulator has none, so the net never trains on `moving = 1` or a fractional position. That may be part of the busy-nothing behavior on the live tip (**UNVERIFIED**). It is the next simulator change to make.
- **Commands per tick.** `_execute` runs one queued command per tick, and none while sliding. The platform runs one hull and one turret command per tick, and turret commands run while moving.
- **Vision.** `can_see` has no range limit. The page says rivals are visible within 8 cells.
- **Bomb damage.** `BOMB_DAMAGE = 1` (`constants.py`, tagged TRACE from an older trace). The page says 2, including to yourself. Which one is live is **UNVERIFIED**.
- **Repair.** The page lists a repair loadout. `LOADOUTS` (LOCK) does not.
- **Event tuples.** The simulator writes `["hit_taken", damage, attacker]`, and the platform writes `["hit_taken", attacker, damage]` (likewise `hit_dealt`). The features read only the event type, so the net is not affected.
- **Head-on shells.** Two shells that swap cells in one tick never share a cell at the end of the tick, so `_clash` does not cancel them. What the platform does is **UNVERIFIED**.
- Skill durations and cooldowns, simultaneous kills, and damage dealt, as in [Known simulator deviations](#known-simulator-deviations).

**Settled by the replays** (were UNVERIFIED): pierce bounces off steel; pierce stops on the first tank; a squeeze between two breakable sides damages both; the bounce cap is 2; there is no shell range; the runner is QuickJS (`rsi-quickjs-2`).

**UNVERIFIED, all in one place:** a pierce shell in a squeeze between two breakables (the simulator treats it as a normal shell; no replay case); bomb damage 1 or 2; head-on swaps; the decision cadence's effect on busy-nothing. The two replays are one tip on two maps, so a rule that never came up in them stays as the page and the 157 traces have it.

## Bounce-safe firing: the v8.4 paradigm

v8.4 keeps the v8.3 rank reward as it is and changes three things around it.

### 1. Train on the platform's shells

`--shell-rules platform` is the default under `--reward rank`. Without it the net cannot learn anything about steel, because in the v8.2 simulator a shell into steel just vanishes. With it, a self-hit costs what it costs on the platform: hull hp (`hp_lost`), and a life and the forfeit when it kills (`taken_out`).

### 2. Mask the shots that come back: `--fire-guard`

A self-hit is a deterministic function of the map, the shooter's cell, and the aim. So it is masked, not left to the reward. Fire is illegal when either:

- **a dud:** steel stops the shell on its first cell (straight into adjacent steel); or
- **a bounce-back:** on the current map, after at least one bounce, the shell's path enters the cell it leaves from, the tank's cell, or the cell this decision's move heads to.

The path is `ricochet.trace` over `GUARD_STEPS` (63) cells, three crossings of the map, since a platform shell has no range and ends by its third steel contact at the latest. It applies the 2-bounce cap on static terrain, and a pierce shot (`me.pierce`) breaks through the first brick or mound as on the platform. It ignores tanks and other shells, so it is conservative: it also blocks a shot that would hit a rival before it came back.

The guard depends on the move and the aim. The trainer draws the heads in the order move, aim, fire, util. After move and aim are drawn, `guarded_fire(obs, move, aim)` replaces the fire mask. The fire logits do not see move and aim, only the legal set does. The transition stores the mask that was applied, so the PPO log-prob is exact: `FireGuardTests` recomputes every stored transition's log-prob from the stored masks.

The exported `best.js` carries `const FIRE_GUARD = true;` and runs the same guard in JS (`shellStep`, `fireHazard`, `guardedFire` in `js_policy.js`). The guard runs after the greedy move and aim, and again in `commandsFromHeads`. The JS guard is checked against Python on 40 random maps, every move and aim, and moving tanks. Frozen v5, v6, and the teachers are not masked.

Effect, on untrained 348 → 256 → 128 nets (the same 8 rounds and seeds each way, 64 net seats, 600-tick matches, platform shells):

| | Shots per seat | Wasted per seat | Self-hits per seat | Own-shell or own-bomb deaths per seat |
| --- | ---: | ---: | ---: | ---: |
| guard off | 36.7 | 33.3 | 1.00 | 1.17 |
| guard on | 35.5 | 31.7 | 0.06 | 0.80 |

The guard removes 94% of self-hits and costs about one shot per match. What is left is a tank that later walks into its own returning shell. The remaining suicides are own bombs, as in v8.3.

On the replays, `replay_check` runs the guard on every shot each seat fired, on the map of its fire tick. It would have masked all 15 self-hits, by any seat. For the v8.2 tip it would have masked 43 of 71 shots in the 10:25 match and 15 of 61 in the 10:30 match. The cost is the conservative part: 12 of the other seats' 65 rival hits came from shots the guard would have masked, since it ignores tanks in the path. That is the price of a mask that needs no tank prediction. A net trained under it learns to take the shots that stay legal.

### 3. Charge the wasted shell: `--wasted-shot`

Each shell that ends without touching a rival tank (a hit, shield absorbs included) or cancelling a rival shell costs `--wasted-shot` (0.05 under rank, 0 otherwise). The charge is paid at the window close, as the `wasted` term. That includes duds, shells absorbed by walls, shells that fly out their range, and own-shell self-hits.

This is the busy-nothing fix. The tip's two TEST matches show it (`replay_check`, per shell, until the seat ran out of budget):

| Match | Shots | On a rival | Straight into adjacent steel (dud) | Other steel | Brick or mound | `bounce_limit` | Own hull |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 10:25, seat 0 | 71 | 0 | 37 | 21 | 7 | 3 | 3 |
| 10:30, seat 3 | 61 | 2 | 0 | 26 | 19 | 5 | 8 |

One more 10:30 shell ended in a clash. The other seats in the same matches put 7 to 14 shells each on a rival. The idle test (`window_idle`) asks whether a seat came within 3 cells of a star or a rival and whether it made progress. It does not look at shells at all. A seat that fires into walls next to a rival is engaged, so it is never idle. Under v8.3 a shell into a wall cost nothing. 0.05 is a fortieth of a star. An untrained net wastes about 32 shells in a 600-tick match (−1.6). A net that fires only with a line on a rival wastes a few. A shot that lands pays +3 for a kill or saves the rival's hp, so the charge cannot outweigh a real chance to hit.

"Moving into walls" is already masked. The move head's N, E, S, and W are legal only onto an open cell (not steel, brick, mound, water, a rival, or a bomb), in both `masks` and the JS `legalMasks`. The JS caches `map`, because the platform sends it only on the first call and after terrain changes. So a v8.x net cannot command a `go` into a wall, and it cannot turn toward one without moving, because each move direction is a turn plus a `go`. The TEST traces agree: every one of the tip's `go` commands moved it (163 of 163 and 114 of 114). What looks like moving into walls is the tank shuttling beside them. In the 10:25 match 119 of its 162 consecutive moves reversed the previous one, and it covered 20 cells in 780 ticks, mostly `(1, 8)` and `(1, 9)` against the west steel wall. In the 10:30 match it was 101 of 115 moves, over 7 cells. 95% and 80% of its calls came mid-move. The likely cause is the cadence gap above: the net never trained on a mid-move call, and on the platform it re-decides every 5 ticks while moving, with `me.cell` already the destination. That is **UNVERIFIED** as the cause. v8.4 does not change the cadence; the fire guard and the wasted-shot charge address the firing half.

### Rank reward: kept

The rank terms, the bridge, ρ, the value scale, and the place table are unchanged. The two new costs are inside it: a self-hit is `hp_lost` and `taken_out` in official points, and `wasted` is a small explicit term on its own line. `--wasted-shot 0 --fire-guard off` leaves only the shell rules changed.

## v8.4 size cut and the seat CPU budget

### What the platform allows

From the same rules record:

> Each strategy source 4MiB, initialization 2 seconds, each callback 200ms, JS heap 128MiB … cumulative CPU per seat 10 seconds … CPU time under load on a shared machine may be about 1.5 times its idle-machine value; strategies should leave ample headroom.

`act` is called at least 2 ticks apart over 1200 ticks, so a seat gets at most 600 calls (`MAX_ACTS`). In the two TEST matches the seats were called 141 to 479 times, so 600 is a ceiling. The `rsi-tank-3.0` record allowed **30** CPU seconds per seat. rsi-tank-3.1 allows 10.

The TEST job records show the overrun. Both name the runner `rsi-quickjs-2`, and both forfeit the tip's seat for `budget_exhausted` (category `timeout_budget`): at tick 785 after 171 calls (`58ceb87b`), and at tick 663 after 142 calls (`ee749840`). The seat was charged 10 s for init and those calls, about 58 and 70 ms a call. Every later call is a fault, and the seat waits out the match.

### Calibration: the platform against this machine

`budget.py --calibrate` runs a module on QuickJS (the `quickjs` 1.19.4 pip package) over exactly the calls it answered in a trace, and divides the platform's 10 s by that. It refuses a file whose sha256 is not the trace's `source_hash`, and a trace whose seat did not run out of budget. The tip is on the v8.2 hold branch:

```bash
git show origin/cursor/tank-v8-2-best-tip-hold-6e1a:tank/runscript.js > /tmp/tip.js   # sha256 2e509701829d…
python3 -m tank.v8.budget --calibrate /tmp/tip.js
```

```text
58ceb87b (2e509701829d): 171 calls to tick 785, init 85 ms, act 21.55 ms, 3.77 s here, 58.5 ms/call there: x2.65
ee749840 (2e509701829d): 142 calls to tick 663, init 87 ms, act 21.62 ms, 3.16 s here, 70.4 ms/call there: x3.17
PLATFORM_QUICKJS_FACTOR is 3.2
```

So the platform charged 2.7 to 3.2 times this machine's QuickJS for the same file and the same inputs. The seat ran out during the next call, so each factor is slightly high, which is the safe side. `PLATFORM_QUICKJS_FACTOR` is 3.2, the larger one. The projection is

```text
seat CPU = (init + mean act × 600) × 3.2 × 1.5
```

on QuickJS, against 10 s. The 1.5 is the page's load headroom on top of the measured factor. Init (×4.8 against 2 s) and the slowest single call (×4.8 against 200 ms) are checked the same way. The factor is two matches of one file. **UNVERIFIED** beyond that: how much the runner's load moves it.

### What "256 channels" maps to: 348 → 256 → 128

The input is 348 features (`feature_dim()`). There is no 384 in the net. The only layer that reads the input is fc1, and its width is the number of channels: 256 units, each a weighted sum of all 348 features. v8.3 had fc1 and fc2 both 256. v8.4 keeps fc1 at 256 and halves fc2:

```text
348 features → fc1 256, ReLU → fc2 128, ReLU → move 5, aim 8, fire 2, util 3, loadout 4, value 1
```

Parameters are `h1·(348 + 1) + h2·(h1 + 1) + 23·(h2 + 1)`: 89,344 + 32,896 + 2,967 = **125,207**. v8.3 is 161,047 (89,344 + 65,792 + 5,911). `--hidden 256,128` is the default, `--hidden 256` is the v8.3 square trunk, and `--hidden H1,H2` is any other (`model.param_count` gives its size).

Why fc2 and not the input or fc1. On the platform's inputs the runtime skips zeros (next section). Then fc1's cost is 256 × the nonzero inputs, about 76 on average, and fc2's is its width × the active fc1 units. In the worst case every fc1 unit is on, and v8.3's fc2 (256 × 256) is the largest layer by far. Halving it takes the worst case from 91k to 55k multiply-adds a call. Cutting features would change what the net sees and the encoder parity, and would save little, since most of the 348 are zero on any call. Cutting fc1 would drop the 256 channels.

### Measured

`python3 -m tank.v8.budget` loads a module the way the platform does and times every `act` call, in CPU milliseconds, on the 313 calls the tip answered in the TEST traces (`--sim-obs N` uses simulator observations instead). It runs QuickJS, Node, and Node `--jitless`, projects on QuickJS as above, and exits 1 if any limit fails. Each trunk is timed twice. **Fresh** is the Gaussian init, about half the units on. **Saturated** sets biases that turn every fc1 and fc2 unit on for every call. Zero skipping makes that the most any trained weights of that shape can cost on these inputs. QuickJS, 313 recorded calls:

| Module | Params | Source | Init | Mean act | Slowest act | Platform, 600 calls (×3.2) | With load (×4.8) | Fits |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| tip `2e509701829d` as shipped (v8.2 runtime) | 161,047 | 3.327 MiB | 91 ms | 21.63 ms | 22.7 ms | 41.8 s | 62.7 s | no |
| tip weights, v8.4 runtime without zero skipping | 161,047 | 1.835 MiB | 79 ms | 5.10 ms | 21.6 ms | 10.0 s | 15.1 s | no |
| tip weights, v8.4 runtime | 161,047 | 1.835 MiB | 78 ms | 1.09 ms | 17.1 ms | 2.35 s | 3.52 s | yes |
| 256 → 256 fresh, without zero skipping | 161,047 | 1.864 MiB | 78 ms | 5.13 ms | 21.8 ms | 10.1 s | 15.2 s | no |
| 256 → 256 fresh | 161,047 | 1.865 MiB | 77 ms | 1.76 ms | 17.9 ms | 3.62 s | 5.43 s | yes |
| 256 → 256 saturated | 161,047 | 1.834 MiB | 77 ms | 2.70 ms | 18.9 ms | 5.42 s | **8.13 s** | yes, 19% spare |
| 256 → 128 fresh, without zero skipping | 125,207 | 1.454 MiB | 60 ms | 4.00 ms | 18.2 ms | 7.87 s | 11.8 s | no |
| **256 → 128 fresh (default)** | 125,207 | 1.454 MiB | 60 ms | 1.25 ms | 14.0 ms | **2.59 s** | **3.88 s** | yes |
| **256 → 128 saturated** | 125,207 | 1.439 MiB | 58 ms | 1.71 ms | 14.3 ms | 3.48 s | **5.21 s** | yes, 48% spare |
| 128 → 128 fresh | 64,151 | 0.753 MiB | 31 ms | 0.74 ms | 7.1 ms | 1.52 s | 2.28 s | yes |
| 128 → 128 saturated | 64,151 | 0.745 MiB | 31 ms | 0.99 ms | 7.5 ms | 1.99 s | 2.99 s | yes |

The slowest call is the first one, which builds the layers: 14 ms at 256 → 128, 68 ms with ×4.8, against 200 ms. Node on the default trunk is about 0.55 ms a call and `--jitless` about 2 ms (1.7 to 2.0 ms across runs). A CPU smoke `best.js` of the default trunk measures 1.457 MiB, 1.26 ms, 2.62 s, and 3.93 s with load.

The choice is 256 → 128. It keeps the 256 input channels. With load, fresh weights project 3.9 s of the 10 s, and any trained weights at most 5.2 s. Trained trunks are sparser than fresh ones: the tip turns on 41.7 of 256 fc1 units and 17.3 of 256 fc2 units a call, against about half for a fresh net. That is why its weights cost 1.09 ms where a fresh 256 → 256 costs 1.76 ms, so a trained 256 → 128 should land under its fresh 3.9 s. 256 → 256 also fits on this runtime, but its saturated bound is 8.1 s, with only 19% to spare. 128 → 128 has the most room (3.0 s worst), but it drops the input channels to 128.

### The runtime

The runtime is the main fix. Without zero skipping, no 256-wide trunk fits under load. The v8.2 and v8.3 forward called `finiteNum` on every weight and every input inside the multiply loop, on plain JS arrays parsed from long decimal text. The v8.4 runtime (`js_policy.js`) builds `Float64Array` layers once, on the first call, and checks shapes and finiteness there. Then `linear` collects the nonzero entries of its input once and multiplies only those columns. On the recorded calls the input has 76.3 of 348 nonzero on average, at most 102: one-hot tiles, empty slots, zeroed effects. After ReLU about half a fresh layer is zero, and more of a trained one. Only the sums are checked (`s - s !== 0` catches NaN and ±Infinity). Each skipped term is `w × 0 = 0` with a finite `w`, so the sums and the actions are the dense ones. The tip's weights, re-exported through this runtime, reproduce all 313 actions the platform recorded (171 and 142). Fresh and saturated nets pick identical actions with and without the skipping on every recorded call (`BudgetTests`). The weights are written as the shortest decimal that rounds back to the same float32 (`float32_decimal` in `export_js.py`), which nearly halves the file.

### Parity and init, unchanged in kind

- The parity gate is unchanged: JS `encodeObs` against `encode_obs` within 1e-9, and JS `forwardNet` against a float64 PyTorch forward within 1e-5, including the loadout head. `PARITY FAIL` still exits non-zero. The compact weights are exact: every printed value parses back to the same float32 (`RuntimeTests`). The fire guard has its own parity test. The tapered trunk passes the same gate, and its weights round-trip through `export_state` and `load_state`. `hidden` is stored as `[256, 128]`, or as one number for a square trunk, as v8.3 wrote it.
- A NaN or infinite weight still loads, and `act` returns `wait`. A layer whose shape does not match returns `wait`.
- The init is the same Gaussian rule: He normal in the trunk (`sqrt(2/348)` on fc1 and `sqrt(2/256)` on fc2), `N(0, 0.01²)` heads, zero biases. See [Weight initialization](#weight-initialization).

`python3 -m tank.v8.budget --module path/to/best.js` measures any export, including the live tip, and exits 1 if any limit fails.

## What v8.3 changes, and why

| Piece | v8.2 (`--reward default`) | v8.3 (`--reward rank`) | Why |
| --- | --- | --- | --- |
| Death | taken-out curve, −50 at `t = 0` down to 0 at `T` | `−(2 + ρ × ticks_out / 50)`: the life plus the farming forfeited | A mid-match death cost about 18 stars. On the platform, winners die as often as losers. |
| Being taken out | same curve as any other death | `ticks_out` is every tick left in the match | An early elimination forfeits every star the seat could still farm. This is the time element Jacky asked for. |
| Place | `+50 / 0 / −40 / −60` on (score, kills, stars, lives, deaths) | `+9 / +3 / −3 / −9` on the official standings, ties shared | One step is 3 stars, under the typical platform point gap. It is zero-sum. |
| Eliminated seat's discount | the place is shrunk by `γ^(T − t_elim)` | the clock stops at elimination | v8.2 made a bad place hurt less the earlier the seat was out. |
| Warm breadcrumb | paid per survived window, so each respawn paid the walk again | a potential; a dead seat counts at its spawn | A death refunded the walk. |
| Star denied | −0.25 per rival star | −0.25 / stars_per_wave per rival star | A 5-site warm wave charged 5× the full-phase cost. |
| Stars in the simulator | a wave every 50 ticks whether or not a star is live; up to 5 stacked, spawning under parked tanks; picked up while moving | one live star, on a free site only, picked up while stationary | Platform traces never show more than 1 live star. |
| Standings | score, kills, stars, lives, deaths | score, lives, alive hp, damage dealt, elimination tick | That is the platform's order. |
| Warm to full | one switch at round 51: star +8 → +2, wave 5 → 1, center off, bombs on, teachers mixed | a 200-round linear bridge | v8.2's mean net return fell from −20 to −123 at the switch, with 3.5 own-bomb suicides a match. |
| Forfeit rate ρ | none | 1.0 through warm and the bridge, then an EMA of the league's points per live window, clamped to [0.5, 2] | The price of time out of play follows what a live seat actually earns. |
| Critic value scale | return / 50 | return / 10 | Rank returns are about a fifth of v8.2's. At /50 the critic's explained variance stayed between −0.3 and −1.05 for 300 rounds. |
| Log | per-net means | every seat, every term, every round | So Jacky can read the reward a round actually paid. |

Each row is explained below. The evidence is the 157 platform matches in the overnight traces and a 300-round A/B of both rewards on this branch.

## Rules review: what decides the place

The rules below are from the platform's tank page (agx.cool/docs/tank, "Objectives and placing"):

- Score is `3 × kills + 2 × stars + 2 × remaining lives`. A seat starts at 6 (three lives).
- The center is checked every 50 ticks. A star spawns only if no star is on the field.
- A destroyed tank respawns at its spawn after 30 ticks and is invulnerable for 20. A seat with no lives left is eliminated.
- Movement is 3 ticks per cell (2 while boosting).
- The match ends when one seat is left or at tick 1200.
- Seats are ranked by score, then remaining lives, HP, total damage dealt, and elimination time. Complete ties share a place.

The platform data is on branch `cursor/overnight-2026-10-15-traces-5911` (commit `58f5003`):

- `docs/tank/OVERNIGHT_2026-10-15.md` is the summary.
- `docs/tank/traces/2026-10-15_overnight_jobs.jsonl` is the job list.
- `docs/tank/traces/2026-10-15_overnight_*_training.jsonl` holds the per-tick observations of 157 matches.

Across all 157 matches, live stars per observation were 0 on 19028 observations and 1 on 10379. The platform never had two live stars.

Our seat by final place, over all 157 matches:

| Place | Matches | Points | Stars | Kills | Lives left | Deaths |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 54 | 31.50 | 9.59 | 3.35 | 1.13 | 1.87 |
| 2 | 27 | 18.59 | 5.52 | 1.70 | 1.22 | 1.78 |
| 3 | 33 | 14.30 | 3.85 | 1.52 | 1.03 | 1.97 |
| 4 | 43 | 8.28 | 2.02 | 0.70 | 1.07 | 1.93 |

All four seats, in the 20 matches observed to tick 1190 or later:

| Place | Points | Lives left | Points from stars and kills |
| --- | ---: | ---: | ---: |
| 1 | 33.45 | 1.55 | 30.35 |
| 2 | 17.60 | 1.05 | 15.50 |
| 3 | 9.60 | 0.80 | 8.00 |
| 4 | 6.05 | 1.35 | 3.35 |

What that says:

1. **Stars and kills decide the place.** First place took 4.75× the stars and 4.8× the kills of fourth. Deaths are flat across places (1.78–1.97), and so are lives left (1.03–1.22). A life is worth 2 points, the same as a star, but places are not separated by lives.
2. **Place follows points.** In 20 of 20 full-view matches the place order is the points order. Only 3 had any point tie, so the tiebreaks rarely matter.
3. **A live seat earns points at a rate.** First place earns 30.35 / 24 = 1.26 points of stars and kills per 50-tick window. The mean seat earns 57.2 / 96 = 0.60.
4. **A seat out of play earns nothing.** A seat taken out at tick `t` gives up `(1200 − t) / 50` windows of that rate. This is Jacky's observation: a seat can lead the scoreboard when it is eliminated and still finish last, because the others keep farming.
5. **Adjacent places are 15.85, 8.0, and 3.55 points apart** (1st to 2nd, 2nd to 3rd, 3rd to 4th).

### How the v8.2 reward lines up with that

| v8.2 term | Value | Against the rank | Verdict |
| --- | --- | --- | --- |
| Dense star, kill | +2, +3 | Exactly the official points. | Aligned, but swamped (see scale below). |
| Dense hp_lost | −0.5 per hull hp | Not in the score. HP is the third tiebreak, and lost hp is the step before a death. | Small and harmless. Kept. |
| Taken-out | −50 at `t = 0`, −36.55 at `t = 600`, −22.75 at `t = 900`, 0 at `T` | A death officially costs 2 points plus the time out of play. A mid-match respawn is out for about 78 ticks (30 respawn + 16 cells × 3 ticks back to the center), about 1.6 windows. | **Conflicts.** A mid-match death costs 18 stars. The platform's winners die 1.87 times a match. The curve also makes a final death near `T` almost free (−0.10 at `T − 1`), though it still costs the life's 2 points. |
| Place | `+50 / 0 / −40 / −60`, tie-shared | One step is 20–50 points, 10–25 stars. The platform's gaps are 3.5–16 points. | **Conflicts.** Place outweighs the stars and kills that earn it. The tiebreak key is not the platform's. Deaths are counted twice: once in taken-out and again through the lives in the score. |
| Discount on an eliminated seat | the open transition decays `γ^(T − t)` to match end | An earlier elimination should hurt more. | **Inverted.** The place lands at weight 0.30 for a seat out at `t = 0`, 0.41 at `t = 300`, 0.55 at `t = 600`, and 0.74 at `t = 900`. |
| Idle | −0.5 per idle window, at most −12 | Right sign. | Too weak next to taken-out. Twenty-four idle windows cost less than one death, so idling beats any risk. |
| Star denied | −0.25 per rival star | Right sign in full rounds. | Warm waves fill 5 sites, so the same miss cost up to 5× as much per wave. |
| Warm star | +8 | Above the official +2 on purpose. | Fine for warm, but v8.2 drops it to +2 in one round. |
| Warm breadcrumb | +0.5 per cell toward `(10, 10)` in a survived window | It should pay the walk in once. | **Exploitable.** A death resets the mark, so after each respawn the same walk pays +8 again. Only taken-out stopped the loop. |

**Scale mismatch between warm and full.** Baseline run on `952d907` (seed 20261015, 50 warm + 60 full rounds, `python3 -m tank.v8.train --full --rounds 60 --reward default`):

- Warm rounds: the mean net return is +3.8 to +20 of dense and −20 in total. There were 538 kills and deaths and 0 suicides over 50 rounds.
- Full rounds 50–60: taken-out is −49.5 to −73.6, place −26 to −37.5, dense −0.9 to −2.3, and the total −85 to −118. There are 1–3 own-bomb suicides per match.
- The A/B below shows the same switch. The mean net return goes from −20.4 on warm rounds to −122.8 on full rounds 1–100. Own-bomb suicides go from 0 to 3.5 a match on full rounds 1–25.
- The critic is fit on warm returns. At round 51 it suddenly sees returns 6× larger and of a different composition, so its advantages there are mostly error.

**Advantage normalisation.** Each net's advantages are normalized over its one match per round. That makes the reward's absolute scale irrelevant, but its composition is what the policy follows. Under v8.2, a match's return varies mostly with the death count and the place, which spread by tens of points. A star (+2) is a few percent of that spread. After normalisation, a star's advantage is noise, and what is left is "do not die". The cheapest way not to die is not to move. That is the passive, non-farming net seen at round 100. Bombs make it worse. They were masked for 50 rounds, so at round 51 a near-uniform util head bombs itself, each suicide costs about −40, and the gradient learns to do nothing.

**Hacks checked:**

- **Star farming against kills.** Both rewards pay +2 a star and +3 a kill, the official values, and a kill also costs the victim. There is no exploit. The ratio is the game's.
- **Idling.** Under v8.2 this is the dominant strategy, for the reason above. Under rank, 24 idle windows (−12) cost more than two mid-match deaths (−7.12). A seat that farms at even the mean platform rate (0.6 a window, 14 points a match) beats a seat that hides.
- **Suicide and bomb.** v8.2 made a late final death almost free (−4.6 at `t = 1150`). Rank makes a suicide cost its life (2) plus the respawn trip or the rest of the match. A late bomb that takes a rival with it pays +3 − 2 − ε, the same as the official points.
- **Breadcrumb.** Fixed with a potential (below).
- **Place parking.** A four-way tie of idle seats at 6 shares `+9 + 3 − 3 − 9 = 0`. Nobody is paid for a camp, and each still pays its idle windows.

## The rank reward

`--reward rank` is the training default. Every term is per seat, in official points. `W = 50`. `T` is the scheduled match length (1200, or 100 in smoke). `ρ` is the [forfeit rate](#forfeit-rate).

| Term | When | Value |
| --- | --- | --- |
| Stars | each window close | `+2 × Δstars` (+8 on warm rounds, 8 → 2 across the bridge) |
| Kills | each window close | `+3 × Δkills` |
| hp_lost | each window close | `−0.5 × hull hp lost` (shield absorbs excluded) |
| Taken out | each death at tick `t` | `−(2 + ρ × ticks_out / 50)`. `ticks_out = min(78, T − t)` while lives are left, and `T − t` for the final death |
| Place | match end | `+9 / +3 / −3 / −9` on the official standings, full ties share the mean |
| Idle | each idle window | `−0.5` (`--idle-penalty`), the same idle test as v8.2 |
| Star denied | each window close | `−0.25 / stars_per_wave` per star a rival picked up while this seat had lives (`--star-denied`) |
| Center | each window close, warm and bridge only | `coef × (d_start − d_end)`, Manhattan distance to `(10, 10)`, a dead seat counted at its spawn (16) |

The log prints these as the `taken_out` term (the forfeit) and `dense` (stars + kills + hp_lost + center), so the v8.2 term names still line up.

### Death: the time element

A death costs the life on the scoreboard (2) and the points a live seat would have earned while this one is out of play. A death with lives left is out for the respawn trip. That is 30 ticks dead plus 16 cells × 3 ticks to walk from a corner spawn back to the center star, 78 ticks in all, capped at the ticks left. The final death is out for every tick left. At `ρ = 1`:

| Death | Rank | v8.2 taken-out |
| --- | ---: | ---: |
| With lives left, any time before `T − 78` | −3.56 | −36.55 at `t = 600` |
| Final, `t = 0` | −26.00 | −50.00 |
| Final, `t = 300` | −20.00 | −44.92 |
| Final, `t = 600` | −14.00 | −36.55 |
| Final, `t = 900` | −8.00 | −22.75 |
| Final, `t = 1150` | −3.00 | −4.62 |
| Final, `t = 1200` | −2.00 | 0 |

A mid-match death is now 1.8 stars, not 18. Being taken out at `t = 300` is 10 stars, the farming the seat can no longer do. A seat that loses all three lives with the last at `t = 300` pays −27.12 (two mid deaths and the final one). A first-place seat farms about 22.7 points in those 900 ticks (18 windows at 1.26). The later the elimination, the cheaper it is, because less of the match is forfeited. v8.2's curve depended only on the tick, so a first death and a final death at the same tick cost the same.

`ρ = 1.0` sits between the platform's mean seat (0.60 points a window) and its winner (1.26). It is the earning rate of a seat that plays for first. At `ρ = 0.5` the final death at `t = 300` is −11 and a mid death −2.78. At `ρ = 2` they are −38 and −5.12.

### Place

`+9 / +3 / −3 / −9` is linear, like the platform's per-match rating, and zero-sum, so it does not shift every return negative. One step is 6 points: 3 stars or 2 kills. The platform's adjacent gaps are 15.85, 8.0, and 3.55 points. A step under the typical gap pays the rank without outweighing the points that earn it. Ties are on the official key `(points, lives, alive hp, damage dealt, elimination tick)`. A seat that is never eliminated sorts after every elimination tick. Full ties share the mean of the places they cover.

### The clock stops at elimination

PPO here sums `γ^k × r` over the ticks between two decisions (γ = 0.999 per tick). An eliminated seat makes no more decisions, so its last transition stays open until the match ends and keeps discounting. Under v8.2 the place paid at `T` reached a seat eliminated at `t = 300` at weight `0.999^900 = 0.41`. That is backwards: the earlier the elimination, the less the bad place hurt. In rank mode the open transition stops discounting once the seat has no lives (`stops_clock`), so the place lands at full weight. The forfeit itself is paid at the death tick.

### Warm breadcrumb as a potential

v8.1's center breadcrumb pays the walk inward, which matters because a corner's 5×5 view does not show the center. Rank mode makes it a potential: each window pays `coef × (d_start − d_end)`, and a dead seat stands at its spawn distance (16). A death therefore returns the walk, and a match sums to `coef × (16 − final distance)` however often the seat dies. At the warm coefficient 0.5 the most a match can pay is +8, one warm star. The bridge takes the coefficient to 0.

### Star denied per wave

Warm waves fill 5 sites, so rivals pick up to 5 stars per wave. A flat −0.25 per rival star charged a warm seat up to five times the full-phase price for the same missed wave. Rank mode charges `0.25 / stars_per_wave`: 0.05 a star on 5-site warm waves, 0.25 on the 1-star full game. A wave's worth of rival stars costs the same −0.25 in every phase.

### Platform rules in the simulator

Rank mode plays the platform's rules, so the stars the reward pays are the stars the game has:

- **One live star.** A star spawns at the 50-tick check only when fewer than `stars_per_wave` are live: 1 in the full game, up to 5 on warm rounds. It spawns only on a free site, one with no live tank, bomb, or pickup on it. v8.2 spawned a star every 50 ticks on any site without a pickup, so stars stacked up to 5 and appeared under tanks parked on the sites. That is how v5 farmed 19–23 stars a match in the PR #40 training run, against 9.59 for platform winners.
- **Stationary pickup.** A tank picks up only when it is not moving. A slide through a star does not take it.
- **Official standings,** as in [Place](#place). `damage dealt` counts every hit on a rival, shield absorbs included. The platform only says "total damage dealt".
- **Platform shells (v8.4).** Steel ricochet, brick and mounds absorb, own-shell self-hits, and 2-damage pierce, as in [Shell rules](#shell-rules-platform-traces-and-the-simulator). `--shell-rules v8.2` turns this one off and leaves the rest of rank mode alone.

`--reward default`, `locked`, `place_only`, and `place_jacky` keep the v8.2 simulator, shells included.

## Warm to full: the bridge

v8.2 switched five things at once at round 51: the star term (+8 → +2), the wave (5 → 1), the breadcrumb (on → off), net bombs (off → on), and the seating (teacher table → mixed). v8.3 anneals all five across the first `--bridge` full rounds (200 by default with `--reward rank` and a curriculum, 0 otherwise). Full round `r` is `p = (r − 1) / B` of the way to the full game:

| Full round | p | Star coef | Stars per wave | Center coef | Net bomb | Seating |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| 1 | 0 | 8 | 5 | 0.5 | off | teacher table |
| 51 | 0.25 | 6.5 | 4 | 0.375 | legal on 25% of net seats | mixed on 25% of rounds |
| 101 | 0.5 | 5 | 3 | 0.25 | 50% | 50% |
| 151 | 0.75 | 3.5 | 2 | 0.125 | 75% | 75% |
| 201 and on | 1 | 2 | 1 | 0 | on | mixed |

- Full round 1 is exactly the warm round-50 game, and round `B + 1` is exactly the full game.
- The wave is `5 − 4p` rounded half up, stepping to 4, 3, 2, and 1 at full rounds 27, 77, 127, and 177.
- Bombs come in per net seat per match with probability `p`. A net learns the bomb on some of its matches while its other matches still pay stars.
- A round is mixed with probability `p`.
- The learning rate and entropy schedules do not change; the cosine still spans all 10000.
- Bridge rounds are held-checked like any full round. The held league always plays the full game.
- `--bridge 0` switches at round 51 the way v8.2 did.

## Forfeit rate

`ρ` is the points a live seat earns per 50-tick window. It starts at `--forfeit-rate` (1.0) and stays fixed through the curriculum and the bridge. Warm waves inflate the league's star rate, and pricing deaths with curriculum stars would make them too expensive. After the bridge, each full round updates it:

```text
measured = 50 × Σ (2 × stars + 3 × kills) / Σ live ticks     over all 12 seats this round
ρ ← clamp(ρ + 0.05 × (measured − ρ), 0.5, 2.0)
```

`--forfeit-ema` is the 0.05. Its half-life is about 14 rounds. As the league gets better at farming, a tick out of play is worth more, and the price of a death follows it. The floor 0.5 sits near the platform's mean seat (0.60), so a league that stops farming does not make deaths free. The ceiling 2.0 keeps a farm-heavy table from making one death worth a whole place. The value used each round is on the round's start line, and the measured rate and the next value are printed after the round.

The floor binds early. In the A/B below (rank, value scale 10), the league measured 0.67 points per live window during the bridge and 0.47 over the 200 rounds after it, because the eight young nets farm almost nothing. ρ reached the floor 43 rounds after the bridge and averaged 0.54 over the 200 rounds after it. At 0.5 a mid-match death costs −2.78 and an elimination at `t = 300` costs −11. That elimination still costs four times a mid-match death (5.6 times at ρ = 1). The gap comes from `ticks_out`, which ρ only scales. ρ rises when the league farms more. Holding ρ at 1.0 (`--forfeit-ema 0`) made the nets more cautious and also more passive, so the EMA stays the default (see the A/B).

## Critic value scale

PPO fits the critic to `return / --value-scale`. The value head starts at std 0.01, so its untrained output varies by about 0.04 across states (see [Weight initialization](#weight-initialization)). v8.2 returns run from about −20 to −150, so at `/50` the targets are of order 1 and that starting noise is small. Rank returns are about a fifth as large (net means of −8 to −22 a match on full rounds, against −98 to −123 under v8.2). At `/50` the targets shrink to about 0.2–0.4. The critic's starting noise is then a large share of the target spread. The value loss, which is an MSE on those targets, is about eight times smaller, so the critic learns more slowly against the normalized policy loss.

The 300-round A/B shows it. On warm round 1, rank at `/50` had a critic explained variance of −0.61. The rollouts of that round are identical at `/10`, and there it is −0.02; v8.2 at `/50` is also −0.02 on its own round 1. Rank at `/50` then stayed between −0.3 and −1.05 for the whole run. A negative explained variance means the critic adds noise to every advantage. At `/10` the critic averages −0.14 over the bridge, −0.04 over the next 100 rounds, and +0.09 to +0.13 over full rounds 201–300, and the nets play better (A/B below). `--reward rank` therefore defaults to `--value-scale 10`, which puts its targets in the same range as v8.2's at 50. The critic does not take over the trunk the way Review 1 found at raw returns. On round 1 the mean gradient norm is 2.8 at `/10`, against 1.0 for rank at `/50` and 2.0 for v8.2 at `/50`. The v8.2 modes keep 50. The init itself is unchanged.

## A/B: 300 full rounds on each reward

There were four runs: CPU, seed 20261015, 50 warm rounds then `--rounds 300`, held check every 20 rounds, and `OMP_NUM_THREADS=2` so two could share the sandbox. The rank arms use `--bridge 100`, which leaves 200 rounds of the full game. There is one seed per arm, so a few points either way is noise.

```bash
# v8.2, on 952d907. The v8.3 branch with --reward default (v8.4: add --hidden 256) plays the same rounds bit for bit:
# 2 warm + 2 full rounds give identical boards, rewards, PPO lines, and weight hash 9d16465f52da104e.
python3 -m tank.v8.train --full --rounds 300 --device cpu --sample-every 100 --out /tmp/ab/base
python3 -m tank.v8.train --full --rounds 300 --bridge 100 --value-scale 50 --device cpu --sample-every 100 --out /tmp/ab/rank
python3 -m tank.v8.train --full --rounds 300 --bridge 100 --device cpu --sample-every 100 --out /tmp/ab/rank_vs10
python3 -m tank.v8.train --full --rounds 300 --bridge 100 --forfeit-ema 0 --device cpu --sample-every 100 --out /tmp/ab/rank_vs10_rho1
```

Nets 0–7, mean per net per match, from the boards and `reward-terms` lines of each log. "Eliminated" is the share of net seats with no lives left at the end. Suicides are own-bomb deaths per match, all seats. EV is the critic's explained variance.

| Arm | Full rounds | Score | Kills | Stars | Deaths | Eliminated | Suicides | Idle windows | EV | Return |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| v8.2 | 1–100 | 3.38 | 0.53 | 0.24 | 2.35 | 57.8% | 2.82 | 10.6 | +0.33 | −122.8 |
| v8.2 | 101–200 | 4.38 | 0.55 | 0.22 | 1.85 | 42.8% | 1.32 | 11.7 | +0.17 | −105.6 |
| v8.2 | 201–300 | 5.23 | 0.80 | 0.12 | 1.69 | 36.0% | 0.28 | 11.8 | +0.06 | −97.8 |
| rank, `/50` | 1–100 (bridge) | 5.26 | 0.47 | 0.69 | 1.76 | 41.2% | 2.11 | 9.4 | −0.73 | −12.2 |
| rank, `/50` | 101–200 | 2.68 | 0.43 | 0.06 | 2.36 | 64.4% | 2.88 | 10.6 | −0.83 | −22.4 |
| rank, `/50` | 201–300 | 3.98 | 0.55 | 0.06 | 1.90 | 45.8% | 1.61 | 11.7 | −0.41 | −18.8 |
| **rank, `/10`** | 1–100 (bridge) | 6.53 | 0.65 | 1.01 | 1.73 | 34.9% | 1.46 | 8.3 | −0.14 | −8.1 |
| **rank, `/10`** | 101–200 | 4.38 | 0.67 | 0.10 | 1.91 | 41.5% | 0.87 | 10.7 | −0.04 | −18.5 |
| **rank, `/10`** | 201–300 | 4.79 | 0.90 | 0.08 | 2.03 | 50.5% | 1.06 | 9.5 | +0.09 | −17.5 |
| rank, `/10`, ρ = 1 | 101–200 | 4.14 | 0.52 | 0.08 | 1.78 | 37.4% | 0.90 | 11.4 | −0.01 | −20.9 |
| rank, `/10`, ρ = 1 | 201–300 | 4.41 | 0.39 | 0.03 | 1.42 | 27.4% | 0.73 | 13.6 | +0.13 | −19.7 |

Warm rounds 1–50 are the same game in every arm: nets at 8.3–8.7 points, 0.5 kills, and 1 star a match, with no suicides (bombs are masked).

What it shows:

1. **The cliff is gone.** Under v8.2 the mean net return goes from −20.4 on warm rounds to −122.8 on full rounds 1–100, and own-bomb suicides go from 0 to 3.5 a match on full rounds 1–25. Under rank `/10` it goes +3.6, then −8.1 over the bridge, then −18.5. Suicides rise to 1.8–1.9 a match while bombs phase in (full rounds 26–75) and settle near 1 once they are fully on.
2. **At the same experience of the full game, rank `/10` is ahead.** v8.2's first 100 full-game rounds are full rounds 1–100. A rank arm's are 101–200, after the bridge. There, rank `/10` scores 4.38 against 3.38, kills 0.67 against 0.53, is eliminated 41.5% against 57.8%, and has 0.87 suicides against 2.82. Over the next 100 it scores 4.79 against 4.38 and kills 0.90 against 0.55.
3. **At the same round number, v8.2 is slightly ahead on score** (5.23 against 4.79 over 201–300) and well ahead on suicides (0.28 against 1.06). By then v8.2 has had twice as many full-game rounds. This short run's cosine also spans only 300 rounds, so the rank arms play the full game at a lower learning rate (`7.7e-4` down to `1e-4`) than v8.2 did over its first 200 (`1e-3` down to `3.3e-4`). In the 10000-round run the bridge is 2% of the budget.
4. **Value scale 50 was the problem in the first rank cut.** Same reward, same seed: `/50` falls to 2.68 points and 64% eliminated after the bridge, with a critic at −0.83. `/10` holds 4.38 and 41.5%. See [Critic value scale](#critic-value-scale).
5. **Holding ρ at 1.0** cut deaths (1.42 against 2.03) and eliminations (27% against 50%) over rounds 201–300. It also cut kills (0.39 against 0.90), raised idle windows (13.6 against 9.5), and lowered score (4.41 against 4.79). That is the passive net Jacky is trying to train out, so the EMA stays the default. `--forfeit-ema 0` is there if a long run shows nets throwing lives away.
6. **Nets still do not take the full-game star from v5 and v6.** In every arm the nets take 0.03–0.24 stars a match in the full game, while the teachers take 7.3–8.9. The bridge's first 25 rounds under rank `/10` had nets at 1.8 stars a match on 5-site waves, and that fades as the wave drops to one. Under rank the reward pays a star at its official value, a third of a place step and more than half a mid-match death. Under v8.2 a star was an eighteenth of one mid-match death. Contesting a single star against a farmer is what the 10000 rounds are for. 300 rounds do not show it.

The held tips (6 matches a check) are too noisy to rank the arms, and the rank arms' held places use the official standings while v8.2's use its own key. For the record:

| Arm | Tip net, round | H | Place | Score | Kills |
| --- | --- | ---: | ---: | ---: | ---: |
| v8.2 | 5, 160 | 0.233 | 1.00 | 10.3 | 1.67 |
| rank `/50` | 4, 20 | 0.067 | 0.67 | 6.0 | 2.00 |
| rank `/10` | 4, 60 | 0.367 | 1.33 | 12.3 | 2.33 |
| rank `/10`, ρ = 1 | 4, 280 | 0.167 | 1.33 | 14.3 | 3.00 |

Every arm's export passed parity (forward error under 3e-15). Each `best.js` is 3,515,976 to 3,517,681 bytes (3.35 MiB), under the 4 MiB cap. Every rank arm logs 13 `seat-reward` lines on each of its 350 rounds (4550 lines).

## Why v8.2: the PR #40 run

This is the v8.2 history. v8.3 keeps the curriculum, the seating, and the held score it introduced. The live PR #40 run is the same league and the same reward as the measurements below. Two failures in that run are why v8.2 exists.

**Farmers vacuum the stars, and the nets never learn to take them.** Frozen v5 is a star-farm and v6 is the same loop with low-hp discipline. In the CUDA run that PR #40 is built on, v5 finished matches at 19–23 stars. Twenty stars is 40 official points. A kill-taking net in that same log (net 3, cloak, 4–6 kills) scores 12–18 from kills. The dense term pays the picker +2 and, under the PR #40 reward, charges every other living seat −0.25. At a table where v5 farms 20 stars, each other seat pays about −5 and the +2 never fires for them. The first 10 full-length rounds on this reward (seed 20261015, untrained nets) already show the credit missing: mean dense −2.6, star-denied −2.7 to −3.1, idle −6.5, about 12.6 idle windows out of 24. Round 10 of that log is `dense=-2.25 star_denied=-3.10 idle=-6.30 idle_windows=12.6`. The nets are paying for stars they do not pick up, and they are standing still. A short exposure to v5/v6 plus `+2` per star does not teach the star signal. That is why the opening rounds are a star curriculum, and why seats 8 and 9 are no longer two more free nets sitting in that same vacuum. The warm-50 revise lengthens that curriculum from 20 rounds to 50. Twenty rounds was too short for the walk into the center to stick.

**Place-only selection shipped a passive net.** The same CUDA run ended `rounds_ran=105 stop=patience best_round=55`. The held key was mean place, then mean score only as a tiebreak, so any place gap beat any number of kills. The round-55 checkpoint that won had no kill-taking. The kill-taking nets were not kept. v8.2 still has no early stop, and it stops treating place as a lexicographic key.

## Star curriculum, bridge, then the full game

Total play is 50 curriculum rounds plus 10000 full rounds. The 10000 is `--rounds`, and its first 200 are the bridge. The cosine and the entropy anneal span those 10000, not the curriculum.

| Phase | Rounds | League | Stars | Dense star term | Center breadcrumb | Net bombs |
| --- | --- | --- | --- | --- | --- | --- |
| Curriculum | 50 (`--star-warmup`) | Two net-only tables and one table of edge, hunter, v5, and v6. Farmers play. | up to 5 live each wave | +8 | +0.5 per Manhattan cell closed toward (10, 10). Walking back out cancels it. | off for nets 0–7 |
| Bridge | full rounds 1–200 (`--bridge`) | Teacher table, mixed on a growing share of rounds | 5 → 1 | +8 → +2 | 0.5 → 0 | legal on a growing share of net seats |
| Full | full rounds 201–10000 | All 12 seats shuffled into three tables, so the teachers sit with nets. | 1 live star | +2 | off | on |

Warm rounds keep the teacher table. Seats 8–11 (edge, hunter, v5, v6) share one table, order shuffled. Nets 0–7 fill the other two. A random mix of the 12 seats was putting a farmer or the edge teacher into a net's match, so the warm-up never gave the nets a clean star table. The farmers still play: they play each other, with edge and hunter, on that table. They are not benched.

Full rounds do not use that table. `mixed_partition` shuffles all 12 seats into three tables of four, so edge, hunter, v5, and v6 sit with the nets. Leaving them on a teacher-only table for the main phase meant they only fought each other. Held-league greedy rounds use the same mixed shuffle. The three scripted v5/v6 tables are unchanged.

Warm rounds also take the bomb away from trainable nets. Early nets were placing a bomb and dying on it before they learned to walk, close on the center, or pick up a star, so the curriculum was spent on respawns. During `phase == "warm"` the util head's bomb index is illegal for bots 0–7. Teachers keep the normal bomb rules. Full rounds and the held league do not use this mask.

A wave is still every 50 ticks. During the curriculum each wave tops the field up to five live stars on free sites, so one net cannot take the only star. The +8 is four times the normal +2 and larger than one kill's dense +3, so a star the net actually touches is visible in the return. Under rank it is above a place step (6); under v8.2 it was under one (20). After round 50 the [bridge](#warm-to-full-the-bridge) takes the reward, the wave size, the seating, and the bomb mask to the full-phase rules over 200 rounds. With `--bridge 0` (and on every v8.2 mode) they switch at once, as in v8.2. Curriculum rounds are logged `warm N/50` with `bench=none seating=teacher-table net_bomb=off`. They are not held-checked and they do not write a top file. A curriculum checkpoint would be whoever touched stars in the warm-up league, which is not the league that ships.

`--star-warmup 0` skips the curriculum. The 20-round linear learning-rate warmup (`--warmup`, which stays 20) then happens inside the 10000 instead.

### v8.1 lesson: the center breadcrumb

Jacky's v8.1 reading of the same failure: a net can learn that a star pays and still not know where the star is. The tile view in the feature vector is 5×5 (`MAP_RADIUS` 2). A corner spawn at `(2, 2)` does not see cell `(10, 10)`. The pickup slots do list a live star as a relative offset, but that is not a path, and the PR #40 rounds still left the nets idling in the corners while v5 farmed the center. Once a net is near the center, the star is in view and the pickup itself is easy.

The curriculum therefore pays the walk, not only the pickup. On each full 50-tick window the seat survives,

```text
dense += 0.5 × (Manhattan_to_(10,10)_at_window_start − Manhattan_now)
```

`(10, 10)` is the floored map center and the center star site. A corner spawn is 16 Manhattan cells away, so a one-way walk is `0.5 × 16 = +8`, the same as one heavy star. That is under a v8.2 place step (20) and above a rank place step (6), so under rank the walk in is worth more than one place on a warm table. The term is signed. Walking back to the corner subtracts the same amount, so a shuttle does not farm it. Under v8.2 a window with a death in it pays no center term, so a respawn teleport is not charged, and the walk back in pays again. Rank mode charges it: a dead seat counts at its spawn distance, so the breadcrumb is a potential and a match sums to `0.5 × (16 − final distance)` however often the seat dies (see [Warm breadcrumb as a potential](#warm-breadcrumb-as-a-potential)). Chebyshev would have been the wrong distance: from `(2, 2)`, one step east stays at Chebyshev 8, so the first move toward center would have paid nothing. The bridge takes the coefficient from 0.5 to 0, and the full game does not use this term. `--star-warmup-center 0` turns it off and leaves the +8 star and the five sites.

## Rounds, schedule, and checkpoints

One full round shuffles all 12 seats into three tables, plays the three matches lockstep for up to 1200 ticks, and runs one PPO update per trainable net. A warm round instead uses two net-only tables and one teacher table.

| Piece | Full run | What it does |
| --- | --- | --- |
| Curriculum | 50 rounds, then the budget | Higher star reward, 5 stars a wave, no net bombs. Teacher table. Farmers play. |
| Rounds | exactly `--rounds` (10000) after that | Mixed seating. Net bombs legal. No patience stop, no `--min-rounds` floor, no frozen-place stop. |
| Bridge | the first `--bridge` (200) of those rounds | Star coef, wave, breadcrumb, net bombs, and seating move linearly from the curriculum to the full game. Held-checked like any full round. |
| Forfeit rate | fixed at 1.0 through the bridge, then one EMA step per full round | Printed on each start line and on the `forfeit-rate` line. |
| Learning rate | curriculum ramps to `1e-3`, then cosine to `1e-4` on full round 10000 | The ramp is the 50 curriculum rounds. |
| Entropy bonus | `0.01` through the curriculum, then linear to `0.001` on full round 10000 | Explore while the stars are easy, quieter policy at the end of the 10k. |
| Held league | every `--eval-every` full rounds (20) | 3 greedy partitions plus 3 scripted v5/v6 tables. |
| Per-net top 3 | every held check | `checkpoints/net_XX/top1.pt`, `top2.pt`, `top3.pt`. That net only. |
| Tip | the best top1 across nets | `checkpoints/tip.json`. `best.js` loads that one file. |
| `checkpoints/last` | every held check, and at the end | Current weights, one file per net. Not the tip. |

The held score, lower better, is

```text
H = mean_place − 0.05 × mean_score − 0.15 × mean_kills
```

`mean_place` is tie-shared (0 is first). A four-way tie is 1.5. Under rank the held league plays the platform rules, so places follow the official standings. `mean_score` is official points `3×kills + 2×stars + 2×lives`. `mean_kills` is the mean kills per held match. Twenty official points equal one place. Each kill also adds 0.15 place on top of the 3 points already inside the score (those 3 points are another 0.15), so one kill is about 0.30 place and six kills are about 1.8 places.

That is enough to overturn the round-55 shape and not enough to overturn a real place-and-score lead:

| Seat | place | score | kills | H |
| --- | ---: | ---: | ---: | ---: |
| Passive, the round-55 shape | 0.83 | 6 | 0 | 0.530 |
| Killer, worse place | 1.33 | 21 | 5 | −0.470 |
| Place and score lead | 0.40 | 22 | 2 | −1.000 |
| Kills only, far back | 1.80 | 15 | 5 | 0.300 |
| Idle, star-avoiding | 1.20 | 6 | 0 | 0.900 |
| Same place, stars taken | 1.20 | 16 | 0 | 0.400 |

The killer beats the passive seat. The place-and-score lead still beats the kill-only seat. At the same place, taking stars beats leaving them, so the score does not reward star-avoidance. A gate that required beating v5 on score was rejected: v5 at 20 stars is about 40 points and 6 kills are 18, so the gate would refuse every kill-taking checkpoint that had not also farmed stars. `vs_teacher_place` is logged on the held line and stored on the checkpoint. It is not a gate.

Each check rewrites that net's own top 3 if the new score is among its best three. A file under `checkpoints/net_03/` is net 3's weights only. There is no `checkpoints/best` directory and no `rNNNN` pack of every net. `tip.json` names the rank-1 file with the lowest H. Ties break by lower place, then higher score, then higher kills, then lower net id, then the earlier round.

The first full check (round 20) always fills top1. Later checks log `since_best=N` when the global tip does not improve. That number never stops the run.

`--patience`, `--min-rounds`, and `--frozen-place-ceiling` were removed. Passing one exits at startup.

`--skip-eval` turns off the held league (nothing is saved as a top file, and the export uses the last weights). `--eval-every 0` turns off only the periodic checks. Smoke is 2 rounds, shorter than 20, so it does not write a top file and exports its last weights.

## The v8.2 reward (`--reward default`)

Training uses [the rank reward](#the-rank-reward). This section is the v8.2 reward, kept as `--reward default` on the v8.2 simulator so a v8.2 run can be reproduced. It never uses the bridge. `--reward default` is the PR #39 reward plus two small shaping terms and tie-shared place. Every term below is the full-phase reward, per seat. `T` is the scheduled match length (1200, or 100 in smoke). The 50 curriculum rounds are the exception: the dense star coefficient is +8 instead of +2, every wave fills all five star sites, and the [center breadcrumb](#v81-lesson-the-center-breadcrumb) is on. Nets cannot place a bomb. Farmers play on the teacher table. Idle, star-denied, taken-out, and place stay as in this table. After the curriculum the table is the reward for all 10000 rounds, bombs are legal, seating is mixed, and the center term is off.

| Term | When | Value |
| --- | --- | --- |
| Dense | every 50-tick window, and on the tick the match ends | `+2×Δstars + 3×Δkills − 0.5×hp_lost` (hull damage only, shield absorbs excluded, no life charge) |
| Taken-out | each death at tick `t` | `−50 × (1 − e^{2(t/T − 1)}) / (1 − e^{−2})`, from −50 at `t = 0` to 0 at `t = T` |
| Place | on the tick the match ends | `+50 / 0 / −40 / −60`; seats tied on (score, kills, stars, lives, deaths) share the mean of their places' bonuses |
| Idle | each full 50-tick window that is idle | `−0.5` (`--idle-penalty`) |
| Star denied | each star a rival picks up while this seat still has lives | `−0.25` (`--star-denied`), paid when the window closes |

A window is idle only when all of these hold: the seat was alive on every tick of the window, it never came within 3 cells (Chebyshev) of a live star or a living rival, and it picked up no star, took no kill, and dealt no hull damage. A window with a death or a respawn in it is never idle; the death already pays taken-out. The short last window of a match that ends early is never idle. Firing at walls does not clear it.

Magnitudes, measured on the first 10 full-length rounds (`--full --rounds 10`, untrained nets with the [Gaussian init](#weight-initialization), seed 20261015, mean per net seat per match):

| Term | Mean | Range over rounds 1–10 | Ceiling per match |
| --- | ---: | ---: | ---: |
| taken-out | −79.5 | −71 to −91 | −150 (three deaths at t = 0) |
| place | −24 | −20 to −25 | −60 |
| idle | −6.5 | −5.5 to −7.7 | −12 (24 windows) |
| star denied | −2.7 | −1.0 to −3.4 | −6 (24 stars) |
| dense | −2.6 | −1.7 to −3.6 | |

Under PyTorch's old uniform init, the same 10 rounds gave −80, −25, −6.5, −2.9, and −2.5, so the init change did not move the reward scale.

Both shaping terms stay under one tenth of the return and well under the smallest place step (20 points, 3rd to 4th). A seat that survives while idling is still far ahead of one that dies. In round 10, net 7 was idle for 14 windows, died once, and finished at −15. Net 1 in the same match died three times and finished at −169. Idle can nudge survivors toward stars and rivals. It cannot make dying worth it.

The [rules review](#how-the-v82-reward-lines-up-with-that) explains why that last claim is the problem: under v8.2, dying is so expensive that idling is the safe policy.

Other modes:

- `--reward rank` is [the v8.3 training default](#the-rank-reward).
- `--reward locked` is the PR #39 reward, term for term: dense, taken-out, and the place table with the seat-index tiebreak. No idle, no star-denied.
- `--reward place_only` is the `+50 / 0 / −40 / −60` table only.
- `--reward place_jacky` is `+100 / −20 / −80 / −100` only.

`--idle-penalty 0` or `--star-denied 0` turns off that one term and keeps the rest of the reward, in `default` and in `rank`. `python3 -m tank.v8.calibrate` prints the split for a scripted kill and a scripted chip in every mode. The v8.2 numbers are unchanged: default kill −110.27, chip −14.0, locked kill −109.77. Rank adds a line of death prices at ρ = 1 and prints a kill total of −14.56 for seat 0 (forfeit −3.56, dense −1.50, place −9, idle −0.5). Its chip total is −10.50, because the chipped seat is last on alive hp under the official standings. The reasoning for each magnitude, and what was rejected, is in `docs/tank/v8/REVIEW_OPUS.md` (Review 2).

## Reading the log

Every line goes to the console and to `tank/v8/exports/logs/train_YYYYMMDD_HHMMSSZ.txt` (UTC). The first line names that file. The second line lists the settings. Check `tank v8.4`, `reward=rank shell_rules=platform fire_guard=on wasted_shot=0.05 star_warmup=50 rounds=10000 ticks=1200 hidden=256,128 early_stop=off eval_every=20 lr=1.000e-03 lr_end=1.000e-04 warmup=20 idle_penalty=0.5 star_denied=0.25 forfeit_rate=1 forfeit_ema=0.05 bridge=200 value_scale=10`.

The round below is from the v8.3 A/B, so it has no `wasted` column. A v8.4 round adds `wasted=` to `reward-terms` with `shots=`, `wasted_shots=`, and `self_hits=` (means per net seat), and a `wasted` column before `total` in `seat-reward`. A v8.4 smoke round reads:

```text
  reward-terms net-seat mean  dense=-1.88 taken_out=-3.30 place=-3.00 idle=-1.94 star_denied=-0.78 wasted=-0.75 total=-11.65 idle_windows=3.9 shots=16.5 wasted_shots=15.0 self_hits=0.00 n=8
```

`self_hits` should stay near 0 with the guard on. `wasted_shots` over `shots` is the share of shells that touched nothing. Expect it near 1 early and falling as the nets learn to fire on a line. `warmup=20` is the ramp used only when `--star-warmup 0`. With the curriculum on, those 50 rounds are the ramp.

Curriculum rounds print `warm N/50`. Full rounds print `round N/10000`. This is a real full-phase round under rank, full round 201 of the 300-round A/B below (`--bridge 100`, so it is the second round after the bridge). The PPO line is the eight trainable nets:

```text
round 201/300 start  lr=3.223e-04  entropy=0.0040  star_coef=2 stars_per_wave=1 center_coef=0 bench=none seating=mixed net_bomb=on forfeit_rate=0.5180
round 201/300 end  2.57s  transitions=2215  lr=3.223e-04  entropy=0.0040
  m1  11/shield P1 52 (k0 s23 L3 d0) | 6/pierce P2 15 (k3 s0 L3 d0) | 1/boost P4 0 (k0 s0 L0 d3) | 8/pierce P3 6 (k0 s0 L3 d0)
  m1 tally  kills=3 deaths=3 suicides=0
  m2  0/shield P3 3 (k1 s0 L0 d3) | 3/cloak P2 5 (k1 s1 L0 d3) | 9/boost P1 19 (k5 s0 L2 d1) | 5/pierce P4 0 (k0 s0 L0 d3)
  m2 tally  kills=7 deaths=10 suicides=3
  m3  4/pierce P4 0 (k0 s0 L0 d3) | 7/shield P3 6 (k2 s0 L0 d3) | 2/pierce P2 8 (k2 s0 L1 d2) | 10/shield P1 58 (k2 s23 L3 d0)
  m3 tally  kills=6 deaths=8 suicides=2
  ppo  0:-0.044 1:0.043 2:0.101 3:-0.086 4:2.459 5:0.132 6:-0.698 7:0.059
  reward-terms net-seat mean  dense=-0.50 taken_out=-9.42 place=-3.00 idle=-4.00 star_denied=-2.53 total=-19.45 idle_windows=8.0 n=8
  seat-reward bot who          seat  P    stars    kills  hp_lost taken_out    place     idle   denied   center    total
  seat-reward   0 net 0 locked m2s0 P3    +0.00    +3.00    -4.50    -10.31    -3.00    -5.00    +0.00    +0.00   -19.81
  seat-reward   1 net 1 locked m1s2 P4    +0.00    +0.00    -4.50    -16.93    -9.00    -1.00    -1.25    +0.00   -32.68
  seat-reward   2 net 2 locked m3s2 P2    +0.00    +6.00    -4.00     -5.62    +3.00    -1.50    -5.75    +0.00    -7.87
  seat-reward   3 net 3 locked m2s1 P2    +2.00    +3.00    -5.00     -9.72    +3.00    -2.50    +0.00    +0.00    -9.22
  seat-reward   4 net 4 free   m3s0 P4    +0.00    +0.00    -5.00    -15.28    -9.00    -2.00    -2.00    +0.00   -33.28
  seat-reward   5 net 5 free   m2s3 P4    +0.00    +0.00    -4.50     -8.66    -9.00    -8.50    -0.25    +0.00   -30.91
  seat-reward   6 net 6 free   m1s1 P2    +0.00    +9.00    -1.00     +0.00    +3.00   -10.00    -5.75    +0.00    -4.75
  seat-reward   7 net 7 free   m3s1 P3    +0.00    +6.00    -4.50     -8.84    -3.00    -1.50    -5.25    +0.00   -17.09
  seat-reward   8 edge         m1s3 P3    +0.00    +0.00    +0.00     +0.00    -3.00   -12.00    -5.75    +0.00   -20.75
  seat-reward   9 hunter       m2s2 P1    +0.00   +15.00    -1.50     -2.81    +9.00    -5.50    -0.25    +0.00   +13.94
  seat-reward  10 v5           m3s3 P1   +46.00    +6.00    +0.00     +0.00    +9.00    +0.00    +0.00    +0.00   +61.00
  seat-reward  11 v6           m1s0 P1   +46.00    +0.00    +0.00     +0.00    +9.00    +0.00    +0.00    +0.00   +55.00
  ppo-diag mean/max  kl=0.0134/0.0240 clipfrac=0.1938/0.4386 ev=0.1220/0.7088 v_loss=0.0436/0.0917 gnorm=3.6043/13.8406 H=1.7980/2.4258 kl_stop=0 nonfinite=0
  forfeit-rate used=0.5180 league=0.6162 next=0.5229
```

`n` on the `reward-terms` line is the number of trainable-net seats in the round, so a full round prints `n=8`.

- `warm N/50 start` is a curriculum round: `star_coef=8`, `stars_per_wave=5`, `center_coef=0.5`, `bench=none`, `seating=teacher-table`, `net_bomb=off`, and under rank `forfeit_rate=1.0000`. Round 1 of the curriculum is `lr=2.000e-05`. Round 50 is `lr=1.000e-03`. Entropy stays `0.0100`. These rounds are not held-checked. `center_coef` is the v8.1 breadcrumb. `bench=none` on warm and full: v5 and v6 play. On a warm round they play on the teacher table. On a full round they sit with nets (`seating=mixed`, `net_bomb=on`).
- A bridge round adds `bridge=r/B p=…` and prints its interpolated values, for example `round 60/300 start  … star_coef=4.46 stars_per_wave=3 center_coef=0.205 bench=none seating=mixed net_bomb=p0.590 forfeit_rate=1.0000 bridge=60/100 p=0.590`. `net_bomb=p0.590` means each net seat's match had bombs legal with probability 0.59. `seating` is what this round drew (`mixed` or `teacher-table`).
- `forfeit_rate=` on the start line is the ρ this round's deaths are priced at.
- `round N/10000 end` gives the wall time of that full round. On the review sandbox a 1200-tick round is about 2 s. Multiply by 10050 and add about 500 held checks at about 12 s each for the whole cut.
- Each `mN` cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`. Bots 0–3 are locked nets, 4–7 are free nets, 8 is the edge teacher (pierce), 9 is the hunter (boost), 10 is v5, 11 is v6. `P1` is first. Under rank the order is the official standings (points, lives, alive hp, damage dealt, later elimination, then seat index). Under the v8.2 modes it is score, kills, stars, lives, fewer deaths, then seat index. The reward shares a full tie; the printed `P` does not.
- `mN tally` sums kills, deaths, and suicides (own bombs, and under platform shells own bounced shells). `deaths == suicides` with `kills=0` means the nets are killing themselves. That should fall over the first hundred full rounds. With the fire guard on, nearly all of them are bombs.
- `reward-terms` is the mean undiscounted return per net seat this round, split by term, and the mean number of idle windows (out of 24). Under rank `taken_out` is the forfeit, and no term should dominate the way taken-out did under v8.2. Stars, kills, and place should carry the return as the nets learn. If `idle` ever rivals `place`, or `idle_windows` stays near 24, lower `--idle-penalty`. A warm round's two net tables have no v5, so `star_denied` there is other nets taking stars. A full round mixes the farmers back in. During the curriculum a star the net picks up pays +8.
- `seat-reward` is one line per seat, all 12, every warm and full round, sorted by bot id. `who` is the bot (`net N locked`, `net N free`, `edge`, `hunter`, `v5`, `v6`). `seat` is `m<match>s<seat>`, and `P` is the printed place. The term columns are that seat's undiscounted reward for the match:
  - `stars`, `kills`, and `hp_lost` are the dense parts;
  - `taken_out` is the forfeit under rank and the taken-out curve under v8.2;
  - `place`, `idle`, and `denied` (star denied) are as named;
  - `center` is the warm breadcrumb, 0 once the bridge is over.

  `total` is the sum. For a net it is exactly what that net's PPO transitions receive, summed at γ = 1 (`RankRewardTests.test_logged_seat_totals_equal_the_reward_fed_to_ppo` checks this for rank and for v8.2). Teachers take no PPO step, but their lines show what the same reward would have paid them, so the nets' returns can be read against the farmers'. The block costs 13 lines per round.
- `forfeit-rate` (rank only) prints the ρ the round `used`, the `league` rate it measured (points from stars and kills per live 50 ticks over all 12 seats), and the ρ the `next` round will use. During warm and the bridge `next` equals `used`.
- `ppo-diag` is the update. `kl` above about 0.03 or `clipfrac` above 0.3 for long stretches means the steps are too big. `ev` (explained variance of the critic) starts near 0 (−0.06 to +0.02 over the first 10 rounds) and should climb above 0 over the first tens of rounds. If it sits well below 0, the critic is adding noise to the advantages. `gnorm` is the pre-clip norm of the last PPO step, before the 0.5 clip. Over the first 10 rounds it is 1.7–6.2 mean and up to 18 max. Under the old init it was 0.5–1.3 mean over rounds 1–5. The He trunk's activations are about five times larger, and they scale the head-weight gradients. A mean that climbs into the tens and stays there points at the value scale. `kl_stop` and `nonfinite` should be 0 on the full run. Smoke is the exception: its cap is 2 and it skips the curriculum, so smoke round 1 steps at the peak `1e-3` and can print `kl_stop` above 0. The full run's first step is the curriculum step `2e-5`.

Every 20 full rounds the held league prints progress and one result line. The first check is full round 20. Curriculum rounds do not print this:

```text
held round 20 improved  net=02 checkpoint=-0.470 mean_place=1.330 mean_score=21.000 mean_kills=5.000 vs_teacher_place=1.500  tip tank/v8/exports/checkpoints/net_02/top1.pt
held round 40 no improvement  net=02 checkpoint=-0.200 mean_place=1.400 mean_score=18.000 mean_kills=3.000 vs_teacher_place=1.600  best_round=20 since_best=20
```

`checkpoint` is H for the best net this check. `mean_place` is tie-shared, 0 is first. `vs_teacher_place` is that net's mean place on matches that include a teacher (edge, hunter, v5, or v6). `vs_v5_v6_place` is still stored on the checkpoint for the farmer tables. `since_best` counts full rounds since the global tip last improved. It never stops the run. Each check still rewrites every net's own top 3 when that net's H is among its best three, even when the tip line says `no improvement`.

The end of the run prints `training done  warmup_ran=50/50  rounds_ran=10000/10000`, `restored individual top1 checkpoints; tip net_XX round R`, the final held league, `export net i/8`, `parity done feature=… forward=…`, and one line with the shipped net, its loadout, its hash, `warmup_ran=50 rounds_ran=10000 stop=rounds best_round=R`. The process exits non-zero on `PARITY FAIL`.

`best.js` is the tip net, the rank-1 file with the lowest H. The final held league is played after each net has been restored from its own `top1.pt`, so those eight files can come from different rounds. That league is written into `summary.json`. It does not pick a different file for `best.js`.

`tank/v8/exports/summary.json` records `cut` (`v8.4`), `shell_rules`, `fire_guard`, `wasted_shot`, `star_warmup_ran`, `rounds_ran`, `best_round`, `rounds_since_best`, `stop_reason` (always `rounds`), `early_stop` (false), `reward`, `idle_penalty`, `star_denied`, `forfeit_rate` (the starting ρ), `forfeit_ema`, `forfeit_rate_final`, `bridge`, `checkpoint_formula`, `tip`, `last_checkpoint`, the schedule, the final held report per net, the export hashes, and both parity numbers.

## Knobs

PPO is factored across move, aim, fire, and util. The loadout head is trained once per match for the four free nets (seats 4–7); its advantage is the match's discounted Monte Carlo return minus the value head on the pre-choice features. Seats 8–11 are teachers and take no PPO step. Illegal logits are −1e9. γ = 0.999 per tick inside a decision interval. GAE λ = 0.95 per decision. Clip 0.2. Four epochs per round, each split into `--minibatches` shuffled minibatches, with advantages normalized over the whole round. Value loss weight 0.5 on targets divided by `--value-scale`. Gradient clip 0.5. A step with a non-finite loss or grad norm is dropped.

| Flag | Full default | Smoke default | Role |
| --- | --- | --- | --- |
| `--star-warmup` | 50 | 0 | Curriculum rounds before `--rounds`. `0` skips them. |
| `--star-warmup-coef` | 8 | 8 | Dense star coefficient during the curriculum. |
| `--star-warmup-wave` | 5 | 5 | Star sites filled each curriculum wave. |
| `--star-warmup-center` | 0.5 | 0.5 | Manhattan-cell breadcrumb during the curriculum. The full phase passes 0. `0` disables. |
| `--rounds` | 10000 | 2 | Full-phase rounds after the curriculum. The run trains all of them. |
| `--ticks` | 1200 | 100 | Match length. |
| `--hidden` | `256,128` | `256,128` | Trunk widths fc1,fc2. fc1 is the 256 channels on the 348 features. One width is a square trunk: `256` is v8.3 (1.86 MiB, worst case 8.1 s of the 10 s with load). Check any other trunk with `python3 -m tank.v8.budget --hidden H1,H2`. |
| `--reward` | `rank` | `rank` | `rank`, `default` (v8.2), `locked`, `place_only`, `place_jacky`. Rank plays the platform rules; the others keep the v8.2 simulator. |
| `--shell-rules` | `platform` with `rank`, else `v8.2` | same | `platform`: steel ricochet, brick and mounds absorb, own-shell self-hits, 2-damage pierce. `v8.2`: the v8.2 and v8.3 shells. |
| `--fire-guard` | `on` with platform shells, else `off` | same | Masks fire that is a steel dud or can bounce back onto the shooter. Also writes `FIRE_GUARD` into the export. |
| `--wasted-shot` | 0.05 with `rank`, else 0 | same | Charge per shell that touches no rival tank or shell. `0` disables. Must be finite and ≥ 0. |
| `--forfeit-rate` | 1.0 | 1.0 | Starting ρ, points per 50 live ticks a death forfeits. Rank only. Must be in [0.5, 2]. |
| `--forfeit-ema` | 0.05 | 0.05 | EMA step of ρ toward the league rate after the bridge. `0` keeps ρ fixed. Must be in [0, 1]. |
| `--bridge` | 200 with `rank` and a curriculum, else 0 | 0 | Full rounds that anneal the curriculum into the full game. `0` switches at once. |
| `--idle-penalty` | 0.5 | 0.5 | Charge per idle window, `rank` and `default`. `0` disables. |
| `--star-denied` | 0.25 | 0.25 | Charge per rival star in `default`; per wave (÷ stars per wave) in `rank`. `0` disables. |
| `--lr` | `1e-3` | `1e-3` | Adam peak. |
| `--lr-end` | `1e-4` | `1e-4` | Learning rate on the last full round. |
| `--warmup` | 20 | skipped (2 rounds) | Linear ramp inside the 10000, used only when `--star-warmup 0`. On `--full` the 50 curriculum rounds are the ramp, and this flag stays 20. |
| `--entropy` | 0.01 | 0.01 | Entropy bonus through the curriculum and on full round 1. |
| `--entropy-end` | 0.001 | 0.001 | Entropy bonus on the last full round. |
| `--gamma` | 0.999 | 0.999 | Per-tick discount. |
| `--lam` | 0.95 | 0.95 | GAE λ. |
| `--clip` | 0.2 | 0.2 | PPO clip. |
| `--epochs` | 4 | 4 | PPO epochs per round. |
| `--minibatches` | 2 | 2 | Shuffled minibatches per epoch. |
| `--target-kl` | 0.02 | 0.02 | A net stops its remaining PPO steps for the round past 1.5× this approx-KL. `0` disables. |
| `--value-scale` | 10 with `rank`, 50 otherwise | same | Critic target is return / this. The reward is unchanged. See [Critic value scale](#critic-value-scale). |
| `--eval-every` | 20 | 20 | Held-league period, full phase only. `0` disables periodic checks. |
| `--eval-rounds` | 3 | 1 | Greedy partitions inside each held league. |
| `--scripted-tables` | 3 | 1 | v5/v6 tables inside each held league. |
| `--sample-every` | 20 | 20 | Readable dump of that training round. `0` disables. |
| `--device` | `auto` | `auto` | `cuda` when present, else `cpu`. |
| `--seed` | 20261015 | 20261015 | |
| `--out` | `tank/v8/exports` | same | Exports, checkpoints, samples, logs. |
| `--log` | `{out}/logs/train_YYYYMMDD_HHMMSSZ.txt` | same | Console tee, UTC. |

`--full` and `--smoke` pick the round, tick, eval-round, scripted-table, and star-warmup defaults. Passing any of those flags overrides the default. CPU with no flags is smoke.

### Learning-rate and entropy formulas

Peak `η = 1e-3`, floor `η_min = 1e-4`. The floor is 10× under the peak, the same ratio as the old `3e-4` to `3e-5`. A floor of `3e-5` would be a 33× drop from `1e-3`, which this cut does not use.

On `--full` the 50 curriculum rounds are the linear ramp, and the 10000 is a pure cosine:

- Curriculum round `t` of 50: `η_t = η · t / 50`. Round 1 is `2e-5`. Round 50 is `1e-3`. Entropy stays `0.01`.
- Full round `t` of `C = 10000`: `p = (t − 1) / (C − 1)` and `η_t = η_min + ½ (η − η_min)(1 + cos(π p))`. Round 1 of the full phase is `1e-3`. Round 10000 is `1e-4`. Entropy is `0.01 + (0.001 − 0.01) · p`, so full round 1 is still `0.01` and round 10000 is `0.001`.

`--star-warmup 0` puts a 20-round ramp inside the 10000 (`--warmup` stays 20). For `t ≤ 20`, `η_t = η · t / 20`. For `t > 20`, `p = (t − 20) / (C − 20)` and the cosine above applies. Entropy still anneals across all 10000, including those first 20.

Smoke (`C = 2`, warmup 20, `C ≤ W`) skips the ramp: `p = (t − 1)/(C − 1)`. Round 1 is `1e-3` and round 2 is `1e-4`. Entropy is `0.01` then `0.001`. That first full-size step is why a smoke log can show `kl_stop` above 0. `--warmup 0` is pure cosine on any cap.

## Weight initialization

v8.4 keeps the init rule and changes only fc2's width, so each layer's std still follows its `fan_in`. `DecisionNet` (`tank/v8/model.py`) draws every weight matrix from a zero-mean Gaussian when it is built, and sets every bias to 0. No weight matrix starts at zero. On the v8.4 trunk, 348 → 256 → 128:

| Layer | Shape | Weight std | Measured std (seed 20261015) |
| --- | --- | --- | --- |
| `fc1` | 256 × 348 | `sqrt(2/348)` = 0.0758 | 0.0758 |
| `fc2` | 128 × 256 | `sqrt(2/256)` = 0.0884 | 0.0889 |
| `move`, `aim`, `fire`, `util`, `loadout` | 5, 8, 2, 3, 4 × 128 | 0.01 | 0.0096–0.0108 (0.0100 pooled) |
| `value` | 1 × 128 | 0.01 | 0.0097 |
| every bias | | 0 | 0 |

`InitTests` runs every check below on 256 → 256, 256 → 128, and 128 → 128. The v8.3 table, 256 → 256:

| Layer | Shape | Weight std | Measured std (seed 20261015) | Why |
| --- | --- | --- | --- | --- |
| `fc1` | 256 × 348 | `sqrt(2/348)` = 0.0758 | 0.0760 | He (Kaiming) normal. Feeds a ReLU. |
| `fc2` | 256 × 256 | `sqrt(2/256)` = 0.0884 | 0.0880 | He normal. Feeds a ReLU. |
| `move`, `aim`, `fire`, `util`, `loadout` | 5, 8, 2, 3, 4 × 256 | 0.01 | 0.0094–0.0105 | Small policy head, so every head starts near uniform. |
| `value` | 1 × 256 | 0.01 | 0.0104 (256 draws) | Small critic head, so the untrained critic is close to constant. |
| every bias | | 0 | 0 | |

`fan_in` is the layer's input width. fc1 always reads 348 features. fc2 reads fc1's width, so a run with `--hidden H1,H2` uses `sqrt(2/H1)` there. The six output heads use 0.01 at any width (`POLICY_HEAD_STD` and `VALUE_HEAD_STD`). The rule is the function `init_std` in `model.py`. The training seed is set before the eight nets are built, so the same `--seed` gives the same starting weights. There is no flag for the init.

Audit before this change: no weight matrix or layer was zero-initialized, but none was Gaussian. Every layer used PyTorch's default `nn.Linear` init, uniform on `±1/sqrt(fan_in)` for weights and biases. Its variance is `1/(3·fan_in)`, a sixth of He's `2/fan_in`, so the ReLU trunk shrank its input. On 2400 real observations (feature RMS 0.399), the old init gave hidden RMS 0.167 after fc1 and 0.073 after fc2. The new init gives 0.388 and 0.383. Nothing else in `train.py` writes weights; its only `zero_` call is `opt.zero_grad()`.

The 0.01 policy heads are the usual PPO choice. Early rollouts explore all actions evenly, and the first updates are not pulled by an arbitrary starting preference. Zero head weights would block the first policy gradient into the trunk, because that gradient goes through the head weights. On the same observations, the largest |logit| is under 0.17, and every head's entropy is within 0.1% of uniform:

| Head | Initial entropy | Uniform `ln n` |
| --- | ---: | ---: |
| move | 1.6085 | 1.6094 |
| aim | 2.0782 | 2.0794 |
| fire | 0.6916 | 0.6931 |
| util | 1.0977 | 1.0986 |
| loadout | 1.3859 | 1.3863 |

The value head is small for a different reason. A first pass used LeCun normal, `sqrt(1/256)` = 0.0625. The untrained critic then put out std 0.2–0.3 across states. After `--value-scale 50` that is about 10–15 return points, plus an offset of up to +1.19 (+59 points) at some seeds. GAE puts that noise into every advantage. On the first 10 full-length rounds, explained variance started at −0.59 and was still −0.22 at round 10. On round 1 the value-loss gradient in the trunk was also 8.4 times the policy gradient (0.95 against 0.11). That is the critic-dominated trunk Review 1 fixed with `--value-scale 50`. At 0.01, the critic starts at std 0.04 (about 2 points), and `ev` stays between −0.06 and +0.02 over the first 10 rounds. The trunk's value-to-policy gradient ratio is 1.4 (0.16 against 0.12), close to the old init's 1.5.

The init only decides where training starts. `load_checkpoint`, `load_state`, the float64 copy that the parity gate builds, and the JS export all use saved weights and replace the init, so checkpoints and exports from earlier runs load unchanged. A new run at the same seed starts from different weights than a run before this change.

`InitTests` in `tank/v8/tests/test_v8.py` pins this down:

- every `nn.Linear` is covered, and no weight entry is 0;
- each weight std is within 2% (fc1, fc2) or 20% (heads, value) of the table;
- fc1 and fc2 have Gaussian kurtosis 3 ± 0.2, against 1.8 for a uniform;
- every bias is 0;
- the trunk keeps more than 0.6 of its RMS through each layer;
- every head's initial entropy is at least 0.99 `ln n`;
- the untrained critic's output std is under 0.1;
- the same seed gives the same weight hash.

Under the old default init, the std and trunk-scale checks fail.

## Round samples

Jacky reads these by hand and sends them back for strategy notes. They are not a score.

Every `--sample-every` training rounds (default 20) the trainer writes that round under `tank/v8/exports/samples/rNNNN/`:

- `round.md` — the page to read. The header line names the shell rules, the fire guard, and the wasted-shot charge. A reward-terms line (the same means as the console `reward-terms` line), then three matches. Each match opens with the same board line as the console (`1/boost P1 6 (k0 s0 L3 d0)`) and a tally of `kills`, `deaths`, and `suicides`. Then a table: bot, loadout, place, official points, kills, stars, lives, deaths, suicides, shots, wasted shots, self-hits, ending hp, idle windows, and that seat's training return for the match (all reward terms, undiscounted). Then a per-term table with the same columns as the console `seat-reward` block (`| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |`). Then a short highlight list: kills, deaths (an own-bomb death is marked `own_bomb`, an own-shell death `own_shell`), and the first 8 star pickups.
- `round.json` — the same facts, plus the training seed, the reward mode, the shell rules, the fire guard, and shaping magnitudes, the three-match partition, each match seed, each seat's reward split by term (`terms`) and by part (`parts`, named in `part_terms`), the round's `forfeit_rate` and `round_settings` (star coef, wave, center coef, net-bomb probability, mix, bridge p, seating), the PPO line (`skip` when a net had fewer than two transitions), and the round's learning rate and entropy.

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

- A rival shell that kills credits `killer.kills` and decrements `victim.lives`. Under `--shell-rules v8.2` own shells never resolve against their owner, so a shell cannot be a suicide. Under `platform` (the v8.4 default) a shell that has bounced hits its owner. A death to it is a suicide, marked `own_shell`, with no kill credit, the same as an own bomb.
- A bomb hurts every living tank in the blast, including the owner. If the owner dies, `shooter == victim`: `deaths` and `lives` move, `suicides` increments, and nobody's `kills` moves. A rival caught in that blast is a normal kill for the bomber.
- `shooter is None` is not a production path. That death is marked `unattributed`. It does not count as a suicide.

Each match log line is followed by `mN tally  kills=.. deaths=.. suicides=..`. The line adds `FLAG deaths>kills+suicides` when some death was neither a rival kill nor an own-bomb suicide. A 0-kill wipeout whose tally is `deaths == suicides` is the early-net pathology: the net sat on its own bomb. The same board string and tally are written into `round.md` and `round.json`.

## Match end

A match ends when fewer than two seats still have lives, or when the tick cap is reached. One seat left is the sole survivor. Zero seats left is a same-tick wipe. Either way that tick finalizes the scoreboard: the open dense window closes, and the place bonus is paid, the same as on tick `T`. That short last window is never charged as idle.

Taken-out and the rank forfeit both use the scheduled cap `T` (1200 in a full run and 100 in smoke). An early finish does not rescale those deaths onto the shorter match. Under rank, a seat that is taken out while two others play on pays every scheduled tick left, and the last seat standing is not paid for the ticks the match did not play. A seat that is dead this tick but still has lives left is respawning, and the match continues. Two seats with lives left is still a match.

## Arena and features

Training maps are 21×21. The characters are exactly `. g w s b m`, in that order in the feature one-hot.

- `.` and `g` are passable. `w` blocks hulls, does not block shells, and does not block line of sight. `s`, `b`, and `m` are solid. Out of bounds is steel, and so is any other character.
- The border is steel. `IRON_RING_21` and `generate_arena` are both 4-fold symmetric. The generator is not the official Arena RNG.
- Spawns are `(2, 2)` and its three clockwise rotations, `(18, 2)`, `(18, 18)`, `(2, 18)`. Seat `s` uses index `(s+2) % 4`. The tank stands on the cell center, so the coordinates are `(2.5, 2.5)` and the matching rotations.
- Star sites are the floored center `(10, 10)` plus the axial ring of 3: `(10, 7)`, `(13, 10)`, `(10, 13)`, `(7, 10)`. Under rank, a star spawns at the 50-tick check only while fewer than `stars_per_wave` are live, and only on a site with no live tank, bomb, or pickup on it. The full game keeps one live star, the curriculum up to five, and the bridge steps between them. Pickup needs a stationary tank. Under the v8.2 modes each check adds `stars_per_wave` stars on sites without a pickup, whether or not stars are already live, and a moving tank picks up.
- The network input is 348 floats. The groups, in order, are in [Net inputs](#net-inputs).

The JS encoder used to leave an unknown tile on the mound channel. It now uses steel, matching `encode_obs`.

Shield absorbs up to 2 hits and that absorb is not hull `hp_lost`. Boost moves at 1/2 cell per tick. Under `--shell-rules platform` the skill arms the next shell only: it deals 2 damage, breaks through one brick or mound and destroys it, and stops on the first tank it hits (all three in the TEST replays). Under `v8.2` a pierce shell keeps going through brick, mound, and tanks for the whole 30 ticks, including a point-blank shot, and steel stops it. Shell flight is in [Shell rules](#shell-rules-platform-traces-and-the-simulator). Cloak hides a tank past Chebyshev 1 and drops when that tank fires. Cloak, boost, and pierce last 30 ticks, the same family as the measured shield, and that duration is still an assumption (see [Known simulator deviations](#known-simulator-deviations)). The reward is in [The rank reward](#the-rank-reward) above.

## Known simulator deviations

These differ from the platform page and are not changed by v8.3 or v8.4. None of them changes what a reward term pays for. They change how often the events happen. v8.4's shell fixes, and the other open gaps (decision cadence, commands per tick, vision range, bomb damage, repair, event order, head-on shells), are in [Still different from the platform](#still-different-from-the-platform).

- **Simultaneous kills.** The platform credits every seat that destroys the same target in one tick. The simulator resolves hits in order, so only the first killing hit is credited.
- **Skill durations.** The platform's cloak and boost last 40 ticks and pierce 60. The simulator uses 30 for all three (`CLOAK_TIME`, `BOOST_TIME`, `PIERCE_TIME`).
- **Skill cooldowns.** The platform's cooldowns are per skill: shield 120, boost 100, cloak 140, repair 150, pierce 110. The simulator uses 120 for every skill (`SKILL_CD_MAX`).
- **Cooldowns across a respawn.** The simulator's revive refills ammo and clears the fire and skill cooldowns. The bomb cooldown keeps running while the tank is dead. The platform page does not say which it does.
- **Damage dealt.** The official standings use "total damage dealt". The simulator counts every hit on a rival, shield absorbs and spawn-guard hits included.

## Net inputs

`encode_obs` is the network input: 348 floats, same order as `feature_names()`. Masks are not concatenated onto it. Each row is one purpose group. Position of a star or a rival sits inside that object's slots, not in a separate coordinate block.

| Range | Purpose | Normalization |
| --- | --- | --- |
| 0–0 | Clock | Match tick / 1200. |
| 1–4 | Loadout | One-hot of shield, boost, pierce, cloak. All zero until a free net has chosen. |
| 5–29 | Own position and status | Position and center offset / map size. Hp, lives, ammo, cooldowns, shield, and other buffs / their caps. |
| 30–68 | Rivals | Up to 3, nearest first. Relative position / map size. Hp and buffs / their caps. Empty slots are 0. |
| 69–116 | Pickups | Up to 8 stars, repairs, and ammo, nearest first. Kind one-hot and relative position / map size. |
| 117–158 | Shells | Up to 6, nearest first. Relative position / map size. Heading is −1, 0, or 1. |
| 159–174 | Bombs | Up to 4, nearest first. Relative position / map size. Fuse / 20. |
| 175–324 | Map tiles | 5×5 one-hot channels (floor, grass, water, solid, brick, mound). Off-map is solid. |
| 325–340 | Scoreboard | This table's four seats. Score / 60, lives / 3, alive, and whether the seat is me. |
| 341–347 | Events | 1 if this observation included that event. |

Action masks are four 0/1 vectors beside that input. Move has 5 (wait is always legal; N/E/S/W only onto an open cell). Aim has 8, all legal. Fire has 2 (fire needs ammo and a clear cooldown; with `--fire-guard` it is also off for a steel dud or a bounce-back, given the drawn move and aim). Util has 3: none, skill when its cooldown is 0, bomb when its cooldown is 0 and no bomb is already out. Warm rounds force that bomb bit off for nets 0–7. During the bridge each net seat's match keeps it off with probability `1 − p`. Teachers are not masked that way. The stored PPO mask is the one that was applied.

The trunk is 348 → 256 → 128 (v8.3: 348 → 256 → 256), then six heads: move 5, aim 8, fire 2, util 3, loadout 4 (once per match, free nets only), and a scalar value.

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

AGX takes one JS file with the weights inlined. Since v8.4 the export writes each float32 weight as the shortest decimal that parses back to the same float32 (`float32_decimal` in `export_js.py`), followed by `tank/v8/js_policy.js`. It is not a packed binary. Measured on an untrained net (the digit count is the same order after training):

| Trunk | Parameters | v8.4 JS size | v8.3 JS size (`json.dumps`) |
| --- | ---: | ---: | ---: |
| 128 → 128 | 64,151 | 0.751 MiB | 1.342 MiB |
| **256 → 128 (default)** | 125,207 | 1.454 MiB | 2.61 MiB |
| 256 → 256 (v8.3) | 161,047 | 1.863 MiB | 3.350 MiB |
| 512 → 512 | 453,143 | 5.244 MiB | 9.43 MiB |

Parameters are `h1·349 + h2·(h1 + 1) + 23·(h2 + 1)` at feature width 348 (two hidden layers, six heads), `H² + 373H + 23` for a square trunk. The 4 MiB source limit is no longer the binding one. The binding limit is the 10 CPU seconds per seat, measured in [the size cut](#v84-size-cut-and-the-seat-cpu-budget). The v8.3 encoding was `json.dumps` of the float32 values widened to float64, which prints up to 17 digits a weight. The live tip is 3,488,475 bytes (3.327 MiB, the "3.49" is MB). A trained 256 → 128 smoke `best.js` is 1,527,971 bytes (1.457 MiB).

Changing the trunk changes `best.js`. Run `python3 -m tank.v8.budget --module tank/v8/exports/best.js` on the real export before shipping it.

## Why this schedule

The held league decides which file ships, and it decides that per net. A later PPO update on net 3 cannot replace net 3's `top1.pt`, and it never writes into another net's directory. That is what makes it safe to train the whole 10000. Cosine decay keeps the search at `1e-3` after the curriculum and the late updates near `1e-4`. Entropy stays at `0.01` while the stars are easy, then anneals to `0.001` across the 10000. Both finish because the run always reaches its last full round. The 50 curriculum rounds are the linear ramp, so full round 1 is already at the peak and is not a cold `1e-3` step on random weights. Smoke is too short for that ramp, so its first round stays at the peak. The bridge does not touch the schedule. It moves the game and the reward from the curriculum to the full rules while the learning rate is still near the peak, so the nets adapt to the full game with large steps and finish it with small ones.
