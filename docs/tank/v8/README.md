# Tank v8 — neural self-play

This tree is a separate path from the live rule bot. `tank/runscript.js` is untouched and nothing here is tipped to agx.cool.

v8 is a lockstep simulator of rsi-tank-3.1, a factored decision network, and an exporter that writes one AGX `act(o)` file with the weights inlined. Training is self-play in a league of 10 networks plus two frozen rule bots. The policy is the only decision maker. A NaN or a throw becomes `{commands:[{type:'wait'}]}`.

## One command

From the repo root, on the 4060 box:

```bash
bash tank/v8/run.sh
```

That installs `torch` and runs `python -m tank.v8.train`. With CUDA this is the full loop: 8 rounds, 1200 ticks, league eval, a scripted table of each net against the frozen bots, JS export, and the parity gate. On a machine without CUDA the same command is a smoke loop (2 rounds, 100 ticks) unless you pass `--full`.

The notebook `tank/v8/train_v8.ipynb` is the same loop, Run All from the repo root.

Useful flags:

```bash
bash tank/v8/run.sh --full                 # 8 x 1200 even on CPU
bash tank/v8/run.sh --reward place_only    # ablation
bash tank/v8/run.sh --reward place_jacky   # ablation
python -m tank.v8.calibrate                # reward numbers, no training
python -m unittest tank.v8.tests.test_v8
```

Seed is `20261015` (`--seed` overrides it).

## Reward

Default training reward, match length `T` (1200 in a full run, 100 in smoke):

**Dense**, every `W = 50` ticks, on the windows that close at ticks 50, 100, … and on the final tick if the match length is not a multiple of 50:

```text
+2 × Δstars + 3 × Δkills − 0.5 × hp_lost
```

`hp_lost` is hull points removed inside that window. Shield absorbs add nothing. The killing blow's hull points stay in `hp_lost` (a 3 hp tank that dies in one hit contributes −1.5; a 1 hp tank contributes −0.5). The life counter is a different term.

**Taken-out**, once per death at tick `t`:

```text
−50 × (1 − exp(c × (t/T − 1))) / (1 − exp(−c))    with c = 2
```

`t = 0` is −50. `t = T` is 0. At `t = T/2` the closed form is about **−36.55**. An earlier note said the middle was about −31. That figure does not match `c = 2` (`c ≈ 1` would). Training keeps `c = 2` and the closed form.

**Place**, on the final tick only, by the official score `3×kills + 2×stars + 2×lives`:

| Place | Default | `place_jacky` ablation |
| --- | ---: | ---: |
| 1st | +50 | +100 |
| 2nd | 0 | −20 |
| 3rd | −40 | −80 |
| 4th | −60 | −100 |

Ties break by kills, then stars, then lives, then fewer deaths, then lower seat index.

Lives still move the official score, so they still move place. They are not subtracted again inside the dense window. A scripted check (`python -m tank.v8.calibrate`) kills seat 0 for 3 hull points at tick 10 of a 100-tick match:

| Mode | Seat 0 total | Split |
| --- | ---: | --- |
| default | −109.7673 | taken-out −48.2673 + dense −1.50 + place −60 |
| default, 1 hp chip, no death | +49.50 | dense −0.50 + place +50 |
| `place_only` | −60 | place only |
| `place_jacky` | −100 | place only |

Charging the lost life a second time (the official 2 life-points, or 1 life) would move the default kill total off that split. The unit test `test_kill_does_not_charge_the_life_in_the_dense_window` locks the split. Hull loss is applied once: the window that closes at tick 50 consumes it, and the window at tick 100 does not replay it.

Ablations, `--reward`:

- `place_only` — the +50 / 0 / −40 / −60 table only
- `place_jacky` — the +100 / −20 / −80 / −100 table only

## League

Twelve seats. Each round shuffles them into three matches of four.

| Slot | Who | Loadout |
| --- | --- | --- |
| 0–3 | networks, one locked loadout each | shield, boost, pierce, cloak |
| 4–9 | networks, loadout head sampled once per match | one of those four |
| 10 | frozen `tank/v8/frozen/v5.js` | shield (agx version 5 star-farm) |
| 11 | frozen `tank/v8/frozen/v6.js` | shield (agx version 6 low-hp D1–D5) |

Slot 10 is blob `847ca076f91201ce2d027fda0edeefc7f5dca1af` from commit `a8f39f54b89b13abf9d84cfbb7949ffca04092fa`. Slot 11 is blob `11fd023abc580c6b5b2f3596857c3ea98fdc1484` from commit `3c5a8fb880395a6585b9bbd3fec49919831a62a6`. File hashes and the check commands are in `docs/tank/v8/frozen.md`. `tank/runscript.js` on this branch is not those files and is not modified.

Locked nets ignore the loadout head. Free nets see a feature vector with the skill one-hot empty, sample once, then play that skill for the match. Export bakes one legal string into each JS file (the locked skill, or the greedy loadout head on a zero vector for a free net).

## Network and actions

Trunk: two ReLU layers, width 128 by default. Factored categorical heads:

| Head | Values |
| --- | --- |
| move | wait, face north, east, south, west, then one `go` when the cell is legal |
| aim | turret 0..7, emitted when it changes |
| fire | no, yes (only with ammo and `fireCd` clear) |
| util | none, skill, bomb |
| loadout | shield, boost, pierce, cloak (free nets, once per match) |
| value | critic |

Illegal logits are set to −1e9. Training samples. Export is greedy argmax. Log probability is the sum of the four decision heads. PPO, γ = 0.999 per tick inside a decision interval, λ = 0.95, clip 0.2. The place bonus lands on the final tick, inside whichever decision interval covers that tick.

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

`tank/v8/sim.py` steps one match. The trainer runs three matches lockstep and batches the policy forward on CUDA when it is present. Movement, shots, and the rule bots stay in Python / Node. That is the honest 4060 split: the MLP and PPO update are the GPU part; the tick loop is not a CUDA kernel.

Trace-backed (see `docs/tank/v8/data_manifest.json`, blobs on `main`):

- Map 21, 1200 ticks, 3 lives, hp 3, ammo 4, fire cooldown 5, reload 12, skill cooldown 120
- Normal speed 1/3 cell per tick, boost 1/2, stored as 2 and 3 cell-sixths
- Shells move one Chebyshev cell per tick and deal 1 hull damage
- Shield 30 ticks, shield hp 2, absorb 1, and that absorb is not hull `hp_lost`
- Spawn guard 20, first observation after respawn reads 19; respawn delay 30
- Stars at tick % 50 == 0, one live star, one of the five sites (center plus the axial ring)
- Supplies at tick % 150 == 75, ammo then repair, and a kind does not respawn while that kind is still on the map
- Repair pickup is +1 hp
- Score field is `3k + 2s + 2L`
- Spawns: seat `s` uses index `(s+2)%4` of `(2.5,2.5), (18.5,2.5), (18.5,18.5), (2.5,18.5)`; hull `(index+1)%4`; turret `hull*2+1`
- No spawn guard on the opening spawn, only after a death
- Decision observations are the start of the tick, which is the end of the previous tick (a skill cast this tick is already counted down once on the next decision)

`IRON_RING_21` is the static map from replay `8f76e226` (铁环-21). It is 4-fold symmetric, and so is `generate_arena(seed)`. The official Arena RNG is not in this repo, so a generated map will not match a live seed cell for cell. Calibrate movement and combat on `iron`. `python -m tank.v8.calibrate` prints the reward split. `python -m unittest tank.v8.tests.test_v8` checks speeds, the illegal `go`, the star wave, reload, respawn, and the JS parity.

## Weights hash

After a run, `tank/v8/exports/summary.json` lists each net. The hash is SHA-256 over `state_dict` order of the parameter name (UTF-8) followed by the little-endian float32 bytes of that tensor. The same function is `tank.v8.model.weights_sha256`. A smoke hash and a full-run hash differ; both use this procedure. The JS file embeds the same float32 values as JSON, so the forward pass can be checked without loading a sidecar at match time.

`act` reads every pre-activation, hidden unit, and logit with `Number.isFinite`. A NaN or an infinity in `fc1` / `fc2` (including a bias of NaN or −Infinity) and a layer shape that does not match its weight, bias, and input all return `{commands:[{type:'wait'}]}` before any aim or move is decoded. ReLU does not map those values to 0. Compiling the inlined file the first time takes about 13–16 ms; that is the parse cost, not a bad plan.

Parity gate, fail the process on a miss:

- JS `encodeObs` vs `encode_obs`, max abs ≤ 1e-9
- JS `forwardNet` vs a float64 PyTorch forward, max abs ≤ 1e-5, including the loadout head

## What a 4060 run costs

Policy width 128 and feature width 348 are small next to the tick loop. CUDA speeds the batched forward and the PPO update. The three matches, and the Node processes for v5 and v6, stay on CPU.

Full default is 8 rounds × 1200 ticks × 3 matches, then 3 greedy eval rounds, then 10 scripted tables (each net once with v5 and v6). Each scripted call still plays the other two matches in that partition; only the first match is recorded as the v5/v6 table. Smoke is 2 rounds × 100 ticks plus one greedy round and one scripted table.

On this CPU sandbox (no CUDA, torch 2.14) the smoke training rounds took 0.35s and 0.33s. Feature parity was 0. Forward parity was 1.1e-16. The best smoke net was `net_03` (cloak). Its parameter hash is `2544bdb078c75da5e5cfe234c8b5f97a132b6f757e68500f4366bec5ea2f9a30`. The exported file `tank/v8/exports/best.js` hashes to `1e13d54094413d51276fea08cb25020695512da9d841c27f02b68c2e2cb4fcf8`. Those digests are the 2×100 smoke, not a 1200-tick run.

Training env-steps scale by `(8/2) × (1200/100) = 48`. At this per-tick cost the full train plus the greedy eval and the ten scripted partitions is on the order of one to two minutes of CPU simulation. The 4060 runs that same tick loop on CPU and moves the MLP and the PPO update onto CUDA. The network is width 128 on a 348-vector, so the GPU share is the small part of the wall clock.

## Assumptions still open

Tagged `ASSUME` in `tank/v8/constants.py`. They are implemented and tested, and they are not an AD lock:

- Cloak, boost, and pierce last 30 ticks, the same family as the measured shield
- Bomb cooldown is 40; fuse starts at 20 (the place-tick observation in the v3 trace read 19 after the end-of-tick decrement)
- An ammo crate fills the rack to 4. The traces did not separate a crate from the +1 reload tick
- Pierce shells damage brick and mound and keep going, including through tanks; steel stops them
- Ricochet is a 180° reverse, at most 2 bounces, then the shell dies
- Spawn guard is damage immunity
- Own shells do not hit the owner; own bombs do
- Shells expire after 24 cells
- One star per wave, not five at once
- The local arena generator is symmetric and seeded, and it is not the official Arena RNG

## PA checklist

- Sim, train, export, and `tank/v8/train_v8.ipynb`
- Feature and action schema above, plus the `act(o)` / `onIdle(me, rivals, game)` contract and the raw observation fields
- Loadouts: shield, boost, pierce, cloak
- Default reward and the two place-only ablations
- League: 10 nets + frozen v5/v6
- Data manifest with JSONL hashes: `docs/tank/v8/data_manifest.json`
- Seed `20261015`
- Weights hash procedure above; the run writes the digests
- Holdout parity and league eval against v5 and v6, printed in `summary.json`
- AGX drop-in: `tank/v8/exports/best.js` and `net_00.js` … `net_09.js`, weights inline, legal commands only
