# Multiplayer Tank Battle — model

Competition: `tank-3-melee` · id `4e549814-238e-529f-a048-6dc71fadd109` · rules `rsi-tank-3.1`  
Shipping runscript: `tank/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model

- **Status:** **v6 low-hp discipline** on branch `tank/v6-low-hp-discipline` (PR #24 into `dev`). Built on the live tank v5 runscript at `a8f39f54` (agx version 5, code_hash `20c1914c63ea`), not on the older cloak script still on `dev` and on `cursor/tank-v6-feedback-tip-e377`. Not on `main`, not posted to agx.cool, so no agx version yet. Plan and the locked evidence: `docs/tank/PLAN_v6.md`. The star-farm plan is `docs/tank/PLAN_v5.md` (PR #19). **Numbering corrected 2026-10-14:** the star-farm was written as v6 and posted as agx version 5; this low-hp build was drafted as v7 and is doc v6. Trace filenames `2026-10-14_v6_*` are the v5 tip and are not renamed.
- **Why:** Live tank v5 (agx version 5, n=14, PR #22) scores 31.1 with 9.5 stars and 11/14 wins, and also spends 27% of alive time at hp ≤ 1 (82% of that near center), dies 2.43 times a match, and picks up 0.7 repairs. Penumbra (n=16) is at 13% / 52% and 1.56 deaths with 1.4 repairs but only 5.0 stars and 23.0 points. Anoxia D (n=19) is at 20% / 67%, 2.00 deaths, 1.4 repairs, 9.2 stars, 30.4 points. Contesting pays: 26 stars won vs 2 contested losses in the first three v5 matches (PR #21; trace files still named `2026-10-14_v6_*`).
- **Hypothesis:** Keep the v5 star farm, fire rule, shield casts, and boost tag. At 1 hp with the shield down, refuse a center star a rival can shoot unless we are two cells ahead and the cell is not on a line; spend the shield gap by stepping off a close line; wait on the quietest cell inside Chebyshev 3; fetch a repair from 8 steps instead of 6 when we are not strictly first to a live star. Score = 3 × kills + 2 × stars + 2 × lives left.
- **Priority per call:** turret first (shield on an imminent shell, otherwise aim + fire, then shield on contact) → hull: bomb escape → dodge → boost-hunter break-off → live star (D1 may refuse it) → shield-down sidestep (D2) → D1 repair or covered wait → repair kit (D4, hp ≤ 2, ≤ 8 steps, unless we are strictly nearest to a live star) → ammo crate (ammo ≤ 1, ≤ 6 steps) → D3 waiting cell when no star is live → 30-tick unstick → hold `wait(2)` with the turret pre-aimed.
- **Star:** live star from global `pickups`. One turn-aware route field per call (3 ticks per cell, 1 per turn), rival cells, bombs, and blast crosses blocked. Drive through the star cell. D1, only when hp ≤ 1 and the shield is down and on cooldown: do not path to or hold a star within Chebyshev 3 of center if a visible rival has a clear line to that cell or a clear line to us from within 4. Exception: our route is ≥ 6 ticks ahead of every visible rival (Chebyshev × 3) and nobody has a line onto the star. Otherwise the v5 star loop, including stars we are not strictly nearest to.
- **Low hp, after a refused star:** repair within 8 route steps, else the nearest covered cell within Chebyshev 5 (grass, or a cell no visible rival has a clear line to), and wait until hp ≥ 2 or the shield is ready. Not a grass home.
- **Shield-down step (D2):** shield not up and not being cast this tick, a rival within 4 has a clear line, and we are not firing at that rival. Step to a neighbour that breaks the line, current hull first. Before repair, ammo, cover, and the waiting cell.
- **Waiting cell (D3):** no live star. Passable cells within Chebyshev 3 of center. Minimize open lines, then prefer grass, then the turn-weighted distance sum to the five sites. Ties stay put. Forced move after 30 idle ticks with lives left. The v5 pair of stage cells and the 20-tick patrol are not the wait rule anymore.
- **Repair (D4):** hp ≤ 2 and a kit within 8 route steps (was 6; one step is 3 ticks of straight travel), and no live star we are strictly nearest to. Ammo crate stays at 6 steps.
- **Fire:** unchanged v5 line-of-fire walk and hit table. `s`, `b`, `m` block; both side cells block a diagonal step; `.`, `g`, `w` never block. Floors 0.30 / 0.18 / 0.10 / 0 at 1 / 2 / 3 / 4 rounds (0.1 lower for an hp ≤ 1 target). Full-health rivals need ammo ≥ 2. `spawn_guard` rivals are skipped. Priority: lowest hp, then hit chance, then no shield.
- **Shield casts:** unchanged. `skillCd === 0` and no shield up, and one of: shell crossing our cell within 3 ticks, a rival with a clear line within 5, a contested star, a boost hunter within 2, or hp ≤ 2 with a rival within 6. Never with no rival visible.
- **Boost hunter:** unchanged sticky tag on `effects.boost` or > 0.40 cells per tick between two sightings 2–12 ticks apart in the same life. Before tick 150, cells within 3 of a hunter cost +6. Within 2: stop the star route, shield, shoot, or step off its line.
- **Grass:** not a home. It is the second key of the center waiting cell, and one form of D1 cover inside Chebyshev 5 while a threatened star is refused.
- **Bombs:** none. Live blast crosses are avoided and escaped.
- **Entrypoint:** official kit `act(o)` → `onIdle(me, rivals, game)`, kit block unchanged. `LOADOUT = 'shield'`. A hook on `TankKit.step` resets per-match state when `o.first` is set; a backwards tick resets it too.
- **Safety:** `onIdle` body in `try/catch` with a `caught` counter (smoke fails on any). 14-command cap. Hull turns only `left`/`right`, aim 0..7. `go` never targets solid, water, a rival, or a bomb. Missing fields skip their rule. Source 29 KB.
- **Live gates (judge only after ≥ 8 live matches):** score median ≥ 31, deaths/match ≤ 1.8, time at 1 hp ≤ 18% of alive ticks, stars median ≥ 8, faults 0, fire > 0 every match. Do not treat the local engine as this test.
- **Local evidence (not ranked):** smoke on 4 v4 + 3 tank-v5 training logs (filenames `2026-10-14_v6_*`): 0 faults, 0 exceptions, p99 1.489 ms, source 29,387 bytes. Seed 31, 96 matches: against three v5 copies, time at 1 hp median 16.6% vs v5's mirror 26.1%, deaths 2.56 vs 2.79, stars median 3 vs 3, score median 15 vs 14, place median 2 vs 2.5. Deaths do not reach the live 1.8 bar in this engine. See `docs/tank/REPORT.md`.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| v6 | `tank/v6-low-hp-discipline` | v5 star-farm, plus low-hp refusal of a center star a rival can shoot, shield-gap sidestep, quieter wait cell, repair from 8 steps | Not posted (no agx version). Numbering corrected 2026-10-14: drafted the same day as v7. Plan `PLAN_v6.md`. |
| v5 | `a8f39f54` → agx version 5 | Shield star-farm: staging at Chebyshev 2–3, drive-through stars, hit-table fire filter, shield on contact, sticky boost tag | Posted. agx version **5**, code_hash `20c1914c63ea`. Written as PLAN v6; numbering corrected 2026-10-14 (`PLAN_v5.md`). Trace files stay `2026-10-14_v6_*`. |
| H1.0.z | `8049eb6` → agx version 4 | Cloak Ambush, five-cell star clock, mid-ring grass | Posted. Gate miss: early 3/4, stars median 0.5, wait 72.3%, grass 58.8%, idle still fires, place median 4, faults 0. H1.1 parked. |
| H1.0.x | `main` version 3 / `dev` `c8cb4ef` | Naked star abort at range 4, critical `hp ≤ 1`, center pre-cast | Posted as version 3. Gate miss: kill-gate 3/4, stars median 1.5. |
| H1.0-shield | version 2 | Shield, survive, short star bursts | Superseded. Version 2 kill-gate was 1/4, stars median 4. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
