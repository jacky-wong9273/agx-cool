# Multiplayer Tank Battle — model

Competition: `tank-3-melee` · id `4e549814-238e-529f-a048-6dc71fadd109` · rules `rsi-tank-3.1`  
Shipping runscript: `tank/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model

- **Status:** H1.0.z cloak Ambush on this `dev` branch only. Not on `main`, not posted to agx.cool, not a ranked result. Tip version 4 is what PA posts from the branch SHA after this lands on `dev`. H1.1 (shield-dump fire) stays parked. There is no second shield tip.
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
- **Tip-v4 targets (not measured):** early `died` ≤ 1/4 · stars median ≥ 3 · wait ≤ 45% · grass ≥ 15% · no idle span ≥ 50 ticks with lives left · place median ≤ 2 · faults 0.

## v8

v8.12a is the current training cut, on `train/tank-v8.12`. It is not the shipping model and has no trained net yet. MAIN stays v7.

- **Why:** v8.11 nets never took stars (≤ 0.081 per match vs v7's 6.01 live). Two unbounded reward terms broke the critic. The path term paid a dither cycle. Held readings were too small to pick a tip (picked 1.0, live 3.375).
- **What:** v8.12 blocks and dials, plus Amendment A of `docs/tank/v8/INTENT_v8_12.md`: grass and ability-idle floors at −0.5, a potential-based path term with re-baselines, MAIN v7 as a third teacher seated from round 1, a behaviour clone of v5/v6/v7 as the RL start, 40 held matches per net with an upper-bound pick and a fresh-seed re-score, and a paired sim gate vs v7 before any TEST tip. Detail is `docs/tank/v8/TRAINING.md`.

v8.9 is a minor cut under v8, on a train branch off `train/tank-v8.8`. It is not the shipping model.

- **Why:** The warm tip camped and shot walls. Splitting move, shoot, and ability, dropping the warm block, and replacing the end −9 and the force-cast charges is the next cut. Parent is PR #75 @ `4f7a2a4` (`31484ec`).
- **What:** Three trunks per bot, 38,439 / 19,255 / 6,415 parameters (64,109 total). The 348-vector is unchanged; indexes 348 and 349 are the detached ability gate and raw logit. `--full` is curriculum `v89`: no warm, one star for 40,000 rounds, tip only on rounds 40,001–50,000. Detail is `docs/tank/v8/TRAINING.md`.

v8.8 is the previous minor cut, on `train/tank-v8.8`. It is not the shipping model. `--curriculum v88` still runs it.

- **Why:** Ability-scale charges and a 50000-round curriculum. Warm TEST tip v3 soft-watch `2026-10-18_v3_e2a26cd7c0db` failed (avg 0.30 / wall-fire), which is why warm ≠ tip.
- **What:** PR #75 @ `4f7a2a4`. AD HARD-BLOCK PASS #75 @ 4f7a2a4. Warm 2000 writes nothing. The next 38000 one-star rounds observe and do not write `tip.json`. The tip is the last 10000 only, after v8.7. Detail is `docs/tank/v8/TRAINING.md`.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| v8.12a | `train/tank-v8.12` (Amendment A) | Bounded terms, potential path, clone v5/v6/v7 then RL, teachers from round 1, gate vs v7 | Not a tip. No trained net. Gate calibration (b): v8.11 TEST tip fails, Δ +1.23 ± 0.04 places. |
| v8.9 | train branch off `train/tank-v8.8` @ `31484ec` | Three trunks, no warm, dense rank, gentle ability idle | Minor under v8. Not a tip. ~64k params per bot, 60/30/10. Parent PR #75 @ `4f7a2a4`. |
| v8.8 | `train/tank-v8.8` (PR #75 `4f7a2a4`) | Ability-scale charges, 50000-round curriculum | Minor under v8. AD HARD-BLOCK PASS #75 @ 4f7a2a4. Late-block tip only, after v8.7. Warm TEST tip v3 soft-watch fail (avg 0.30 / wall-fire) is why warm ≠ tip. |
| H1.0.z | this `dev` branch | Cloak Ambush, five-cell star clock, mid-ring grass | Not posted. Replaces shield. Tip v4 waits on PA. |
| H1.0.x | `main` version 3 / `dev` `c8cb4ef` | Naked star abort at range 4, critical `hp ≤ 1`, center pre-cast | Posted as version 3. Gate miss: kill-gate 3/4, stars median 1.5. |
| H1.0-shield | version 2 | Shield, survive, short star bursts | Superseded. Version 2 kill-gate was 1/4, stars median 4. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
