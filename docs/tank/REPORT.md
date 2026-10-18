# Multiplayer Tank Battle — report

Per-competition shipping + evidence log. **Do not** mix the other game into this file.

## How to use

For every change that affects this competition (especially each `main` push that posts to agx.cool), append an entry covering:

1. **Why** — goal / hypothesis / bug
2. **What changed** — runscript / config / process
3. **Data-driven results** — leaderboard, mbb or score, match outcomes
4. **Traces** — links or paths under `docs/tank/traces/` (`training.jsonl`, replay ids)

## Trace history index

| Date | Tip | Job / match ids | Files | Used for |
| --- | --- | --- | --- | --- | --- |
| 2026-10-15 | v6 `5ad16ec5f35e` (base for v7; blobs on PR #27) | `f73461f9-2e2e-4477-b6e1-a821450c3080`, `f24b2e11-d879-40da-8c35-f3c9d65cb29e`, `cd4d3fb0-139d-4a3f-9aa8-c32ebb1f9f62`, `f8ae1fde-13e7-44b7-8e19-a4752451ca22`, `827c76af-0450-4909-a3dc-e548073280f4`, `a24d0e70-1373-49ec-82d2-69d5e25f41aa`, `e5d2aa23-a2ca-4926-a8ae-2ac90062570d`, `cbfb5e5d-1001-4c32-bc70-1ba09c6e3e38` | `docs/tank/traces/2026-10-15_v6_*` on `cursor/tank-v6-live-tip-19fe` | Eight live v6 matches. Deaths 17/8, ring off-star 15/17, stars median 8.5. v7 why. |
| 2026-10-15 | field + v6 leads (PR #28 @ `efe1fb5`) | 500 jobs in `docs/tank/analysis/data/v7_job_ids.txt` on `cursor/tank-v7-leads`; v6 ids in `v6_ids.txt` | `docs/tank/analysis/2026-10-15_v7_leads.md` on that branch | d0 hp vs score, repair correlation, top10 fire rate. v7 what. |
| 2026-10-14 | v3 `4feadae11754` | `085e7fd3-c0d6-497e-8003-548378fc88cc` | `traces/2026-10-14_v3_4feadae11754_085e7fd3-c0d6-497e-8003-548378fc88cc_*` | Version 3 gate miss, seat 2: stars 1, early death tick 352, faults 0/271 |
| 2026-10-14 | v3 `4feadae11754` | `7b9315ca-b560-4108-8d83-b0b52cb243b8` | `traces/2026-10-14_v3_4feadae11754_7b9315ca-b560-4108-8d83-b0b52cb243b8_*` | Version 3 gate miss, seat 2: stars 1, early deaths 0, wait-only 86%, idle t596–1200 at `[4,17]`, faults 0/467 |
| 2026-10-14 | v3 `4feadae11754` | `f7e29dc2-1f48-4379-be89-ddd3736ac237` | `traces/2026-10-14_v3_4feadae11754_f7e29dc2-1f48-4379-be89-ddd3736ac237_*` | Version 3 gate miss, seat 0: stars 4, early death tick 384, faults 0/246 |
| 2026-10-14 | v3 `4feadae11754` | `8f76e226-fe63-469b-8dde-238b8a1ab63e` | `traces/2026-10-14_v3_4feadae11754_8f76e226-fe63-469b-8dde-238b8a1ab63e_*` | Version 3 gate miss, seat 2: stars 2, early deaths at 161 and 360, fire at t121 with `skillCd === 0` and `hp === 1`, faults 0/446 |

Raw exports live on `main` under `traces/` (the version-3 ship commit). This `dev` cut cites them and does not re-post. Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-10-15 — v7 low-hp ring exit on the v6 star-farm (`dev` only, tip held)

- **Why:** Live tank v6 (`3c5a8fb`, agx version 6, code_hash `5ad16ec5f35e`) missed the death gates on the eight ranked matches in PR #27. Deaths per match **2.125** (17/8) against a bar of 1.80. Ring deaths at 1 hp off a star cell **15/17 = 88.2%** against a bar of 50%. Stars median **8.5**, place median **1.5**, wins **4/8**, faults **0**, fire in every match (27–50), ticks at 1 hp median **152.5**. PR #28 rescores the same jobs: time at 1 hp is **24.0%** of alive ticks pooled, median share **27.5%**, against an 18% bar. All 17 deaths were at hp 1 on open `.` with no shield; 16/17 were inside Chebyshev 3 of center; 14/17 killers were at distance ≤ 2; 9/17 had a repair 5–8 cells away that was not taken; 0/17 were within 10 ticks of a star pickup. On the 500-match field (PR #28, all_field n=1976), d0 hp lost of 0 scores **19.6** and ≥3 scores **12.7** (Spearman **−0.29**). us_v6 d0 hp is **1.88**, the worst group in that table. Early proximity goes the other way (Spearman **+0.16**). Top10 fire **44** shots to our **38**, and finishing-kill share does not separate top from bottom (26% vs 27%). Plan: `docs/tank/PLAN_v7.md`.
- **What changed:** `tank/runscript.js` is the v6 file at `3c5a8fb` plus the AD edits. `tank/sim/` comes from that same SHA so the smoke harness exists on this branch. Loadout stays `shield`. The cloak script that was on `dev` (`418d984`) is replaced; it is not the v7 base.
  - D2 still steps off a rival within 4 with a clear line after a star we are taking. A 1 hp ring threat steps off before that star.
  - Repair radius 8 → 10 route steps. A route that enters a cell a rival within 3 can shoot is refused. If we are already on that line, the call sidesteps first.
  - D1 star ban is unchanged: hot center star at 1 hp with the shield down and on cooldown, unless we are 6 ticks ahead and the star cell has no line.
  - D5 cover stays. While the ring threat is on, the covered cell is outside Chebyshev 3.
  - Ammo reserve 2 → 1: full-hp targets are legal at ammo ≥ 1, and a crate is fetched only when ammo < 1.
  - At 1 hp with the shield down and on cooldown, a rival within 3, or a shield/boost rival within 5, leaves the ring (kit within 10, star or no star, then cover at distance 4–5). Shield/boost is inferred from effects, because rival observations have no loadout field.
  - Ticks 0–120 with the shield down do not fire. A ready shield casts before a step that would newly enter 4 cells of a rival.
  - Speech is one tag, `v7:` plus the hull id, at most 40 characters. `+E0` marks a withheld early shot.
- **Data-driven results:** No new ranked matches. Not on `main`, not sent to agx.cool. v6 above is the evidence for the change, not a score for v7. Tip stays held. Local smoke (`node tank/sim/smoke.js` on the eight PR #27 `2026-10-15_v6_*_training.jsonl` files): **SMOKE PASSED**. 1,717 calls, invalid **0**, thrown **0**, caught **0**, fire in 288 decisions, p99 1.532 ms, source 38,272 bytes. Mirror ×4: faults **0**, longest idle **34**, every seat fires (min 19), 112 stars in 8 matches. That is a legality check, not a live gate.
- **Traces:** PR #27 `docs/tank/traces/2026-10-15_v6_<jobId>_{training.jsonl,replay.json,job.json}` and `docs/tank/traces/2026-10-15_v6_5ad16ec5f35e_submission.json`. PR #28 `docs/tank/analysis/2026-10-15_v7_leads.md` at `efe1fb5`. This branch does not re-copy those blobs.

### 2026-10-14 — H1.0.z cloak Ambush (`dev` only, tip-v4 candidate)

- **Why:** Expert locked Ambush v4 after the version-3 shield tip missed. Roll-up of the four `2026-10-14_v3_4feadae11754_*` matches: kill-gate **3/4** (version 2 was **1/4**), stars **1, 1, 4, 2 median 1.5** (bar was ≥ 3), faults **0**, wait **~71%**, grass **≤ 2.2%**. `7b9315ca` still had 3 lives and spent ticks 596–1200 waiting on open `[4, 17]`. `8f76e226` tick 121 fired while cloak was ready and the hull was at 1 hp. H1.0.x range-4 naked abort plus critical waits produced that miss. Jacky’s override drops shield. The platform axis is Ambusher (grass and cloak); `tank/baselines/ambusher.js` is the in-repo pattern. The live rules panel supplies the star ring, stationary pickups, arena symmetry, fire reveal, and the supply orbit. H1.1 stays parked.
- **What changed:** `tank/runscript.js` loadout is `cloak`. The kit still emits it on `o.first`. Shield pre-cast, `effects.shield`, and critical-shield center entry are gone. Decision order is survive, cloak, star, one shot, hide, supply, `wait(1)`.
  - Cloak when `skillCd === 0` before a star, when `dC ≤ 5`, when a rival within 6 has a clear shot in the open, or when a shell is incoming. No fire in that same decision.
  - Stars come from global `pickups`. With no pickup for 50 ticks, path to one free cell of the five (floored center plus axial ring 3). Stand still to collect. Naked paths do not enter `dC ≤ 4`.
  - Chebyshev-1 contact aborts a cloaked star only if that rival has line of sight. Opaque `b` / `m` / `s` still hides.
  - The shot is the lowest visible hp, angled when a brick sits on the cardinal ray. `hp ≤ 1` cloaks or breaks line of sight and does not star, center, or snipe.
  - After fire, move to mid-ring grass or behind cover. Grass does not hide a clear shot for 5 ticks.
  - Home is passable `g` at `dC` 3–7 (5–7 while naked). Eight waits, or 50 idle ticks with lives left, forces a den or a star.
  - Supply crates at `tick % 150 === 75` (ammo, then repair). Stand still on the crate.
  - Map dens and star cells are rebuilt from `o.map` each match. Passable tiles stay `.` and `g`. `BURST ≤ 4`. No `go` onto a rival or a bomb. Poker is untouched.
- **Data-driven results:** None for this cut. Not on `main`, not sent to agx.cool, not a ranked claim. Version 3 above is the evidence for the change, not a score for cloak. Tip-v4 targets, still unmeasured: early `died` ≤ 1/4, stars median ≥ 3, wait ≤ 45%, grass ≥ 15%, no idle span ≥ 50 ticks with lives left, place median ≤ 2, faults 0. Re-score when PA posts tip version 4 from this `dev` SHA.
- **Traces:** version-3 training, replay, job, and `2026-10-14_v3_4feadae11754_submission.json` on `main`. No new cloak export.

### 2026-10-14 — H1.0.x (`dev`, later shipped on `main` as version 3)

- **Why:** Expert call from 4 v2 traces. Kill-gate fired 1/4 on match `e5598719` seat 0: early center deaths while `skillCd` was high, naked at or near the center with rivals. Stars still worked under H1.0-shield. H1.1 (shield-dump fire) stays parked. These three gates were the shield response to that roll-up. The version-3 post then missed; see the H1.0.z entry.
- **What changed:** `tank/runscript.js` policy was H1.0.x on top of H1.0-shield. `LOADOUT='shield'`. Abort the star when naked and a rival is within 4, or a shell is on the route. `hp ≤ 1` will not take the star or walk a non-repair burst into the center. Pre-cast `useSkill()` before a burst into center radius 4.
- **Data-driven results:** Posted from `main` as agx.cool version **3**, `code_hash_short` `4feadae11754`. Four-match roll-up: kill-gate **3/4**, stars median **1.5**, faults **0**, wait **~71%**, grass **≤ 2.2%**. Not a passing tip.
- **Traces:** `traces/2026-10-14_v3_4feadae11754_*` on `main`.

### 2026-10-14 — H1.0-shield (`dev`, version 2 on `main`)

- **Why:** Short bursts plus a last-life abort, instead of camping the center. Shield casts were meant to line up with `hit_taken`.
- **What changed:** Shield loadout, `BURST ≤ 4`, star abort on last life under threat, passable `.` and `g`, `me.face` + `me.go`, `me.aimAt` then `me.fire()`.
- **Data-driven results:** Version 2 (`f8bbf892a704`): stars 4, 3, 4, 5 (median 4); kill-gate 1/4 on `e5598719`; faults 0.
- **Traces:** version-2 training files indexed on `main`.

### 2026-10-14 — v0 template bootstrap

- **Why:** Seed repo with official template runscript so `dev`/`main` workflow can start.
- **What changed:** Added `tank/runscript.js` from platform `example_code` (baselines under `tank/baselines/` for study).
- **Data-driven results:** Posted from `main` as agx.cool tank version 1.
- **Traces:** none
