# Multiplayer Tank Battle — model

Competition: `tank-3-melee` · id `4e549814-238e-529f-a048-6dc71fadd109` · rules `rsi-tank-3.1`  
Shipping runscript: `tank/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model

- **Status:** H1.0.z cloak Ambush is live on agx.cool as tank version **4**, posted from SHA `8049eb654f74adaba420b9acd4079d705a5f3826` without merging git `main`. `code_hash` `21f256bdaac22b2806d459319cf24c375f86f25a7e72a45ca81a63ecc024b284`. Four matches are a **GATE MISS** (early `died` 3/4, stars median 0.5, wait 72.3%, place median 4th, idle ≥ 50 ticks with lives on 3/4; grass 58.8% and faults 0 pass). H1.1 (shield-dump fire) stays parked. Poker was not posted. The runscript bytes are the SHA bytes; this docs cut does not retune them.
- **Why:** Version 3 (H1.0.x shield, `4feadae11754`) missed the gate. Expert roll-up of `docs/tank/traces/2026-10-14_v3_4feadae11754_*`: kill-gate **3/4** (version 2 was **1/4**), stars **median 1.5** (bar ≥ 3), faults **0**, wait **~71%**, grass **≤ 2.2%**. Smoking gun `7b9315ca`: 3 lives, wait-only **86%**, idle ticks **596–1200** at `[4, 17]` (open `.`, not a grass den). `8f76e226` tick **121** fired while `skillCd === 0` and `hp === 1`. H1.0.x `NEAR = 4` plus critical-hull waits starved stars and parked the hull. Cloak replaces shield.
- **Hypothesis:** Ambusher axis — grass and cloak — from `tank/baselines/ambusher.js` and the live rules panel. Cloak is vision only (it does not absorb). Fire is the reveal; standing on a star, ammo, or repair does not drop it. `me.effects.cloak` is the live buff, same object shape as `effects.shield` in the v3 traces. `me.skill` is only the loadout name.
- **Priority:** survive → cloak → star (at most 4 `go`) → one shot at the lowest visible `hp` → hide on mid-ring grass or behind `s|b|m` → supply → `wait(1)`. No `wait(2)`.
- **Cloak:** `useSkill()` only when `skillCd === 0`, and before a star, when `dC ≤ 5`, when a rival within 6 has a clear shot and we are off grass, or when a shell is incoming. Never fire in a decision that still has `skillCd === 0`.
- **Star:** live position comes from global `pickups`. If none has been collected for 50 ticks, or the 50-tick clock fires with no star on the map, path to one free cell of the five: floored `game.center` plus the axial ring of 3. On a 21×21 arena that is `(10,10)`, `(10,7)`, `(13,10)`, `(10,13)`, `(7,10)` — derived from `game.center`, not hardcoded as seed 17. Skip a candidate that already holds a tank, bomb, or pickup. Stand still on the cell (`me.moving` waits). Naked hulls do not step into `dC ≤ 4`.
- **Contact:** under cloak, a rival at Chebyshev ≤ 1 aborts the star only when that rival still has line of sight. Opaque `b` / `m` / `s` between us keeps the cloak. Then break contact and return to a den.
- **Shot:** lowest `hp`, prefer `hp ≤ 1`, prefer an angled ray. A brick on the ray (seed-17 cardinals at d=2 are the example, not a baked-in map) makes `shotClear` fail, so that snipe is skipped. Naked hulls do not snipe. `hp ≤ 1` does not snipe, does not take a star, and does not enter the center: cloak or break line of sight.
- **After fire:** path to grass or a line-of-sight break behind `s|b|m`, stay at least Chebyshev 2 from rivals, and stay outside `dC ≤ 4` while the buff is down. For 5 ticks grass does not hide a clear shot; opaque tiles still do.
- **Home:** passable `g` with Chebyshev distance to center in `[3, 7]` when cloaked, `[5, 7]` when naked. Seat rotates the den. No center-cell camp, no edge parking.
- **Anti-idle:** eight waits in a row, or 50 ticks without a move while `lives ≥ 1`, forces a cloak, a star, or another den.
- **Supplies:** crates orbit at `tick % 150 === 75`, ammo and repair alternating. Stand still on the crate. Center crates are not entered while naked.
- **Map:** Arena(seed), 4-fold symmetry, outer `s` ring, spawns at `(2,2)` and rotations. The kit caches `o.map`. Grass dens and the five star cells are rebuilt each match from that map. Passable tiles are `.` and `g` only. Never enter `w`.
- **Entrypoint:** official kit `act(o)` → `onIdle(me, rivals, game)`. `LOADOUT='cloak'` is emitted on `o.first`.
- **Kit contract:** `me.face(0..3)` + `me.go(n)` from `me.hull`. Shells use `game.headings[dir]` as `[dx, dy]`. Aim is `me.aimAt` then `me.fire()`. `BURST ≤ 4`. `go` is not queued onto a rival cell or a bomb cell.
- **Loadout:** cloak only.
- **Tip-v4 gates (measured on version 4, four matches):** early `died` ≤ 1/4 → **3/4 MISS** · stars median ≥ 3 → **0.5 MISS** · wait ≤ 45% → **72.3% MISS** · grass ≥ 15% → **58.8% PASS** · no idle span ≥ 50 ticks with lives left → **MISS** · place median ≤ 2 → **4 MISS** · faults 0 → **0/1182 PASS**. Overall **GATE MISS**. See `docs/tank/REPORT.md`.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| H1.0.z | `8049eb6` → agx version 4 | Cloak Ambush, five-cell star clock, mid-ring grass | Posted. Gate miss: early 3/4, stars median 0.5, wait 72.3%, grass 58.8%, idle still fires, place median 4, faults 0. H1.1 parked. |
| H1.0.x | `main` version 3 / `dev` `c8cb4ef` | Naked star abort at range 4, critical `hp ≤ 1`, center pre-cast | Posted as version 3. Gate miss: kill-gate 3/4, stars median 1.5. |
| H1.0-shield | version 2 | Shield, survive, short star bursts | Superseded. Version 2 kill-gate was 1/4, stars median 4. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
