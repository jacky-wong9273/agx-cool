# Multiplayer Tank Battle — model

Competition: `tank-3-melee` · id `4e549814-238e-529f-a048-6dc71fadd109` · rules `rsi-tank-3.1`  
Shipping runscript: `tank/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model

- **Status:** **H1.0+shield feedback ship** on `main` `027db0bfd14a1b2c268b42bd5df2695864fb85c3` → agx.cool tank **version 2** (`request_id` `63efe1d3-c3b9-508e-8fa2-f425fa7bbb37`, admission `passed`, entry `active`, `effective` `next_round`). This post is how we collect traces. It is an H1.0 feedback ship, not a final ranked claim, and it is not H1.1.
- **Hypothesis in play:** Shield loadout, survival before greed. On the last life, an incoming shell is answered before anything else. Otherwise: incoming shell, then a free shot, then the star in a short burst, then supply or wait. The v0 controller camped `game.center`; this one does not.
- **Intent:** Stay alive long enough to convert clear lanes and pick up the star without a committed dive into the center. Live traces should show whether that holds: star pickups, early center deaths, shield casts vs `hit_taken`, and command reject rate.
- **Source:** `dev` tip `7d8d1feb` (`dev: tank H1.0-shield`). Same kit; this `main` copy is the feedback post.
- **Entrypoint:** official kit `act(o)` → `onIdle(me, rivals, game)` in `tank/runscript.js`. `LOADOUT='shield'` is emitted by the kit on `o.first` (not a raw `{commands}` body).
- **Kit contract:**
  - Hull movement is `me.face(0..3)` + `me.go(n)`. Facing is `me.hull` (0..3); position is that hull’s cell.
  - Shell vectors are `game.headings[dir]` = `[dx, dy]` for dir 0..7. A hull facing is not an 8-way index.
  - Aim is `me.aimAt(x, y)` then `me.fire()`. Idle is `me.wait(n)`.
  - Passable tiles are only `.` and `g` (`game.passable`).
  - Short path bursts: at most 4 `go` commands per decision.
  - Last-life abort: when lives left are ≤ 1 and a shell is incoming, skip the star burst.
  - Absent rivals are unknown: a rival is avoided only when it has a cell or finite `x`/`y`. Missing positions are not invented.
  - `me.useSkill()` only when `skillCd === 0` and the shield effect is not already up.
- **Not in this ship:** H1.1 hold-fire, and any shieldUp gate that withholds fire until the shield is up.
- **Loadout:** shield only.
- **Metrics this post is for (from traces; not a ranking):** star pickups, early center deaths, shield vs `hit_taken`, reject rate.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| H1.0+shield | `main` `027db0b` (kit from `dev` `7d8d1feb`) | Shield, survive, short star bursts | Feedback ship. agx.cool version 2. Not a final ranked claim. Not H1.1. |
| v0 | main templates | center camp + long star path | Official example_code. Posted earlier as agx.cool tank version 1. |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
