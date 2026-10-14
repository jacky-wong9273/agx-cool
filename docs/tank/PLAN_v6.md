# Multiplayer Tank Battle — PLAN v6 (shield star-farm)

Tank only. Poker stays in `docs/poker/`. Status: **plan for Expert + AD review**. The code lands on the same branch after this file. Nothing here is on `main` or posted to agx.cool.

- **Replaces:** H1.0.z cloak Ambush (agx version 4, `21f256bdaac2`). Cloak is retired.
- **Inputs:** PR #18 v4 traces (`docs/tank/traces/2026-10-14_v4_*`), the v3 traces indexed in `docs/tank/REPORT.md`, the Tank Expert + AD LEARN on v4, the `rsi-tank-3.1` rules text served by `GET /api/v1/games`, and **22 unique full replays**: our 15 most recent ranked matches (all four v4 matches, nine v3, two v2) plus 7 public matches with leaderboard top-5 players. 88 tank-seats in total. Job ids are listed in §9.

## 1. Evidence

### 1.1 Version 4 (cloak) missed on every gate that matters

From PR #18 (4 matches): early `died` **3/4**, stars **0, 1, 0, 2** (median 0.5), wait **72.3%**, idle ≥ 50 ticks with lives on **3/4**, place **4, 4, 4, 2** (median 4), faults 0, grass 58.8%. The replays add:

- **One shot fired in four matches, zero kills.** Shell `hit` events with our seat as the target: **29** (6 + 9 + 10 + 4). The Expert LEARN counts 18; the two counts come from different sources and both say the same thing: we absorbed fire and never returned it.
- **Six deaths.** One on star cell (7,10) to a shield farmer (`0695cb8f` t127). **Four to boost hunters out at center distance 5–8**, in the dens and on the spawn side (`894c5034` t187, t270, t475; `a7b93bc7` t243). One at center distance 4 (`a7b93bc7` t531). The Expert LEARN reads 7 of 8 deaths as star-cell or route deaths. By cell, our deaths were mostly a passive tank caught in the outer ring by a hunter. The cure is the same either way: live in the middle, shoot back, and keep the shield for contact.
- **Winners won on stars.** `894c5034`: shield seat 3, 17 stars, 44 points. `0695cb8f`: two shield seats, 12 and 10 stars. `a7b93bc7`: shield seat 3, 8 stars. The only boost win (`2a003634`, 4 kills, 16 points) came in a match where nobody farmed and stars sat a median 137 ticks before pickup.

### 1.2 What the field does (22 replays, 88 seats)

| Fact | Value | Source |
| --- | --- | --- |
| Loadout share | shield **78/88**, cloak 5, boost 4, repair 1 | replay `roster[].skill` |
| Stars spawned per match | median **23** (7–24) | replay `pickups` |
| Winner's stars | median **10.5** (2–19) | final frame |
| Winner time within Chebyshev 3 of center | 31–89% of alive ticks (median 68%) | frames |
| Winner shots per match | 25–74, hit rate 24–55% | `shot` / `hit` events |
| Winners with a death before tick 400 | **13 of 22** | `kill` events |
| Deaths within Chebyshev 3 of center | 150 of 199 (75%) | `kill` events |

Our shield versions 2 and 3 sat at mean center distance 4.2–6.5 and fired 10–37 shots. Winners sat at a mean center distance of 2.0–5.2 (median 3.0) and fired 25–74.

### 1.3 Mechanics measured from the replays

- **Star spawn.** Only on ticks with `tick % 50 === 0`, only when no star is on the field, always on one of the five sites: floored center `(10,10)` and the axial ring of 3: `(10,7)`, `(13,10)`, `(10,13)`, `(7,10)` (`map.star_sites` in every replay). In contested matches the pickup comes a median 16–21 ticks after spawn, and the tank nearest the star at spawn wins it **28 of 44** times.
- **Pickup does not need a stop.** All **445/445** star pickups in the 22 replays fired on the tick the tank reached the cell center. **37/445** collectors kept moving on the next tick. In the four v4 replays there is no tick where a tank sat on a live star center without collecting it.
- **Speed.** Every non-boost tank moves exactly **1/3 cell per tick** while moving: the fastest of **78,128** two-tick windows is 0.3335. Boosted tanks move **1/2** (58.3% of 763 boosted two-tick windows exceed 0.40). Averaged over idle ticks the field shows 0.16–0.26 cells per tick; that is where "about 1/6" comes from, and it is not the moving speed.
- **Rival fields.** `rivals[]` rows carry `seat, x, y, cell, moving, hull, turret, hp, effects`. **No loadout.** `effects` does show live `boost`, `shield`, and `spawn_guard` buffs (counts seen in our observations: 58, 192, 34).
- **Shield.** `skill_cd` reads 118 one tick after a cast: the 120-tick cooldown starts at the cast, so uptime is at most 30 of every 120 ticks. Winners cast 5.7 shields per match; 63% of their casts absorbed damage; 85% were cast before any hit in the previous 10 ticks.
- **Shells and tiles.** Axis shells stop at the first `b`, `m`, or `s`. Diagonal shells stop at `b`/`m` and ricochet off `s` (at most twice). A diagonal step passes a corner where **one** orthogonal neighbour is solid (539 observed passes); a corner with **both** solid was passed once in 2,563 diagonal steps, so it is treated as blocked. Shells cross water (192 observed) and grass (756 observed).
- **Hit rate** (3,069 shots with a rival on the ray at fire time):

  | Target at fire time | ≤ 2 cells | 3–4 | 5–6 | 7+ |
  | --- | ---: | ---: | ---: | ---: |
  | axis, stationary | 61% | 26% | 10% | 11% |
  | axis, moving along the line | 57% | 48% | 22% | 12% |
  | axis, moving across | 31% | 18% | 5% | 6% |
  | diagonal, stationary | 58% | 37% | 50% | — |
  | diagonal, moving across | 37% | 35% | 25% | 18% |

- **Supplies.** Ammo and repair groups spawn at `tick % 150 === 75` (204 ammo and 164 repair spawns, all on that phase).

## 2. Hypothesis

A shield tank that lives inside Chebyshev 2 of the center, reaches each new star first, shoots every rival that stands on a clear line close enough to hit, and spends its shield on contact will collect a winner's share of the ~23 stars and take kills off the farmers it fights. Score = 3 × kills + 2 × stars + 2 × lives left. Eight stars and two kills with one life lost is 26 points, which would have placed first or second in 20 of the 22 replays.

## 3. Algorithm

Entry is the official kit: `act(o)` → `onIdle(me, rivals, game)`. `LOADOUT = 'shield'`. The decision runs top to bottom and stops at the first branch that queues commands.

### 3.1 Star-farm loop (Expert point 1)

1. **Live star:** path to it by BFS over passable cells (`.` and `g`). Cost is 3 ticks per cell plus 1 tick per 90° turn, so the route with fewer turns wins a tie. Cells holding a rival, a bomb, or a bomb's cross are blocked. The tank **drives through** the star cell: the pickup fires on arrival (§1.3).
2. **No live star:** go to the staging cell and wait there for the next `tick % 50 === 0`. The staging cell is the passable cell within Chebyshev 1 of center with the smallest sum of turn-weighted distances to the five sites. It is rebuilt whenever the map changes.
3. **Queue length:** at most 2 cells per call while any rival is visible, at most 4 when none is. Short queues keep the tank reacting to shells and shots between pickups.
4. **Abort:** only for a boost hunter (§3.3) within Chebyshev 2. Then the star route stops, the shield goes up if ready, the hunter is shot if it is on a clear line, and otherwise the tank steps to a neighbour cell the hunter has no clear line to.
5. **hp ≤ 1 with the shield down:** the star still wins if we are strictly nearest to it. Otherwise wait out the cooldown (§3.5).

### 3.2 Fire rule and line-of-fire walk (Expert point 2, AD item 2)

**Line-of-fire walk.** From our cell `A` to a rival cell `B`, on the kit-cached map (`o.map` is re-read whenever the engine sends it after terrain changes):

1. `B − A` must be axis-aligned or exactly diagonal (`|dx| === |dy|`), and `A ≠ B`.
2. Walk one cell at a time from `A` toward `B`. Each cell strictly between them must not be `s`, `b`, or `m`.
3. On a diagonal step from `(x, y)` to `(x + sx, y + sy)`, the step is blocked if **both** `(x + sx, y)` and `(x, y + sy)` are `s`, `b`, or `m`.
4. `.`, `g`, and `w` never block a shell.
5. Range is at most 8 cells; rivals farther away are not visible anyway.

**Fire.** With `fireCd === 0` and `ammo ≥ 1`, shoot the best visible rival that has a clear line and passes the hit filter:

- not `spawn_guard` (respawn-invulnerable);
- distance ≤ 2: always; distance 3–4: unless it is moving across an axis line; distance 5–6: only if stationary on a diagonal, or stationary on an axis with `hp ≤ 1`.

Priority: lowest `hp`, then no live `shield`, then shortest distance. Rivals with `hp ≤ 2` are fired on as soon as the filter passes. Full-health rivals (`hp === 3`) are fired on only when `ammo ≥ 2`, so the last shell is kept for a finish. Aim is `me.aim(dir)` only when the turret is not already on `dir`; then `me.fire()`. Turret commands queue ahead of the hull, so the tank shoots on the move. Between shots the turret is pre-aimed at the nearest visible rival, or at center from the staging cell.

### 3.3 Boost-hunter detection (AD item 1)

`rivals[]` has no loadout (§1.3). A rival seat is tagged **boost hunter** for the rest of the match when either:

- `effects.boost` is present on any sighting; or
- between two sightings of the same seat with `2 ≤ Δtick ≤ 12`, the Manhattan displacement of `(x, y)` divided by `Δtick` is **> 0.40 cells per tick**, and the seat's lives did not change in between (`game.scoreboard`) and neither sighting has `spawn_guard` (a respawn teleports the tank).

0.40 sits between the measured 1/3 (every non-boost tank, max 0.3335) and the boosted 1/2. On the replays it has **zero false positives** in 78,128 non-boost two-tick windows and fires on 58% of boosted two-tick windows (17–37% over 6–10 tick windows, since boosted tanks also turn and stop). One boosted sighting is enough because the tag is sticky.

**Early game:** before tick 150, cells within Chebyshev 3 of a tagged hunter cost +6 in the star route, and the tank does not step toward a hunter it cannot shoot.

### 3.4 Shield timing (AD item 3)

Cast `me.useSkill()` when `skillCd === 0`, the shield is not up, and any of:

1. a visible shell will cross our cell within 3 ticks and the tank cannot step off its line in time;
2. a visible rival (not respawn-guarded) has a clear line to us within 5 cells;
3. we are on, or one cell from, a live star and any rival is within 5 cells;
4. a boost hunter is within 2 cells.

No cast with no rival visible: the 120-tick cooldown starts at the cast (§1.3), so an empty cast costs a full cycle. This keeps the Expert's "cast on arrival" for the contested arrivals (condition 3) and spends the rest on contact, the way winners did (63% of their casts absorbed damage).

### 3.5 Grass, anti-idle, supplies

- **Grass is not a home.** The only grass branch: `hp ≤ 1`, shield on cooldown, and no star we are strictly nearest to. Then go to the nearest grass cell within Chebyshev 5 of center that no visible rival has a clear line to, and wait until the shield is ready.
- **Anti-idle, 30 ticks:** if our cell has not changed for 30 ticks while `lives ≥ 1`, the next call must move (staging cell, then a star site in rotation). Waiting on the staging cell for the next spawn counts only up to the spawn tick.
- **Repair kit:** `hp ≤ 2` and a kit within 6 route steps with no live star nearer. **Ammo crate:** `ammo ≤ 1` and a crate within 6 steps.
- **Dodge:** a shell that will cross our cell within 3 ticks and a perpendicular neighbour we can enter without a turn → step off. Otherwise the shield rule above.

### 3.6 Safety and resource limits (AD hard blocks)

- `onIdle` body runs inside `try/catch`; on any exception the call queues `wait(1)` only. No uncaught throw reaches the kit.
- A local command counter stops queueing at 14 commands, under the kit's 16.
- `loadout` only on `o.first` (the kit already does this). No extra fields in the return.
- `go` never targets a rival cell, a bomb cell, water, or a solid tile. Turret `aim` only with `dir` in 0..7; hull `face` only with 0..3.
- CPU: one BFS of at most 441 cells per call, one line walk per visible rival, one shell scan. Target **< 2 ms per call** locally; about 400–600 calls per match is about 1 s against the 10 s per-seat budget (§ Limits in `rsi-tank-3.1`), leaving room for the 1.5× load factor.
- Source stays well under 4 MiB (target < 40 KB).
- Per-match state resets when `tick` goes backwards or `o.first` is true.

## 4. Deviations from Expert / AD notes, with the data

| Note | This plan | Data |
| --- | --- | --- |
| "Stand still to pick up" | Drive through the star cell; stop only on the staging cell | 445/445 pickups on the arrival tick, 37/445 while still moving (§1.3) |
| Boost tag at "> 1 cell per tick", then "about 1.5× the ~1/6 base" | Tag at **> 0.40 cells per tick** or `effects.boost` | Moving speed is 1/3 for every non-boost tank (max 0.3335 over 78,128 windows); boost is 1/2. 1 cell/tick never fires. 1.5 × 1/6 = 0.25 is the median 4-tick speed of an ordinary shield tank and would tag almost everyone (§1.3) |
| "Fire whenever there is a clear line to a rival with hp ≤ 2" | Fire at hp ≤ 2 as soon as the hit filter passes; also at hp 3 when `ammo ≥ 2` | A fresh rival has 3 hp, so hp ≤ 2 alone means we never open a fight; v4 fired once and scored 0 kills. Winners fire 25–74 shots per match. Ammo regenerates 1 per 12 ticks, so a full magazine wastes regen |
| "Cast shield on arrival when off cooldown" | Cast on contested arrival, on contact, or on an unavoidable shell; never with no rival visible | Cooldown starts at the cast (`skill_cd` 118 a tick later); winners' casts were 85% pre-contact and 63% absorbed damage (§1.3) |
| "7 of 8 deaths near star cells or on the routes" | Same remedy, different emphasis: hunters in the outer ring | Our 6 v4 deaths by cell: 1 on a star cell, 4 to boost hunters at center distance 5–8, 1 at distance 4 (§1.1) |
| Early-death gate ≤ 1/4 | Kept as a target; see open question 1 | 13 of 22 replay winners died before tick 400 |

## 5. Gates and expected metrics

| Gate (Expert) | Bar | v4 | v6 expected |
| --- | --- | --- | --- |
| Early `died` (tick < 400) | ≤ 1/4 matches | 3/4 | 1–2 of 4 (see open question 1) |
| Stars | median ≥ 3, stretch ≥ 6 | 0.5 | **6–9** |
| Wait-only decisions | ≤ 45% | 72.3% | **20–35%** |
| Idle span ≥ 50 ticks with lives | none | 3/4 | **none** (30-tick anti-idle) |
| Place | median ≤ 2 | 4 | **2** |
| Faults | 0 | 0/1182 | **0** |
| Fire actions (AD smoke) | > 0 in every replay | 1 in 4 matches | **25–45 per match** |
| Grass | not a gate | 58.8% | < 10% |

## 6. Risks

- **Everyone else farms the middle too** (78/88 shield). The center is where 75% of deaths happen. v6 has to win those fights; the fire filter, shield timing, and hp ≤ 1 cooldown wait are the levers.
- **Hunters.** A boost tank closes at 1/2 cell per tick. Running does not work; the plan answers with shield + shot.
- **Simulator fidelity.** The local engine is rebuilt from the rules text and calibrated on these replays. It is good enough to catch faults, idling, and missing fire, not to promise a placement.
- **Queue length vs. reaction.** Short queues mean more `act` calls (CPU) and more decisions to log. The CPU estimate above still leaves a large margin.

## 7. Test plan (before any post)

1. **Local engine** (`tank/sim/`): rules from `rsi-tank-3.1` (3 ticks per cell, 2 boosted; 1 hull + 1 turret command per tick; shells 1 cell per tick; terrain durability; vision 8 cells with grass and cloak rules; skills with cooldowns; bombs; stars every 50 ticks on the five sites; supplies at `tick % 150 === 75`; respawn 30 + 20 guarded; score and placing), run on the 24 real maps from the replays.
2. **Opponents:** the four official baselines (`controller` shield, `ambusher` cloak, `sniper` pierce, `rusher` boost), version 4 cloak, and version 3 shield.
3. **Asserts per match:** faults 0, `fire` commands > 0, no exception, every command shape valid, per-call CPU < 5 ms (max) and total < 3 s.
4. **Report:** stars, kills, early deaths, wait share, longest idle span, place, versus the same opponents playing version 4.

## 8. Open questions for the Expert and AD

1. Early-death gate: 13 of 22 replay winners died before tick 400. Keep ≤ 1/4 as a hard gate, or gate on stars + place and track early deaths as a warning?
2. Confirm driving through star cells instead of stopping (445/445 pickups on arrival).
3. Confirm firing at full-health rivals when `ammo ≥ 2`.
4. Confirm the 0.40 cells-per-tick boost threshold.
5. Bombs: v6 does not lay bombs. Winners rarely did. Keep it that way for this cut?

## 9. Replays used

- Our ranked matches: v4 `0695cb8f`, `a7b93bc7`, `894c5034`, `2a003634` (files in `docs/tank/traces/2026-10-14_v4_*`); v3 `981c2747`, `37ca2f2d`, `46a9f4fd`, `74c97acb`, `dff2a5f0`, `8f76e226`, `f7e29dc2`, `7b9315ca`, `085e7fd3`; v2 `9d427933`, `6a133dcf`.
- Public matches with leaderboard top-5 players: `7fc859a7`, `6ad18cf2`, `b0837ff1` (Anoxia D, #1), `0b639d1b`, `c297f4cb`, `a04f3b68`, `4307202c`.
- Source: `GET /api/v1/jobs/{job_id}/replay.json` (public replay; frames carry every tank's state per tick, events carry shots, hits, pickups, kills, and skills).
