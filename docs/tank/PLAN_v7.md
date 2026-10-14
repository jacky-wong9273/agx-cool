# Tank v7 — v6 low-hp discipline plus D5 low-hp cover

Branch `cursor/overnight-v7-v6-runscripts-3993` (PR #26 into `dev`). Base: tank v6 from PR #24 (`8e3533c`, runscript change `1ea00bb`), which is the live v5 star-farm (`a8f39f54`, agx version 5, code_hash `20c1914c63ea`) plus D1–D4 from `PLAN_v6.md`. Not posted to agx.cool. Not for `main`.

## Why (overnight evidence, `OVERNIGHT_2026-10-15.md`)

- Version 5 over 135 live matches: place median 2, wins 54/135, stars median 6, deaths mean 1.94, faults 0/24002.
- **265 / 297 deaths (89%) start at 1 hp.** **174** are 1 hp inside Chebyshev 3 and *off* a star cell. Only **36** are on a star cell. 55 are 1 hp outside the ring.
- Firsts spend **354** ticks at 1 hp and take **9.6** stars. Fourths spend **588** ticks at 1 hp and take **2.4**. Deaths are about 2 in every place, so placing well means surviving the 1 hp gap between stars and getting to the next one.
- The rivals that remove our lives are center shield tanks (小刘鸭 17 kills in 16 matches, XDDCC 16 in 13, COMP7607 Classroom Demo 13 in 15, mean dC 1.5–3.2) and boost hulls (Nate 11 in 10, dC 1.6).

v6 targets the 36 on-star deaths (D1 refuses a hot star at 1 hp) and the shield gap (D2 sidestep). The largest bucket, 174 deaths at 1 hp in the ring off a star cell, mostly happens while no star is live. In that state v6's D3 still sends a 1 hp hull to the ring waiting cell inside Chebyshev 3, which is where those shield tanks sit. D1's covered-cell retreat only runs after a star has been refused.

## What (one increment, D5)

- **D5.** When hp ≤ 1, the shield is down and on cooldown (the v6 `low` state), no star is live, at least one rival is in sight, and we have been on this cell under 30 ticks: hold a covered cell instead of the D3 waiting cell. A covered cell is the same predicate D1 uses: inside Chebyshev 5 of center, not the star cell, and either grass or a cell that no visible unguarded rival has a clear line to. If we are on one, `wait(2)`. Otherwise path to the nearest one within 90 route ticks.
- Order: after the D4 repair and the ammo crate, before D3. A repair within 8 steps still comes first, and so does any live star (the star loop and its 6-tick lead exception run earlier).
- With no rival in sight, or once a star is live, or once the 30-tick idle limit is reached, D5 does nothing and v6 runs as before. That keeps the anti-idle rule and keeps us near the five star sites.

Unchanged from v6: star loop, D1–D4, fire rule and hit table, shield cast list, boost tag, `LOADOUT = 'shield'`, and every safety lock (`try/catch` → `wait(1)`, 14-command cap, legal directions, no `go` onto solid/water/rival/bomb, per-match reset on `o.first` or a backwards tick).

## Local results (engine, not a live claim)

Smoke (`node tank/sim/smoke.js tank/runscript.js docs/tank/traces/2026-10-15_overnight_*_training.jsonl`): **SMOKE PASSED**. 157 overnight traces, 29,407 replayed calls, invalid 0, thrown 0, caught 0, fire in 5,695 decisions, p50 0.173 ms, p99 1.618 ms, max 6.791 ms (first call), source 29,987 bytes. Mirror ×4: faults 0, longest idle 34, every seat fires (min 17 fire decisions), 87 stars in 8 matches.

Round robin, 96 matches per row, `node tank/sim/run.js`:

| Lobby | Seed | Build | Place mean | Wins | Stars mean | Deaths | Score mean | Idle max | Faults |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 × v5 star-farm | 31 | v6 | 2.27 | 31 | 3.11 | 2.56 | 16.29 | 33 | 0 |
| 3 × v5 star-farm | 31 | **v7** | **2.15** | **36** | 3.22 | **2.44** | **17.78** | 34 | 0 |
| 3 × v5 star-farm | 47 | v6 | 2.03 | 42 | 4.04 | 2.55 | 18.57 | 33 | 0 |
| 3 × v5 star-farm | 47 | **v7** | **1.95** | **49** | 3.90 | **2.34** | **19.17** | 34 | 0 |
| controller + rusher + ambusher | 31 | v6 | 1.81 | 45 | 6.43 | 2.67 | 22.61 | 34 | 0 |
| controller + rusher + ambusher | 31 | v7 | 1.85 | 41 | 6.06 | 2.61 | 21.99 | 34 | 0 |
| controller + rusher + ambusher | 47 | v6 | 1.68 | 47 | 7.02 | 2.58 | 23.97 | 34 | 0 |
| controller + rusher + ambusher | 47 | v7 | 1.65 | 48 | 6.43 | 2.57 | 22.90 | 34 | 0 |

The farmer lobby is the closer stand-in for the live table, which is mostly shield farmers in the ring. There v7 adds **+12 wins over 192 matches (73 → 85)** and **−0.17 deaths a match**. Against the scripted bots it is flat (92 → 89 wins, place mean 1.75 → 1.75). The cost is stars: about −0.5 a match against the bots and flat against the farmers (3.58 → 3.56), because a 1 hp hull waits slightly farther from the sites. Fire in every match. CPU p99 under 2 ms on a quiet core.

## Risks

- Stars are the score ladder (firsts 9.6, fourths 2.4). If D5 sends us too far out, the next star goes to the ring tank. The live star gate below is the check.
- The local engine under-produces stars against live (3–7 vs 9.5) and over-produces deaths (≈ 2.5 vs 1.94). Read the table as direction, not size.

## Live gates (judge after ≥ 8 live matches, against version 5's 135)

- Faults 0 and fire > 0 in every match (hard).
- Deaths mean ≤ 1.80 (version 5: 1.94).
- Share of deaths at 1 hp inside Chebyshev 3 off a star cell ≤ 50% (version 5: 174/297 = 59%).
- Ticks at 1 hp median ≤ 420 (version 5: 488).
- Stars median ≥ 6 (version 5: 6). If stars drop below 5 with deaths flat, revert to v6 (PR #24).
- Place median ≤ 2 and win rate ≥ 40% (version 5: 2 and 54/135).
