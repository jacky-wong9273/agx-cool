# Multiplayer Tank Battle — model

Competition: `tank-3-melee` · id `4e549814-238e-529f-a048-6dc71fadd109` · rules `rsi-tank-3.1`  
Shipping runscript: `tank/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model

- **Status:** **v6 shield star-farm**, live as agx version **5** (`20c1914c63ea`, `version_id` `919100d1-db56-426f-9aa9-2bb51194528a`). Source is `tank/runscript.js` at `a8f39f54b89b13abf9d84cfbb7949ffca04092fa`, byte-identical to `a724e25f771563fefe360e0ef0ba4116740a83a7`. Git `main` is unchanged. This docs cut does not edit the runscript; the file on `dev` stays the cloak candidate until the v6 code lands. Poker was not posted (live poker remains version 5, `4a0008f6fca3`). First three ranked rounds: hard-gate **PASS**. Early-death warning **2/3**. Plan: `docs/tank/PLAN_v6.md` on PR #19.
- **Why:** Version 4 cloak fired once in four matches, scored 0 kills and 0.5 median stars, and placed 4th three times. In 22 full replays (88 seats), shield is 78/88 of the field and winners take a median of 10.5 of about 23 stars per match while living near the center. Stars spawn only on `tick % 50 === 0`, one at a time, on the five sites.
- **Hypothesis:** a shield tank that stages near the center, reaches each new star first, shoots every rival on a clear line it can hit, and spends the shield on contact takes a winner's share of the stars plus kills. Score = 3 × kills + 2 × stars + 2 × lives left.
- **Priority per call:** turret first (shield on an imminent shell, otherwise aim + fire, then shield on contact) → hull: bomb escape → dodge → boost-hunter break-off → hp ≤ 1 line break → live star → repair kit (hp ≤ 2, ≤ 6 steps) → ammo crate (ammo ≤ 1, ≤ 6 steps) → hp ≤ 1 grass cooldown wait → staging → patrol → hold `wait(2)` with the turret pre-aimed.
- **Star:** live star from global `pickups`. One turn-aware route field per call (3 ticks per cell, 1 per turn), rival cells, bombs, and blast crosses blocked. Drive through the star cell: replay pickups fire on the arrival tick (445/445). At hp ≤ 1 with the shield down, only a star we reach first and that no visible rival has a clear line onto.
- **Staging:** the two passable cells at Chebyshev **2–3** of floored center with the smallest summed walk to the five sites, fewer open lanes breaking ties (`STAGE_RING`). Patrol between them after 20 ticks; forced move after 30 idle ticks with lives left.
- **Fire:** line-of-fire walk on the kit-cached map. The offset must be axis or exact diagonal, at most 8 cells; `s`, `b`, `m` strictly between block; a diagonal step is blocked when both side cells are solid; `.`, `g`, `w` never block. Each candidate's hit chance comes from the replay hit table by line type, target motion (the rival's `moving` flag and `hull` against our line), and range. A shot needs at least 0.30 / 0.18 / 0.10 / 0 hit chance at 1 / 2 / 3 / 4 rounds in the magazine (0.1 lower for an `hp ≤ 1` target). Full-health rivals need `ammo ≥ 2`. `spawn_guard` rivals are skipped. Priority: lowest hp, then hit chance, then no shield. Fires on the move.
- **Shield:** `skillCd === 0` and no shield up, and one of: shell crossing our cell within 3 ticks, a rival with a clear line within 5, a contested star (rival within 5 when we are within 1 of it), a boost hunter within 2, or hp ≤ 2 with a rival within 6. An empty board does not get a cast: the 120-tick cooldown starts at the cast.
- **Boost hunter:** sticky tag on `effects.boost`, or on > 0.40 cells per tick between two sightings 2–12 ticks apart in the same life (lives from `game.scoreboard`; the rule is skipped without it). Moving speed is 1/3 for every non-boost tank and 1/2 boosted. Before tick 150, cells within 3 of a hunter cost +6 in routes. Within 2: stop the star route, shield, shoot, or step off its line.
- **Grass:** only to wait out the shield cooldown at hp ≤ 1. The home is the staging pair, which may itself be grass.
- **Bombs:** none this cut. Live blast crosses are avoided and escaped.
- **Entrypoint:** official kit `act(o)` → `onIdle(me, rivals, game)`, kit block unchanged. `LOADOUT = 'shield'`. A hook on `TankKit.step` after the kit resets per-match state when `o.first` is set; the tick going backwards also resets it.
- **Safety:** `onIdle` body in `try/catch` with a `caught` counter. 14-command cap. Hull turns only `left`/`right`, aim 0..7. Missing fields skip their rule. Source 24,681 bytes.
- **Gates (Expert, PLAN_v6 review):** hard — stars median ≥ 3 (stretch ≥ 6), place median ≤ 2, wait ≤ 45%, no idle span ≥ 50 ticks with lives, faults 0, fire actions > 0 in every replay. Warning — early `died` (tick < 400) ≤ 1/4. Grass is not a gate.
- **Live result (first three ranked rounds, version 5):** stars 8, 13, 5 (median 8), place 1st three times (median 1), wait 21.0%, 14.0%, 34.9% (pooled 24.0%), no idle span ≥ 50 (longest 24, 21, 30), faults 0/655, fire commands 52, 41, 50, kills 5, 6, 2, hit rate 19/45, 15/39, 9/45. Early `died` observations 2/3. See `docs/tank/REPORT.md`.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| v6 | `a8f39f5` → agx version 5 | Shield star-farm: staging at Chebyshev 2–3, drive-through stars, hit-table fire filter, shield on contact, sticky boost tag | Posted. First three rounds hard-gate PASS (stars median 8, place median 1, wait 24.0%, idle none, faults 0, fire 52, 41, 50). Early-death warning 2/3. Git `main` unchanged. |
| H1.0.z | `8049eb6` → agx version 4 | Cloak Ambush, five-cell star clock, mid-ring grass | Posted. Gate miss: early 3/4, stars median 0.5, wait 72.3%, place median 4, faults 0. |
| H1.0.x | `main` version 3 / `dev` `c8cb4ef` | Naked star abort at range 4, critical `hp ≤ 1`, center pre-cast | Posted as version 3. Gate miss: kill-gate 3/4, stars median 1.5. |
| H1.0-shield | version 2 | Shield, survive, short star bursts | Superseded. Version 2 kill-gate was 1/4, stars median 4. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
