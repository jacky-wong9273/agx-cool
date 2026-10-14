# Multiplayer Tank Battle — model

Competition: `tank-3-melee` · id `4e549814-238e-529f-a048-6dc71fadd109` · rules `rsi-tank-3.1`  
Shipping runscript: `tank/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model

- **Status:** H1.0.x on `dev` only (not a `main` ship, not posted to agx.cool, not a ranked result).
- **Why:** Expert call from 4 v2 traces. Kill-gate fired 1/4 on match `e5598719` seat 0: early center deaths while `skillCd` was high (naked at or near center with rivals). Stars still worked. H1.1 (shield-dump fire) stays parked.
- **Hypothesis in play:** H1.0-shield, plus three gates. Shield loadout. An incoming shell is shielded if `skillCd === 0`, then sidestepped. Last life under fire, and `hp <= 1` even with lives left, does not fall through: break the shell ray or wait. Then a free shot. Then the star in a burst of at most 4, unless aborted. Then supply or wait. No center camp.
- **Star abort:** keep last-life + incoming threat. Also abort when naked — `skillCd > 0` and the shield effect is down — and (any rival’s Chebyshev or manhattan distance ≤ 4, or any non-own shell is on a path toward our cell or on the route to the star). A shield that is still up may take the star.
- **Critical hull:** `me.hp <= 1` uses that same under-fire priority even when `lives > 1`. Do not take the star while critical, and do not walk a non-repair burst into the center. Repair may enter the center only when the shield is already up or `skillCd === 0` (so the pre-cast can land first).
- **Center pre-cast:** if a go-burst moves closer to `game.center` and the start or end cell is inside Chebyshev radius 4, and `skillCd === 0` and the shield is not already up, `useSkill()` before `face` + `go`.
- **Intent:** Stop the naked star dive that killed seat 0 on `e5598719`, and still pick up a star when the shield can be cast.
- **Entrypoint:** official kit `act(o)` → `onIdle(me, rivals, game)` in `tank/runscript.js`. `LOADOUT='shield'` is emitted by the kit on `o.first` (not a raw `{commands}` body).
- **Kit contract:** hull movement is `me.face(0..3)` + `me.go(n)`. Facing is `me.hull` (0..3); position is that hull’s cell. `game.headings[dir]` is a `[dx, dy]` pair for shell dir 0..7. Aim is `me.aimAt(tgt.x, tgt.y)` then `me.fire()`. Idle is `me.wait(n)`. `me.useSkill()` only when `skillCd === 0`.
- **Gates:** `BURST ≤ 4`; passable tiles are only `.` and `g`; `go` is not queued into a cell a rival already occupies. H1.1 shield-dump fire is not in this model.
- **Loadout / mix notes:** shield only.
- **Metrics:** star pickups, early center deaths, shield vs `hit_taken`. The expert roll-up already saw stars land and a center death on `e5598719` seat 0; this version is not a new posting.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| H1.0.x | `dev` | Naked star abort, critical `hp <= 1`, center pre-cast | Not posted. Expert 4-match roll-up; kill-gate 1/4 on `e5598719` seat 0. H1.1 parked. |
| H1.0-shield | `dev` | Shield, survive, short star bursts | Superseded on `dev` by H1.0.x. Not posted. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
