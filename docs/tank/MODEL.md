# Multiplayer Tank Battle — model

Competition: `tank-3-melee` · id `4e549814-238e-529f-a048-6dc71fadd109` · rules `rsi-tank-3.1`  
Shipping runscript: `tank/runscript.js` · branch policy: develop on `dev`, ship from `main`

## Current model

- **Status:** **sc1** tuned scripted controller, landed as `tank/runscript.js` on 2026-11-06 from [PR #122](https://github.com/jacky-wong9273/agx-cool/pull/122) @ `33e3171002a154a945d362228be1a3d98d2f07d5` (`tank/scripted/candidates/sc1.js`). sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes). Jacky skipped the TEST A–B–C–A′ path and asked for this MAIN tip directly. Posted from `main` `dca7e2c` as agx.cool tank **version 8** (`code_hash` `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`, `request_id` `262cddd7-b8e4-5c8b-8e6c-d6807541c91b`, entry `active`, `effective` `next_round`, created `2026-11-06T05:01:05.564344+00:00`). The first assigned match is `a43808fe-c163-434e-9aea-5317b17b9e72` at `2026-11-06T05:05:03Z`. Before the overwrite, the file on `main` was the v8.6 `net_08` TEST net (`e2a26cd7c0db55b1f39bdbb3cefbedb4cfee486c4ef4cdaab57384371398d1d1`), and the live MAIN account was still tank version 7 (`f3cc65aa…`). The 50-match gate on 2026-11-06 20:32 HKT **kept** this file: sc1 point rating 3200 against v7’s previous-50 rating 2120. Live version was still 8 at that read. The 2026-11-07 12:40 HKT cycle **kept** the same bytes again: 283 succeeded matches from `a43808fe` through `ca4c09bc` hash to this file, decision faults are 0, and the 274-match sc1 window’s `live.py rate` point rating is 2540 against v7’s 2130.
- **Why:** The stock official controller beat frozen MAIN v7 in the platform sim, and a derivative-free search on simulated place (no reward shaping, no net, no GPU) produced sc1. The dig’s final gates, on streams the tuner never saw, put sc1 ahead of v7 and ahead of stock controller. Details and the offline table are in the dig on that commit (`docs/tank/DIG_sc1.md`). This file records the shipping behaviour.
- **What it does:** Shield loadout. First speech is `sc1`, so replays can tell these seats from stock controller. Decision order is the controller’s, with the tuned thresholds in `P` written into the file (no `__SC_PARAMS` at runtime). It does not step onto a rival’s firing line (`approachR` 0). It holds anywhere within 6 of the center and, inside that hold, steps to a cell no visible rival has a line onto. Routes are turn-aware. Fire range is 8.353, a shot is queued when `fireCd <= 2`, shots under 0.581 × the v7 hit-table floor are skipped, and unshielded fire waits until tick 21. Shield look-ahead is 14 half-steps at radius 0.449. It casts at hp 1 with a rival within 9.421, or when a rival within 2 has a clear line, one cast per call, and it dodges while shielded. Stars are capped at 27 route cells, kits at 16, ammo restocks at 1 shell, and a kit is taken before a star at 1 hp. `lowRetreatHp` is off, so the v7 ring-exit is not in this file. The full `P` block is in `docs/tank/traces/2026-11-06_sc1_ea180f6d482e_tip.json`.
- **Entrypoint:** official kit `act(o)` → `onIdle(me, rivals, game)`. `LOADOUT` is `shield`, emitted by the kit on `o.first`.
- **Keep or rollback:** Decided **KEEP** on 2026-11-06 20:32 HKT. At 50 rated MAIN matches, sc1’s `live.py rate` point rating was 3200 and v7’s last 50 before the switch was 2120 (scale s = 925, seed 7, 300 bootstraps). Kept again on 2026-11-07 12:40 HKT: the full sc1 window rates 2540 against v7’s 2130 (s = 1000, seed 7, lower bound +100; seed 11 lower bound +90), and the blocks after the first 50 stay above v7 on the point rating with lower bounds below zero. `tank/v7_control.js` (sha256 `2ed1c7b4cbe94a9be677246ef62ac90d67b5102578cef0376e99a5cce9d5fa11`) stays the rollback blob and was not posted. Windows, hashes, and the rate output are in `docs/tank/traces/2026-11-06_20hkt_sc1_first50_keep.json` and `docs/tank/traces/2026-11-07_12hkt_keep.json`.
- **Not in this model:** Poker. The v8.6 net. TEST-account posts.

### Previous current model (H1.0.x, no longer shipping)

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
| sc1 | `main` `dca7e2c` bytes from `33e31710` `sc1.js` | Tuned controller: wide covered hold, no approach, patient fire | agx.cool tank version 8, sha256 `ea180f6d482e…`. **Kept** 2026-11-06 20:32 HKT: first-50 `live.py rate` 3200 > v7 2120. **Kept** again 2026-11-07 12:40 HKT: 283 hashed matches, full-window rating 2540 vs v7 2130. Rollback file `tank/v7_control.js` was not posted. |
| v8.6 net_08 | file on `main` from `82cbdcb` (not the live MAIN version) | Learned net | sha256 `e2a26cd7…`, 777,605 bytes. Was the `tank/runscript.js` bytes before sc1. Live account stayed v7. Not posted by the 2026-10-18 layout commit. |
| v7 | `main` `922598a` from `17b0d91` | v6 star-farm plus ring exit and line-guarded repair | agx.cool tank version 7, `f3cc65aa…`. Live MAIN tip until sc1 confirms. |
| H1.0.x | `main` (kit from `dev` `c8cb4ef`) | Naked star abort, critical `hp <= 1`, center pre-cast | First ranked H1. agx.cool tank version 3. Grounded in the four version-2 traces above (kill-gate 1/4, stars median 4, faults 0). H1.1 parked. |
| H1.0+shield | `main` `027db0b` (kit from `dev` `7d8d1feb`) | Shield, survive, short star bursts | Feedback ship. agx.cool version 2. Superseded by H1.0.x. |
| v0 | main templates | center camp + long star path | Official example_code. agx.cool tank version 1. |

Update this file whenever the shipping algorithm’s intent changes. Keep tank and poker models separate — never merge them.
