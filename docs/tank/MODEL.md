# Multiplayer Tank Battle — model

Competition: `tank-3-melee` · id `4e549814-238e-529f-a048-6dc71fadd109` · rules `rsi-tank-3.1`  
Shipping runscript: `tank/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model

- **Status:** **v6 shield star-farm** on branch `cursor/tank-v6-poker-v5-plans-9b76` (PR #19 into `dev`). Not on `main`, not posted to agx.cool, not a ranked result. The live tip is still version **4** (cloak Ambush, `21f256bdaac2`), a **GATE MISS** on four matches (PR #18). Plan, review answers, and evidence: `docs/tank/PLAN_v6.md`.
- **Why:** v4 fired once in four matches, scored 0 kills and 0.5 median stars, and placed 4th three times. In 22 full replays (88 seats), shield is 78/88 of the field and winners take a median of 10.5 of about 23 stars per match while living near the center. Stars spawn only on `tick % 50 === 0`, one at a time, on the five sites; the tank nearest at spawn wins 28 of 44 contested races.
- **Hypothesis:** a shield tank that stages near the center, reaches each new star first, shoots every rival on a clear line it can hit, and spends the shield on contact takes a winner's share of the stars plus kills. Score = 3 × kills + 2 × stars + 2 × lives left.
- **Priority per call:** turret first (shield on an imminent shell, otherwise aim + fire, then shield on contact) → hull: bomb escape → dodge → boost-hunter break-off → hp ≤ 1 line break → live star → repair kit (hp ≤ 2, ≤ 6 steps) → ammo crate (ammo ≤ 1, ≤ 6 steps) → hp ≤ 1 grass cooldown wait → staging → patrol → hold `wait(2)` with the turret pre-aimed.
- **Star:** live star from global `pickups`. One turn-aware route field per call (3 ticks per cell, 1 per turn), rival cells, bombs, and blast crosses blocked. Drive through the star cell: replay pickups fire on the arrival tick (445/445). At hp ≤ 1 with the shield down, only a star we reach first and that no visible rival has a clear line onto.
- **Staging:** the two passable cells at Chebyshev **2–3** of floored center with the smallest summed walk to the five sites, fewer open lanes breaking ties (`STAGE_RING`). Patrol between them after 20 ticks; forced move after 30 idle ticks with lives left.
- **Fire:** line-of-fire walk on the kit-cached map. The offset must be axis or exact diagonal, at most 8 cells; `s`, `b`, `m` strictly between block; a diagonal step is blocked when both side cells are solid; `.`, `g`, `w` never block. Each candidate's hit chance comes from the replay hit table by line type, target motion (the rival's `moving` flag and `hull` against our line), and range. A shot needs at least 0.30 / 0.18 / 0.10 / 0 hit chance at 1 / 2 / 3 / 4 rounds in the magazine (0.1 lower for an `hp ≤ 1` target). Full-health rivals need `ammo ≥ 2`. `spawn_guard` rivals are skipped. Priority: lowest hp, then hit chance, then no shield. Fires on the move.
- **Shield:** `skillCd === 0` and no shield up, and one of: shell crossing our cell within 3 ticks, a rival with a clear line within 5, a contested star (rival within 5 when we are within 1 of it), a boost hunter within 2, or hp ≤ 2 with a rival within 6. Never with no rival visible: the 120-tick cooldown starts at the cast.
- **Boost hunter:** sticky tag on `effects.boost`, or on > 0.40 cells per tick between two sightings 2–12 ticks apart in the same life (lives from `game.scoreboard`; the rule is skipped without it). Moving speed is 1/3 for every non-boost tank and 1/2 boosted. Before tick 150, cells within 3 of a hunter cost +6 in routes. Within 2: stop the star route, shield, shoot, or step off its line.
- **Grass:** only to wait out the shield cooldown at hp ≤ 1. Not a home.
- **Bombs:** none (Expert answer for this cut). Live blast crosses are avoided and escaped.
- **Entrypoint:** official kit `act(o)` → `onIdle(me, rivals, game)`, kit block unchanged. `LOADOUT = 'shield'`. A hook on `TankKit.step` after the kit resets per-match state when `o.first` is set; the tick going backwards also resets it.
- **Safety:** `onIdle` body in `try/catch` with a `caught` counter (smoke fails on any). 14-command cap. Hull turns only `left`/`right`, aim 0..7. Missing fields (scoreboard lives, shell direction, bomb or pickup coordinates) skip their rule. Source 24 KB.
- **Gates (Expert, PLAN_v6 review):** hard — stars median ≥ 3 (stretch ≥ 6), place median ≤ 2, wait ≤ 45%, no idle span ≥ 50 ticks with lives, faults 0, fire actions > 0 in every replay. Warning — early `died` (tick < 400) ≤ 1/4. Grass is not a gate.
- **Local evidence (not ranked):** `tank/sim/` engine, 96 matches per lineup on 22 replay maps. Place median 2 against the official baselines (38/96 wins) and against v4 + v3 + controller (40/96 wins, stars median 8); at parity against three controllers (23/96) and in the four-way mirror (21/96). v4 on the same seeds: place median 4, 0/96 wins. See `docs/tank/REPORT.md`.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| v6 | PR #19 branch | Shield star-farm: staging at Chebyshev 2–3, drive-through stars, hit-table fire filter, shield on contact, sticky boost tag | Not posted. Local engine only. Plan approved by Tank Expert + AD (`PLAN_v6.md`). |
| H1.0.z | `8049eb6` → agx version 4 | Cloak Ambush, five-cell star clock, mid-ring grass | Posted. Gate miss: early 3/4, stars median 0.5, wait 72.3%, grass 58.8%, idle still fires, place median 4, faults 0. H1.1 parked. |
| H1.0.x | `main` version 3 / `dev` `c8cb4ef` | Naked star abort at range 4, critical `hp ≤ 1`, center pre-cast | Posted as version 3. Gate miss: kill-gate 3/4, stars median 1.5. |
| H1.0-shield | version 2 | Shield, survive, short star bursts | Superseded. Version 2 kill-gate was 1/4, stars median 4. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
