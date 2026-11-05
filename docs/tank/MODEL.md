# Multiplayer Tank Battle — model

Competition: `tank-3-melee` · id `4e549814-238e-529f-a048-6dc71fadd109` · rules `rsi-tank-3.1`  
Shipping runscript: `tank/runscript.js` · branch policy: develop on `dev`, ship from `main`

Train note (2026-11-05 seed): tank v8* trainers are removed from `seed/v8-v11-hybrid`. Why they are not the next train: [FINDINGS_v8_superseded.md](FINDINGS_v8_superseded.md). This file is the shipping-runscript history. `tank/runscript.js` was not edited by that seed.

Dig note (2026-11-05): the scripted line is `tank/scripted/` ([DIG_sc1.md](DIG_sc1.md)). Its tuned candidate `sc1` is built for TEST and has not been posted. The shipping model below is unchanged until a tip.

## Current model

- **Status:** **H1.0.x** on `main` `e6d14be76be006b52af9743a1d83b6a72ea920a6`, shipped as agx.cool tank **version 3** (`code_hash` `4feadae11754c6f3c12ac4cf45c142d3cb55b1d09b427cdfcd6975853178c814`, `request_id` `4c6a8c2d-cb7b-5ca6-9742-3e5b8109a03d`, entry `active`, `effective` `next_round`, created `2026-10-14T09:18:38Z`). This is the first ranked H1. Version 2 stays the H1.0+shield feedback ship (`code_hash` `f8bbf892a70497348fd9b50378c350ab9c131c22acb40eff491a7a99f7a41865`, `main` `027db0b`). Source of the gates: `dev` `c8cb4ef`. H1.1 (shield-dump fire) stays parked.
- **Why (version-2 traces):** Four finished version-2 matches, all `source_hash` `f8bbf892a704…`. Star pickups are `["pickup","star"]`. An early center death is a `died` event with `tick < 400`. A kill-gate match is one whose early-center count is greater than zero. Decision faults are `fault` true over decision rows.

  | Job | Seat | Stars | Early center died (tick < 400) | Decision faults | Kill-gate |
  | --- | --- | --- | --- | --- | --- |
  | `0d27dfa6-047c-4e37-89e2-bc817f90ea25` | 3 | 4 | 0 | 0/341 | no |
  | `e5598719-1d80-49cf-b0a7-813a0924a273` | 0 | 3 | 2 (ticks 230, 393) | 0/207 | yes |
  | `6e885711-5b5c-4424-813c-72d3f2c11591` | 1 | 4 | 0 | 0/197 | no |
  | `2f764e42-f8c2-4211-b571-072d0d35cb05` | 3 | 5 | 0 | 0/261 | no |

  Kill-gate **1/4** (only `e5598719`). On that match the last alive cells before the early deaths were `[10, 8]` at tick 199 and `[12, 10]` at tick 360, next to center `[10, 10]`, with the shield down and `skillCd` high. Stars still landed: counts 4, 3, 4, 5, **median 4**. Legal/decision faults **0** on every match. Files are under `docs/tank/traces/`.
- **Hypothesis in play:** H1.0-shield, plus three gates aimed at that naked center death. Shield loadout. An incoming shell is shielded if `skillCd === 0`, then sidestepped. Last life under fire, and `hp <= 1` even with lives left, does not fall through: break the shell ray or wait. Then a free shot. Then the star in a burst of at most 4, unless aborted. Then supply or wait. No center camp.
- **Star abort:** last-life + incoming threat stays. Also abort when naked — `skillCd > 0` and the shield effect is down — and (any rival’s Chebyshev or manhattan distance ≤ 4, or any non-own shell is on a path toward our cell or on the route to the star). A shield that is still up may take the star.
- **Critical hull:** `me.hp <= 1` uses that same under-fire priority even when `lives > 1`. Do not take the star while critical, and do not walk a non-repair burst into the center. Repair may enter the center only when the shield is already up or `skillCd === 0` (so the pre-cast can land first).
- **Center pre-cast:** if a go-burst moves closer to `game.center` and the start or end cell is inside Chebyshev radius 4, and `skillCd === 0` and the shield is not already up, `useSkill()` before `face` + `go`.
- **Intent:** Cut the early-center death rate below the version-2 **1/4** kill-gate, keep star median **≥ 3**, and keep legal faults at **0**.
- **Entrypoint:** official kit `act(o)` → `onIdle(me, rivals, game)` in `tank/runscript.js`. `LOADOUT='shield'` is emitted by the kit on `o.first` (not a raw `{commands}` body).
- **Kit contract:** hull movement is `me.face(0..3)` + `me.go(n)`. Facing is `me.hull` (0..3); position is that hull’s cell. `game.headings[dir]` is a `[dx, dy]` pair for shell dir 0..7. Aim is `me.aimAt(tgt.x, tgt.y)` then `me.fire()`. Idle is `me.wait(n)`. `me.useSkill()` only when `skillCd === 0`. Passable tiles are only `.` and `g`. `go` is not queued into a cell a rival already occupies (`cell` and floored `x,y`).
- **Loadout:** shield only.
- **Metrics:** star pickups, early center deaths (`died` and `tick < 400`), shield vs `hit_taken`, decision faults. First four version-3 matches (`085e7fd3`, `7b9315ca`, `f7e29dc2`, `8f76e226`): kill-gate 3/4, stars 1, 1, 4, 2 (median 1.5), decision faults 0. Counts and paths are in `docs/tank/REPORT.md`.

## Model history

| Version | Branch tip | Hypothesis | Notes |
| --- | --- | --- | --- |
| H1.0.x | `main` (kit from `dev` `c8cb4ef`) | Naked star abort, critical `hp <= 1`, center pre-cast | First ranked H1. agx.cool tank version 3. Grounded in the four version-2 traces above (kill-gate 1/4, stars median 4, faults 0). H1.1 parked. |
| H1.0+shield | `main` `027db0b` (kit from `dev` `7d8d1feb`) | Shield, survive, short star bursts | Feedback ship. agx.cool version 2. Superseded by H1.0.x. |
| v0 | main templates | center camp + long star path | Official example_code. agx.cool tank version 1. |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
