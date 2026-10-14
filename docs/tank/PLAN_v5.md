# Multiplayer Tank Battle — PLAN v5 (shield star-farm)

> **This plan shipped as tank v5; numbering corrected 2026-10-14.** It was written under the name PLAN v6. agx.cool version is **5** (not 6): code_hash `20c1914c63ea`, `version_id` `919100d1-db56-426f-9aa9-2bb51194528a`, SHA `a8f39f54`, recorded on PR #20 in `docs/MAINLOG.md` and `docs/tank/REPORT.md` (`cursor/tank-v6-feedback-tip-e377`). Trace filenames stay `docs/tank/traces/2026-10-14_v6_*`. The low-hp build is doc **v6** in `PLAN_v6.md` and is not posted. Body text below still says "v6" where that was the name on the day it was written.

Tank only. Poker stays in `docs/poker/`. Status: **approved by the Tank Expert + AD (no blocks); implemented on the PR #19 branch and posted as agx version 5**. The review answers and how each risk was handled are in §10. Git `main` was not updated.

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

A shield tank that stages at Chebyshev 2–3 of the center, reaches each new star first, shoots every rival that stands on a clear line close enough to hit, and spends its shield on contact will collect a winner's share of the ~23 stars and take kills off the farmers it fights. Score = 3 × kills + 2 × stars + 2 × lives left. Eight stars and two kills with one life lost is 26 points, which would have placed first or second in 20 of the 22 replays.

## 3. Algorithm

Entry is the official kit: `act(o)` → `onIdle(me, rivals, game)`. `LOADOUT = 'shield'`. The decision runs top to bottom and stops at the first branch that queues commands.

### 3.1 Star-farm loop (Expert point 1)

1. **Live star:** path to it by BFS over passable cells (`.` and `g`). Cost is 3 ticks per cell plus 1 tick per 90° turn, so the route with fewer turns wins a tie. Cells holding a rival, a bomb, or a bomb's cross are blocked. The tank **drives through** the star cell: the pickup fires on arrival (§1.3).
2. **No live star:** go to a staging cell and wait there for the next `tick % 50 === 0`. The two staging cells are the passable cells at Chebyshev **2–3** of center with the smallest summed walk to the five sites; fewer open shell lanes break ties (review risk 1, §10). They are rebuilt whenever the map changes.
3. **Queue length:** 1 cell per call while any rival is visible, 2 when none is. One cell per call raised shots per match from about 12 to about 30 in the local engine, because the turret decides after every move.
4. **Abort:** only for a boost hunter (§3.3) within Chebyshev 2. Then the star route stops, the shield goes up if ready, the hunter is shot if it is on a clear line, and otherwise the tank steps to a neighbour cell the hunter has no clear line to.
5. **hp ≤ 1 with the shield down:** the star is taken only if we reach it strictly first **and** no visible rival has a clear line onto the star cell (review risk 2). Otherwise wait out the cooldown (§3.5).

### 3.2 Fire rule and line-of-fire walk (Expert point 2, AD item 2)

**Line-of-fire walk.** From our cell `A` to a rival cell `B`, on the kit-cached map (`o.map` is re-read whenever the engine sends it after terrain changes):

1. `B − A` must be axis-aligned or exactly diagonal (`|dx| === |dy|`), and `A ≠ B`.
2. Walk one cell at a time from `A` toward `B`. Each cell strictly between them must not be `s`, `b`, or `m`.
3. On a diagonal step from `(x, y)` to `(x + sx, y + sy)`, the step is blocked if **both** `(x + sx, y)` and `(x, y + sy)` are `s`, `b`, or `m`.
4. `.`, `g`, and `w` never block a shell.
5. Range is at most 8 cells; rivals farther away are not visible anyway.

**Fire.** With `fireCd ≤ 1` (the aim takes the first tick) and `ammo ≥ 1`, shoot the best visible rival that has a clear line and passes the hit filter:

- not `spawn_guard` (respawn-invulnerable);
- full-health rivals (`hp === 3`) only when `ammo ≥ 2`, so the last shell is kept for a finish;
- the hit chance from the §1.3 table, looked up by line type, the rival's own `moving` flag and `hull` against our line, and range, must reach a floor that depends on rounds in the magazine: 0.30 at 1, 0.18 at 2, 0.10 at 3, 0 at 4 (a full magazine wastes regen). The floor is 0.1 lower for an `hp ≤ 1` target.

Priority: lowest `hp`, then highest hit chance, then no live `shield`. Aim is `me.aim(dir)` only when the turret is not already on `dir`; then `me.fire()`. Turret commands queue ahead of the hull, so the tank shoots on the move (replay shots fired on the move hit 32–36% against 41% standing). With no shot, the turret is pre-aimed at the nearest visible rival, or at center from the staging cell.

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
4. a boost hunter is within 2 cells;
5. our hp ≤ 2 and a rival is within 6 cells.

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
| Early `died` (tick < 400) | **warning only** (review), target ≤ 1/4 | 3/4 | 1–2 of 4 |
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

## 8. Open questions for the Expert and AD (answered in §10)

1. Early-death gate: 13 of 22 replay winners died before tick 400. Keep ≤ 1/4 as a hard gate, or gate on stars + place and track early deaths as a warning?
2. Confirm driving through star cells instead of stopping (445/445 pickups on arrival).
3. Confirm firing at full-health rivals when `ammo ≥ 2`.
4. Confirm the 0.40 cells-per-tick boost threshold.
5. Bombs: v6 does not lay bombs. Winners rarely did. Keep it that way for this cut?

## 9. Replays used

- Our ranked matches: v4 `0695cb8f`, `a7b93bc7`, `894c5034`, `2a003634` (files in `docs/tank/traces/2026-10-14_v4_*`); v3 `981c2747`, `37ca2f2d`, `46a9f4fd`, `74c97acb`, `dff2a5f0`, `8f76e226`, `f7e29dc2`, `7b9315ca`, `085e7fd3`; v2 `9d427933`, `6a133dcf`.
- Public matches with leaderboard top-5 players: `7fc859a7`, `6ad18cf2`, `b0837ff1` (Anoxia D, #1), `0b639d1b`, `c297f4cb`, `a04f3b68`, `4307202c`.
- Source: `GET /api/v1/jobs/{job_id}/replay.json` (public replay; frames carry every tank's state per tick, events carry shots, hits, pickups, kills, and skills).

## 10. Review outcome (Tank Expert + AD) and how each item was handled

**Answers:** (1) early deaths are a warning; stars and place are the hard gates. (2) Drive through star cells. (3) Fire at full-health rivals when `ammo ≥ 2`. (4) Boost tag at 0.40 cells per tick or `effects.boost`. (5) No bombs this cut. All five are in the code.

**Risks raised by the reviewers:**

| Risk | Decision | Evidence (local engine, 192 paired matches per lineup, seeds 11 and 23) |
| --- | --- | --- |
| Staging within Chebyshev 1 sits where 75% of deaths happen; hold at 2–3 behind cover | **Adopted.** `STAGE_RING = [2, 3]`, fewer open lanes break ties | Ring vs core wins: 70 vs 52 in the mirror (about 2.8 SD), 84 vs 76 against the baselines, 40 vs 49 against three controllers (within noise). The mirror is the closest proxy for a field that is 89% shield farmers |
| hp ≤ 1 star exception needs a check that nobody has a line onto the star | **Adopted** (§3.1 item 5) | Rule from the review; no A/B needed |
| Add a mirror test, v6 against three copies of v6 | **Adopted** in the smoke (8 maps, hard asserts) and the runner | 4 × v6: 0 faults, longest idle 32 ticks, every seat fires. As hero against three v6 copies on seed 31: 21/96 wins, place mean 2.55 |

**AD hard checks**, all asserted by `node tank/sim/smoke.js tank/runscript.js <training.jsonl…>`:

- State persists across calls and resets on `o.first` or a backwards tick: a boost tag set at tick 40 still holds at tick 240; `o.first` clears it; a tick going backwards clears it. `o.first` does not reach `onIdle`, so a hook on `TankKit.step` after the unchanged kit block does the reset.
- Missing assumed fields skip the rule: no lives on the scoreboard disables the speed tag; shells without a finite position or a 0..7 direction, bombs and pickups without coordinates are ignored. Zero exceptions on the malformed sequence.
- Exceptions are counted (`caught`) and the smoke fails on any: 0 over 10,479 recorded observations.
- The hit filter reads the rival's `moving` flag and `hull` against our line, not inferred motion.
- §3.6 guards: `try/catch`, 14-command cap, `left`/`right` turns, aim 0..7, source 24 KB. Per-call CPU p99 1.14 ms on recorded observations, max 2.42 ms; in the four-bot engine p99 1.4–1.8 ms with rare spikes to about 6 ms, and about 60–85 ms CPU per match against the 10 s budget.

**What the local engine says about the gates** (seed 31, 96 matches per lineup, details in `docs/tank/REPORT.md`): stars median 3–8 (meets ≥ 3; ≥ 6 only against the weaker lineups); place median 2 against the baselines and against v4 + v3 + controller, 3 against three controllers and 2.5 in the mirror; wait 11–18%; longest idle 32–34 ticks; fire in every match; faults 0. v6 is at parity with the platform's own controller and with itself, not ahead. Live place median ≤ 2 is therefore the gate most at risk.
