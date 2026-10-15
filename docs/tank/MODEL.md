# Multiplayer Tank Battle — model

Competition: `tank-3-melee` · id `4e549814-238e-529f-a048-6dc71fadd109` · rules `rsi-tank-3.1`  
Shipping runscript: `tank/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model

- **Status:** **v7** on this branch. Base code is tank v6 at `3c5a8fb` (agx version 6, code_hash `5ad16ec5f35e`), the posted D1–D5 star-farm. Tip held. Not on `main`, not posted to agx.cool. Plan: `docs/tank/PLAN_v7.md`.
- **Why:** PR #27, eight live v6 matches: deaths **2.125**/match, 1 hp ring deaths off a star **15/17**, stars median **8.5**, faults **0**. All 17 deaths were at hp 1 on open ground with the shield down; 16/17 inside Chebyshev 3; 14/17 at killer distance ≤ 2; 9/17 with a repair 5–8 cells away. PR #28 (`efe1fb5`, 500 matches plus those eight): d0 hp lost 0 → score 19.6, ≥3 → 12.7 (n=1976); us_v6 d0 hp **1.88**; early-contest ticks vs score Spearman **+0.16**; top10 fire 44 shots vs our 38; a taken kit dies 19% of the time and a skipped available kit 62% (top10, 788 episodes).
- **Hypothesis:** Keep the v6 star farm, hit table, shield casts, and boost tag. Spend the shield gap by stepping off a close line. At 1 hp under a rival within 3, or a shield/boost rival within 5, leave the center ring and take a safe kit out to 10 route steps. Do not fire on ticks 0–120 unless the shield is already up. Open on full-hp targets at ammo ≥ 1. Tag the hull decision in `speech`.
- **Priority per call:** turret (shield on an imminent shell, shot unless early-and-unshielded, then shield on contact or on an early rival within 4) → bomb escape → shell dodge → boost-hunter break → **ring exit** when the 1 hp threat holds (step off, safe kit, cover outside Chebyshev 3) → live star (D1 may refuse it; a ready shield holds a step that would newly enter range 4) → D2 sidestep → D1 cover or safe kit → D4 safe kit (hp ≤ 2, ≤ 10, not strictly nearest a live star) → ammo crate only when ammo < 1 → D5 → D3 when no star is live and we are not leaving the ring → 30-tick unstick → hold `wait(2)`.
- **D2:** shield not up and not being cast, a rival within 4 has a clear line, and we are not firing at that rival. Step off, current hull first. A 1 hp ring threat does this before the star. Repair does this before walking a line.
- **Repair:** radius 10 route steps (was 8). Refused when any entered cell has a rival within 3 with a clear line. On that line already: sidestep, tag `D2`. On the kit and clear: `wait`, tag `D4`.
- **D1:** hp ≤ 1, shield down and on cooldown, star within Chebyshev 3, a line onto the star or onto us from within 4. Skip it unless our route is ≥ 6 ticks ahead of every visible rival and the star has no line.
- **D5:** same low state, no live star, a rival in sight, idle < 30. Covered cell inside Chebyshev 5. Under the ring threat, that cell is outside Chebyshev 3.
- **Ring exit:** the low state plus a rival within 3, or a shield/boost rival within 5. No star that call. Kit within 10 even if a star is live. Then cover at distance 4–5, else one outward step off the threat's line. Tag `R1` for the outward move. Shield and boost are sticky from `effects`, because the observation has no rival loadout.
- **Early trades:** ticks 0–120, shield not up: no fire (`+E0` on the speech tag). Shield ready and the next step would newly enter range 4: cast and stay. Approach while the shield is on cooldown still happens, without a shot.
- **Ammo:** reserve 1. Full-hp shots at ammo ≥ 1. Crate only when ammo < 1, within 6 route steps. Hit floors unchanged.
- **Fire and shield casts:** v6 hit table and cast list, plus the early cast when a rival is already within 4. `spawn_guard` rivals are skipped by line checks.
- **Speech:** one string, ≤ 40 characters, `v7:<tag>` and optional `+E0`. Tags: `D2` `D4` `D1` `D5` `R1` `E0` `star` `ammo` `D3` `dodge` `escape` `hunter` `unstick` `hold`.
- **Entrypoint:** official kit `act(o)` → `onIdle`. `LOADOUT = 'shield'`. Per-match state resets on `o.first` and when the tick goes backwards.
- **Safety:** `onIdle` body in `try/catch` (`caught` must stay 0). 14-command cap. `go` stays off solid, water, rivals, and bombs. Local smoke on the eight v6 training logs: 1,717 calls, invalid 0, thrown 0, caught 0. Mirror faults 0, longest idle 34.
- **Live gates (after ≥ 8 matches):** faults 0; fire every match; deaths ≤ 1.80; 1 hp ring off-star deaths ≤ 50%; time at 1 hp ≤ 18% of alive ticks; stars median ≥ 6 (ring exit too wide if under 5); place median ≤ 2; wins ≥ 40%.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| v7 | this branch | v6 star-farm, plus repair at 10 with a close-line guard, 1 hp ring exit, no unshielded shot on ticks 0–120, ammo reserve 1, speech tags | Not posted. Tip held. Plan `PLAN_v7.md`. Evidence PR #27 and PR #28. |
| v6 (D1–D5) | `3c5a8fb` → agx version 6 | Low-hp star ban, shield-gap sidestep, quiet wait, repair at 8, covered cell with no star | Posted. code_hash `5ad16ec5f35e`. Eight matches: stars median 8.5, deaths 2.125, ring off-star 15/17. PR #27. |
| H1.0.z | `dev` `418d984` / agx version 4 | Cloak Ambush, five-cell star clock, mid-ring grass | Posted earlier as version 4. Superseded on this branch by the v6 file. The cloak script is not the v7 base. |
| H1.0.x | `main` version 3 / `dev` `c8cb4ef` | Naked star abort at range 4, critical `hp ≤ 1`, center pre-cast | Posted as version 3. Gate miss: kill-gate 3/4, stars median 1.5. |
| H1.0-shield | version 2 | Shield, survive, short star bursts | Superseded. Version 2 kill-gate was 1/4, stars median 4. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
