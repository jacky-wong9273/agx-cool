# Multiplayer Tank Battle — model

Competition: `tank-3-melee` · id `4e549814-238e-529f-a048-6dc71fadd109` · rules `rsi-tank-3.1`  
Shipping runscript: `tank/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model

- **Status:** H1.0-shield on `dev` only (not a `main` ship, not posted to agx.cool).
- **Hypothesis in play:** Shield loadout, survival before greed. On the last life, an incoming shell is answered before anything else. Otherwise: incoming shell, then a free shot, then the star in a short burst, then supply or wait. The v0 controller camped `game.center`; this one does not.
- **Intent:** Stay alive long enough to convert clear lanes and to pick up the star without a committed dive into the center.
- **Entrypoint:** official kit `act(o)` → `onIdle(me, rivals, game)` in `tank/runscript.js`. `LOADOUT='shield'` is emitted by the kit on `o.first` (not a raw `{commands}` body).
- **Kit contract:** hull movement is `me.face(0..3)` + `me.go(n)`. Facing is `me.hull` (0..3); position is that hull’s cell. `game.headings[dir]` is a `[dx, dy]` pair for shell dir 0..7. Aim is `me.aimAt(tgt.x, tgt.y)` then `me.fire()`. Idle is `me.wait(n)`. `me.useSkill()` only when `skillCd === 0`.
- **Gates:** `BURST ≤ 4` go commands per decision; abort the star when the last life is under threat; walk only tiles the kit calls passable (`.` and `g`).
- **Loadout / mix notes:** shield only.
- **Metrics (read from traces, not yet collected):** star pickups, early center deaths, shield vs `hit_taken`.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| H1.0-shield | `dev` | Shield, survive, short star bursts | Not posted. Metrics: star pickups, early center deaths, shield vs hit_taken. |
| v0 | main templates | — | Official example_code |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
