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
| 2026-10-17 | versions 1–7 | 778 own succeeded jobs (264 new), newest `2026-10-17T01:25:00Z` | `data/tank/version_*_consolidated.json` | Daily incremental export |
| 2026-10-16 | versions 1–7 | 514 own succeeded jobs, newest `2026-10-16T02:15:00Z` | `data/tank/version_*_consolidated.json` | First consolidated export |
| 2026-10-14 | v3 `4feadae11754` | `085e7fd3-c0d6-497e-8003-548378fc88cc` | `traces/2026-10-14_v3_4feadae11754_085e7fd3-c0d6-497e-8003-548378fc88cc_*` | Version 3 gate miss, seat 2: stars 1, early death tick 352, faults 0/271 |
| 2026-10-14 | v3 `4feadae11754` | `7b9315ca-b560-4108-8d83-b0b52cb243b8` | `traces/2026-10-14_v3_4feadae11754_7b9315ca-b560-4108-8d83-b0b52cb243b8_*` | Version 3 gate miss, seat 2: stars 1, early deaths 0, wait-only 86%, idle t596–1200 at `[4,17]`, faults 0/467 |
| 2026-10-14 | v3 `4feadae11754` | `f7e29dc2-1f48-4379-be89-ddd3736ac237` | `traces/2026-10-14_v3_4feadae11754_f7e29dc2-1f48-4379-be89-ddd3736ac237_*` | Version 3 gate miss, seat 0: stars 4, early death tick 384, faults 0/246 |
| 2026-10-14 | v3 `4feadae11754` | `8f76e226-fe63-469b-8dde-238b8a1ab63e` | `traces/2026-10-14_v3_4feadae11754_8f76e226-fe63-469b-8dde-238b8a1ab63e_*` | Version 3 gate miss, seat 2: stars 2, early deaths at 161 and 360, fire at t121 with `skillCd === 0` and `hp === 1`, faults 0/446 |

Raw exports live on `main` under `traces/` (the version-3 ship commit). This `dev` cut cites them and does not re-post. Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-10-17 — Daily incremental match export (~08:10 HKT)

- **Why:** Routine consolidate of own succeeded tank matches that settled after the 2026-10-16 export. Keep original job and training objects, one JSON array per version under `data/tank/` only.
- **What changed:** No runscript change. No tip and no submit. Re-listed versions 1–7 (no new tank version) and every own succeeded job, then appended job ids that were not already in the arrays. Only `data/tank/version_7_f3cc65aa0dbb_consolidated.json` changed. Versions 1–6 are unchanged.
  - version 1 `ffe7ac80c0cd` — 14 (unchanged)
  - version 2 `f8bbf892a704` — 8 (unchanged)
  - version 3 `4feadae11754` — 9 (unchanged)
  - version 4 `21f256bdaac2` — 21 (unchanged)
  - version 5 `20c1914c63ea` — 147 (unchanged)
  - version 6 `5ad16ec5f35e` — 81 (unchanged)
  - version 7 `f3cc65aa0dbb` — 234 → 498 (+264)
- **Data-driven results:** Export inventory, not a ranked claim. 514 → 778 succeeded matches (+264). Closing list newest `job.created_at` is `2026-10-17T01:25:00.642836+00:00`. Every new match is schema `agent-tournament.training-export.v2` and attributes by own-seat training metadata `source_hash` (`f3cc65aa0dbb`). Updated on draft PR #45 into `dev`.
- **Traces:** `data/tank/version_7_f3cc65aa0dbb_consolidated.json`.

### 2026-10-16 — First consolidated match export

- **Why:** Jacky asked for the first full export of every own succeeded tank match. Keep the original job object and the original training objects, and put one JSON array per version under `data/tank/` only.
- **What changed:** No runscript change. No tip and no submit. Seven files:
  - `data/tank/version_1_ffe7ac80c0cd_consolidated.json` — 14 matches
  - `data/tank/version_2_f8bbf892a704_consolidated.json` — 8 matches
  - `data/tank/version_3_4feadae11754_consolidated.json` — 9 matches
  - `data/tank/version_4_21f256bdaac2_consolidated.json` — 21 matches
  - `data/tank/version_5_20c1914c63ea_consolidated.json` — 147 matches
  - `data/tank/version_6_5ad16ec5f35e_consolidated.json` — 81 matches
  - `data/tank/version_7_f3cc65aa0dbb_consolidated.json` — 234 matches
  Each file is a JSON array of `{"job": <GET /api/v1/jobs/{id}>, "training": [<own-seat training.jsonl objects>]}`, ordered by `job.created_at`. `data/tank/` contains only these JSON files.
- **Data-driven results:** Export inventory, not a ranked claim. 514 succeeded matches, one per own job returned by the closing list (`mine=true`, `status=succeeded`). Newest `job.created_at` is `2026-10-16T02:15:00.598073+00:00`. Versions 1–7 all have at least one match. Rounds that settle after that list are not in this snapshot.
- **Traces:** Paths above. Job detail does not include our code hash. The hash is own-seat training metadata `source_hash`; the first 12 hex digits match `code_hash_short` on `GET /me/competitions/{id}/versions`. All 514 exports are schema `agent-tournament.training-export.v2`, with `export_complete.complete` true.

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
