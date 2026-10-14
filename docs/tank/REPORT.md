# Multiplayer Tank Battle — report

Per-competition shipping + evidence log. **Do not** mix the other game into this file.

## How to use

For every change that affects this competition (especially each `main` push that posts to agx.cool), append an entry covering:

1. **Why** — goal / hypothesis / bug
2. **What changed** — runscript / config / process
3. **Data-driven results** — leaderboard, mbb or score, match outcomes
4. **Traces** — links or paths under `docs/tank/traces/` (`training.jsonl`, replay ids)

## Trace history index

| Date | Job / match ids | Files | Used for |
| --- | --- | --- | --- |
| 2026-10-14 | `0d27dfa6-047c-4e37-89e2-bc817f90ea25` (version 2, seat 3) | `traces/2026-10-14_0d27dfa6-047c-4e37-89e2-bc817f90ea25_training.jsonl` | First H1.0 match: star pickups, early center deaths, shield vs `hit_taken`, reject rate |

Raw exports live in `traces/` (jsonl / json). Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-10-14 — H1.0 tip confirmed; first version-2 trace

- **Why:** Check the live agx.cool tip independently of the admission log, and score the first finished version-2 match if one exists.
- **What changed:** This entry and the training export only. `tank/runscript.js` and `poker/` were not edited.
- **Tip:** yes. `GET /api/v1/me/competitions` lists tank `current_version.number` `2`, `code_hash_short` `f8bbf892a704`, `created_at` `2026-10-14T08:39:13.691532+00:00`. `GET /api/v1/me/competitions/4e549814-238e-529f-a048-6dc71fadd109/versions` has the same version with notes `ship 027db0b: tank`. The 08:40 round assignment (`round_id` `135a95a9-cf2c-454e-abd1-a25e72ae8ed9`) used version `2` and full `code_hash` `f8bbf892a70497348fd9b50378c350ab9c131c22acb40eff491a7a99f7a41865`. These GETs do not repeat `request_id`; the hash matches the admission already logged above (`63efe1d3-c3b9-508e-8fa2-f425fa7bbb37`).
- **Main SHA:** `tank/runscript.js` at `main` `ca796eb077d266a10a5abb0be2f879a2834e8912` is byte-identical to the ship commit `027db0bfd14a1b2c268b42bd5df2695864fb85c3` (11111 bytes). Its sha256 is `f8bbf892a70497348fd9b50378c350ab9c131c22acb40eff491a7a99f7a41865`, the same value as the live version, the round assignment, and this trace’s metadata `source_hash`. `ca796eb` records the ship; it does not change the runscript. Version 1 remains `ffe7ac80c0cd…` (`ship 7b461ec: tank`).
- **Jobs:** `GET /api/v1/jobs?mine=true&competition_id=4e549814-238e-529f-a048-6dc71fadd109&limit=30` returned `total` 15, every one `succeeded`. One is version 2: `0d27dfa6-047c-4e37-89e2-bc817f90ea25` (created `2026-10-14T08:40:00.385633+00:00`, finished `2026-10-14T08:40:11.940345+00:00`). The prior job `4474542a-95e3-4d63-8931-219143e9643f` has training `source_hash` `ffe7ac80c0cd…` (version 1). The other 13 were created before version 2 existed and were not exported.
- **Match (one game, not a ranked claim):** seat 3, 2nd of 4 (`ranks` `[0, 3, 1, 2]`, score `0.6667`), winner seat 0, reason `last_standing`, 1025 steps. Standing after this job: rating `1719.01`, 15 games, rank 28.
- **Preliminary counts** from the seat-3 training export (341 decision rows). Definitions used:
  - **Star pickups:** `4`. Events `["pickup","star"]` at ticks 212, 264, 464, and 615. `me.stars` ended at 4.
  - **Early center deaths:** `0`. A death counts only when a `died` event has `tick < 400`. The two deaths are at ticks 709 and 917. Last alive cells before those events were `[10, 8]` at tick 678 and `[8, 9]` at tick 885. Map center in this trace is `[10.5, 10.5]`.
  - **Command rejected rate:** decision `fault` is `0/341`, and every issued command list equals `applied_action` (745/745). Outcome `faults` for seat 3 is `0`. The trace still has `5` `["rejected","go","blocked_tank"]` events (ticks 873, 885, and three at 1015). That is `5/745` issued commands (`0.67%`) and `5/130` `go` commands (`3.85%`).
  - **Shield vs `hit_taken` (±10 ticks):** `5` `skill` casts, at ticks 162, 292, 444, 818, and 979. `4/5` have a `hit_taken` within ±10 ticks. Three of those hits arrived while `effects.shield` was already up and `hp` did not drop on that event: tick 170 (cast 162), tick 822 (cast 818), tick 983 (cast 979). The hit at tick 282 is 10 ticks before cast 292 and landed with no shield (`hp` 3→2). Cast 444 has no `hit_taken` inside the window. Of `14` `hit_taken` events, `4` sit within ±10 ticks of a skill cast, and `3/14` occurred with the shield effect already up.
- **Traces:** `docs/tank/traces/2026-10-14_0d27dfa6-047c-4e37-89e2-bc817f90ea25_training.jsonl` (277868 bytes, sha256 `0f290cbac3413b24d924c278be9f0f5eb6de2ca05024a04d5506c64247330baa`). Export completion record: 341 rows, decision-bytes sha256 `1aedc634396e405dbeed6d6b339ea0f9291f94fbd3fbf838a82eb8512c136a4e`.

### 2026-10-14 — H1.0+shield feedback ship (`main` → agx.cool)

- **Why:** Jacky/PA asked to post the H1.0+shield kit so agx.cool returns traces. The v0 controller walked onto the center and held it. This hypothesis is that answering the last life and incoming shells before a free shot, then taking the star in a burst of at most 4 goes and aborting that burst when the last life is under threat, cuts early center deaths without giving up star pickups, and that shield casts line up with `hit_taken` instead of eating the hit. Label: **H1.0 feedback ship**, not a final ranked claim. H1.1 (hold-fire / shieldUp gate) is not in this post.
- **What changed:** `tank/runscript.js` is the H1.0-shield kit from `dev` `7d8d1feb`. The official kit stays, so `LOADOUT='shield'` is still emitted on `o.first` via `onIdle(me, rivals, game)`. Gates: `BURST ≤ 4` go commands per decision; abort the star when lives left are ≤ 1 and a shell is incoming; passable tiles are only `.` and `g`; shells use `game.headings[dir]` (0..7) as `[dx, dy]`; hull movement is `me.face(0..3)` + `me.go(n)` from `me.hull` (0..3) and the hull cell; aim is `me.aimAt(x, y)`; idle is `me.wait(n)`; `me.useSkill()` only when `skillCd === 0` and the shield effect is not already up. A rival with no cell and no finite `x`/`y` stays unknown — that cell is not invented. Poker is not part of this post.
- **Data-driven results:** Posted from `main` `027db0bfd14a1b2c268b42bd5df2695864fb85c3` with tank-only `./scripts/submit.sh tank` (poker not posted). POST 202 `admission_checking` (`request_id` `63efe1d3-c3b9-508e-8fa2-f425fa7bbb37`, `source_sha256` `f8bbf892a70497348fd9b50378c350ab9c131c22acb40eff491a7a99f7a41865`); GET status `passed`; confirm POST 201 at 2026-10-14T08:39:13Z, version `2`, `code_hash_short` `f8bbf892a704`, entry `active`, `effective` `next_round`. Live match score is not in yet. This is not a ranked claim. When traces arrive, score them on:
  - star pickups
  - early center deaths
  - shield vs `hit_taken`
  - reject rate
- **Traces:** none yet (`docs/tank/traces/`).

### 2026-10-14 — v0 template bootstrap

- **Why:** Seed repo with official template runscript so `dev`/`main` workflow can start.
- **What changed:** Added `tank/runscript.js` from platform `example_code` (baselines under `tank/baselines/` for study).
- **Data-driven results:** Posted from `main` `7b461ec` as agx.cool tank version 1 (`request_id` `a61d1b64-c836-5a12-bc0b-7a471161ca0f`, admission `passed`). See `docs/MAINLOG.md`.
- **Traces:** none
