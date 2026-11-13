# Main shipping log

## 2026-11-13 13:15 HKT — poker MAIN tip GUI-MOCK-1 (version 11)

Poker only. Tank was not edited and was not posted. TEST was not posted. No merge.

- **Why:** Jacky GO at 13:03 HKT, reaffirmed at 13:08 HKT, for the unchanged GUI-MOCK-1 policy at `faea8d788e3422dd6b4318ba472dc7ca0f22d38a`. Poker Expert had reproduced the locked-holdout PASS (1106/1283, faults 0).
- **What changed:** `poker/runscript.js` is the exact concatenation of `poker/gui_mock1/tables.js` and `poker/gui_mock1/bot.js`. sha256 `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`, 215,829 bytes. No inserted bytes and no table refit. Rollback stays MAIN v10, sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, 1,184,992 bytes, version 10. `tank/runscript.js` was not edited.
- **What posted:** MAIN `agx_cool_api_key` only. POST 202 `admission_checking` (`request_id` `54032a7d-033a-5f33-b569-4794dd771868`, `x-request-id` `3941e7db391f441c8518eb56e2b9a505`, `source_sha256` `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`). GET status `passed` (`x-request-id` `88fee1a46842416ebdfdadff2d952c01`). Confirm POST 201 (`x-request-id` `ea4c3f956f1b4f1eb1bca6a01502a7a7`) at `2026-11-13T05:15:22.159709+00:00`, version **11**, `code_hash_short` `94f279a8c5f8`, entry `active`, `effective` `next_round`. Separate `GET /me/competitions` (`7c3780db79a84ab9936a265d83c2d489`) shows poker `current_version` 11. `GET .../versions/11` (`8e4c570341894192a1560053bbc05379`) matches the file, 215,829 bytes. The assigned round stayed version 10. Tank stayed version 9. Receipt: `docs/poker/traces/2026-11-13_gui_mock1_submission.json`.

## 2026-11-08 12:22 HKT — tank sc1 KEEP (docs only)

Nothing was posted. `tank/runscript.js` stays sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` (17,027 bytes), live tank version 8. `poker/runscript.js` stays sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, live poker version 10. The fresh 46-match window rates 2220 against refit v7 at 2100, and the (v7 − fresh) bound stays below zero. Ledger: `docs/CYCLE_LEDGER.md`. Tank detail: `docs/tank/REPORT.md`. Poker stayed read-only: `docs/poker/traces/2026-11-08_12hkt_readonly.json`.

## 2026-11-06 20:32 HKT — tank sc1 first-50 KEEP (docs only)

Nothing was posted. `tank/runscript.js` and `poker/runscript.js` were not edited. The pre-registered tank gate kept sc1: `live.py rate` 3200 against v7’s previous 50 at 2120, n = 50 each, faults 0. Ledger: `docs/CYCLE_LEDGER.md`. Tank detail: `docs/tank/REPORT.md`. Poker stayed version 10; the read-only window is `docs/poker/traces/2026-11-06_20hkt_readonly.json`.

## 2026-11-06 — tank MAIN tip sc1 (skip TEST)

Tank only. Poker was not edited and was not posted. TEST blocks A–B–C–A′ were not posted. No GPU training.

- **Why:** Jacky tip-go 2026-11-06: tip tank MAIN with the tuned scripted controller sc1, and skip the TEST path. Source of the bytes and the MAIN steps is [PR #122](https://github.com/jacky-wong9273/agx-cool/pull/122) `cursor/tank-fresh-opinion-70f6` @ `33e3171002a154a945d362228be1a3d98d2f07d5`, `docs/tank/TIP_PATH_sc1.md` (MAIN) and `docs/tank/DIG_sc1.md`. Offline, sc1 beat frozen MAIN v7 (Δ place −1.211, upper bound −1.136 on 200 paired seeds). The live transfer was not measured. Jacky asked for MAIN directly.
- **What changed:** Before this overwrite, `tank/runscript.js` on `main` `1c8454a` was the v8.6 `net_08` TEST file, sha256 `e2a26cd7c0db55b1f39bdbb3cefbedb4cfee486c4ef4cdaab57384371398d1d1`, 777,605 bytes, last changed in `82cbdcb`. That is the expected file. It is not MAIN v7 (`f3cc65aa0dbbf4b28d515fa241bfc7f93cda75b17bf316ebe2a6690ef8671719`). Live tank on the MAIN account was still version 7. `tank/runscript.js` is now an exact byte copy of `tank/scripted/candidates/sc1.js` from `33e31710`: sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`, 17,027 bytes, TIP_GO `ea180f6d482e`. The built comment still says “not a MAIN tip”; the bytes were not edited to change it. `tank/v7_control.js` is the rollback file (sha256 `2ed1c7b4cbe94a9be677246ef62ac90d67b5102578cef0376e99a5cce9d5fa11`). The rest of `tank/scripted/` was not copied. `poker/runscript.js` stays sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`.
- **Keep or rollback (pre-registered before any sc1 MAIN match):** At 50 rated MAIN matches, keep sc1 only if its `live.py rate` rating on `jacky-wong9273` is above v7’s last 50 MAIN matches before the switch. Otherwise post `tank/v7_control.js` (v7 behaviour, this new hash). Rule, windows, and rollback bytes: `docs/tank/traces/2026-11-06_sc1_ea180f6d482e_tip.json`.
- **What posted:** From `main` `dca7e2cf10f32eb409fcf2118df2a07fcaaa8fa3`, `./scripts/submit.sh tank` with MAIN `AGX_COOL_API_KEY` (`notes` `ship dca7e2c: tank`). The test key was not used. Poker was not posted. POST **202** `admission_checking` (`request_id` `262cddd7-b8e4-5c8b-8e6c-d6807541c91b`, `source_sha256` `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`, `status_url` `/api/v1/competitions/4e549814-238e-529f-a048-6dc71fadd109/submission-check?source_sha256=ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`). `submit.sh` does not print the POST `x-request-id`. GET status **200** `passed` (`x-request-id` `d9d7f5333f6449e7a06c0c791f9426de`). Confirm POST through the same script **201** at `2026-11-06T05:01:05.564344+00:00`, version **8**, platform `code_hash` `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`, `code_hash_short` `ea180f6d482e`, entry `active`, `effective` `next_round`. `GET /me/competitions` tank `current_version` 8 (`x-request-id` `ae55262fc9854805b9295321659f0738`). `GET .../versions/8` source sha256 matches `tank/runscript.js`, 17,027 bytes (`x-request-id` `361c05b80b3347f5b640d0b2207d26ae`). The round already assigned at confirm stayed version 7 (`6d317fa3`, `2026-11-06T05:00:03Z`). The first version-8 round is job `a43808fe-c163-434e-9aea-5317b17b9e72`, created `2026-11-06T05:05:03.030117+00:00`. That time is the switch. v7’s last 50 rated matches before it are frozen in the tip trace. The keep-or-rollback call waits until sc1 has 50. Poker stayed version 10.

## 2026-10-18 — layout only, not a tip

Nothing was posted to agx.cool. `poker/runscript.js` (MAIN v9, sha256 `c85b255a1ced…`) and `tank/runscript.js` (v8.6 TEST tip, sha256 `e2a26cd7c0db55b1f39bdbb3cefbedb4cfee486c4ef4cdaab57384371398d1d1`) are unchanged from `main`.

- **Why:** Jacky’s locked layout. One folder per paradigm on `main`, data off `main`, one train branch per revision.
- **What changed:** Version source folders `poker/v8`, `poker/v9`, `poker/v10`, `tank/v8` through `tank/v8.7`. Match dumps removed from `docs/*/traces/`. Train lines are `train/poker-v10` and `train/tank-v8.7`, not this commit.
- **What posted:** Nothing. Do not submit this commit.


## 2026-10-17 — poker MAIN v9 → version 9

Poker only. Tank version 7 stays. The test key was not used.

- **Why:** Tip landed continuous net1_h4330000. [PR #59](https://github.com/jacky-wong9273/agx-cool/pull/59) squash `4157cfe2f8ec2edb1e82e48f2f147f0bb106590b` has AD tip-artifact PASS and land no-drift PASS. Skip TEST. Greedy +49.3245 mbb @ 4,330,000 hands from the [PR #58](https://github.com/jacky-wong9273/agx-cool/pull/58) export.
- **What changed:** Docs only after the post. `poker/runscript.js` and `tank/` were not edited. Verified sha256 `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36` (`code_hash` `c85b255a1ced1048`).
- **What posted:** From `main` `4157cfe2f8ec2edb1e82e48f2f147f0bb106590b`, `./scripts/submit.sh poker` with MAIN `AGX_COOL_API_KEY` (`notes` `ship 4157cfe: poker`). POST 202 `admission_checking` (`request_id` `83ddafa8-dfde-5726-92b1-ce1962659a4e`, `source_sha256` `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36`); GET status `passed` (`x-request-id` `92af02103fda453b93503b290dd579ae`); confirm POST 201 version **9**, platform `code_hash` `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36`, `code_hash_short` `c85b255a1ced`, `created_at` `2026-10-17T02:15:06.394388+00:00`, entry `active`, `effective` `next_round`. `GET /me/competitions` poker `current_version` 9 (`x-request-id` `3f4121f759f0424f8ce44c60e8133686`). Tank was not posted.

## 2026-10-17 — poker MAIN v9 runscript land (tip-prep)

Poker only. `tank/` was not edited. Nothing was posted to agx.cool.

- **Why:** Jacky GO: land continuous net1_h4330000 as the MAIN v9 tip runscript and skip TEST. AD tip-artifact PASS (illegal 0; continuous-v1; all-in when `canRaise` is false).
- **What changed:** `poker/runscript.js` is a byte copy of the [PR #58](https://github.com/jacky-wong9273/agx-cool/pull/58) export `poker/v9nn/export/net1_h4330000_cont.js`. sha256 `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36` (`code_hash` `c85b255a1ced1048`). Greedy +49.3245 mbb @ 4,330,000 hands. Source `.pt`: `poker/v9nn/runs/full_4080_20m/snapshots/net1_h4330000_mbb+49.pt`.
- **What posted:** Nothing. Shipping intent only. LIVE waits on the tip agent.

## 2026-10-15 — tank v7 → main version 7

Tank only. Poker version 7 (`72dbc29446d3`, created 2026-10-15T01:59:12Z) stays. `poker/runscript.js` was not edited and was not posted.

- **Why:** Tip tank v7 from `17b0d91` (PR #38) to the main account after the test-key admission hard-block pass. Live v6 (`5ad16ec5f35e`, agx version 6) died 2.125 times per match, and 15/17 deaths were at 1 hp on the center ring off a star. v7 keeps that shield star-farm and adds the ring exit and the line-guarded repair at 10 steps.
- **What changed:** `tank/runscript.js` on `main` is the file from `17b0d91`. sha256 `f3cc65aa0dbbf4b28d515fa241bfc7f93cda75b17bf316ebe2a6690ef8671719`. `docs/tank/REPORT.md` records the ship. Poker files were not edited.
- **What posted:** From `main` `922598ad701b48b9b30fd8ba057b75452a361e0d`, tank-only POST `/api/v1/competitions/4e549814-238e-529f-a048-6dc71fadd109/submissions` with `AGX_COOL_API_KEY` (`notes` `ship 922598a: tank`). POST 202 `admission_checking` (`request_id` `aaf3857a-aae7-5843-bf3c-9199b94e005d`, `x-request-id` `c3420b9e055240be8c9da2a0e9aa15ad`, `source_sha256` `f3cc65aa0dbbf4b28d515fa241bfc7f93cda75b17bf316ebe2a6690ef8671719`); GET status `passed` (`x-request-id` `96dcd65940af4d4c9b4583f36633c7d2`); confirm POST 201 version **7**, `code_hash_short` `f3cc65aa0dbb`, `created_at` `2026-10-15T06:48:34.543782+00:00`, entry `active`, `effective` `next_round`, confirm `x-request-id` `5fcd7ea43be849faa24f9d31b5c2718c`. Admission id is that `request_id`; no separate job id was returned. `GET /me/competitions` tank `current_version` 7. Poker was not posted. Receipt `docs/tank/traces/2026-10-15_v7_f3cc65aa0dbb_submission.json`.

## 2026-10-14 — tank H1.0.x → main version 3

Tank only. Poker H1-v2 at `b772e3e` stays (`poker/runscript.js` unchanged).

- **Why:** Version-2 traces (hash `f8bbf892a70497348fd9b50378c350ab9c131c22acb40eff491a7a99f7a41865`) scored early-center kill-gate **1/4**. `e5598719-1d80-49cf-b0a7-813a0924a273` seat 0 died at ticks 230 and 393 near center. Stars on the four matches were 4, 3, 4, 5 (median 4). Decision faults were 0. H1.0.x adds a naked star abort, critical `hp <= 1`, and a center pre-cast so the ranked tip cuts that 1/4 rate while keeping stars (median ≥ 3) and legal faults at 0.
- **What changed:** `tank/runscript.js` from `dev` `c8cb4ef`. `docs/tank/MODEL.md` and `docs/tank/REPORT.md` record the ship. The four version-2 `training.jsonl` exports are committed under `docs/tank/traces/`. Poker files were not edited.
- **Tip ↔ commit ↔ traces:**

  | agx version | code_hash | main commit | job id | trace file |
  | --- | --- | --- | --- | --- |
  | 2 (baseline) | `f8bbf892a70497348fd9b50378c350ab9c131c22acb40eff491a7a99f7a41865` | `027db0bfd14a1b2c268b42bd5df2695864fb85c3` | `0d27dfa6-047c-4e37-89e2-bc817f90ea25` | `docs/tank/traces/2026-10-14_0d27dfa6-047c-4e37-89e2-bc817f90ea25_training.jsonl` |
  | 2 | same | `027db0b` | `e5598719-1d80-49cf-b0a7-813a0924a273` | `docs/tank/traces/2026-10-14_e5598719-1d80-49cf-b0a7-813a0924a273_training.jsonl` |
  | 2 | same | `027db0b` | `6e885711-5b5c-4424-813c-72d3f2c11591` | `docs/tank/traces/2026-10-14_6e885711-5b5c-4424-813c-72d3f2c11591_training.jsonl` |
  | 2 | same | `027db0b` | `2f764e42-f8c2-4211-b571-072d0d35cb05` | `docs/tank/traces/2026-10-14_2f764e42-f8c2-4211-b571-072d0d35cb05_training.jsonl` |
  | 3 | `4feadae11754c6f3c12ac4cf45c142d3cb55b1d09b427cdfcd6975853178c814` | `e6d14be76be006b52af9743a1d83b6a72ea920a6` | `085e7fd3-c0d6-497e-8003-548378fc88cc` | `docs/tank/traces/2026-10-14_v3_4feadae11754_085e7fd3-c0d6-497e-8003-548378fc88cc_training.jsonl` |
  | 3 | same | `e6d14be` | `7b9315ca-b560-4108-8d83-b0b52cb243b8` | `docs/tank/traces/2026-10-14_v3_4feadae11754_7b9315ca-b560-4108-8d83-b0b52cb243b8_training.jsonl` |
  | 3 | same | `e6d14be` | `f7e29dc2-1f48-4379-be89-ddd3736ac237` | `docs/tank/traces/2026-10-14_v3_4feadae11754_f7e29dc2-1f48-4379-be89-ddd3736ac237_training.jsonl` |
  | 3 | same | `e6d14be` | `8f76e226-fe63-469b-8dde-238b8a1ab63e` | `docs/tank/traces/2026-10-14_v3_4feadae11754_8f76e226-fe63-469b-8dde-238b8a1ab63e_training.jsonl` |

- **Re-score (same `died` tick < 400 rule):** kill-gate **3/4** (version 2 was 1/4). Stars 1, 1, 4, 2, median **1.5** (bar ≥ 3). Legal faults **0**. Replay JSON is beside each training file. Receipt `docs/tank/traces/2026-10-14_v3_4feadae11754_submission.json`.

- **What posted:** From `main` `e6d14be`, tank-only `./scripts/submit.sh tank`. POST 202 `admission_checking` (`request_id` `4c6a8c2d-cb7b-5ca6-9742-3e5b8109a03d`, `source_sha256` `4feadae11754c6f3c12ac4cf45c142d3cb55b1d09b427cdfcd6975853178c814`); GET status `passed`; confirm POST 201 version **3**, `code_hash_short` `4feadae11754`, `created_at` `2026-10-14T09:18:38.075706+00:00`, entry `active`, `effective` `next_round`. Poker was not posted.

## 2026-10-14 — poker H1-v2 → main

Poker only. Tank H1.0+shield at `ca796eb` stays.

- **Why:** LEARN_T30 (match `22b9d6d5-69a6-4f9a-b683-28a7928e5660`) found T30’s `p > 0.30` jam too loose (−363.542 mbb/hand, ~19% shove, legal faults 0). Gate match `bbbcf543-8bab-4213-93d2-679e30149ace` scored legal **0/252**, **+258.333 mbb/hand** vs T30 −363.542, **Δ +621.875**.
- **What changed:** `poker/runscript.js` replaced with H1-v2 from `dev` `239956b`: premium jam QQ+/AK, medium open `to=clamp(300)`, tight postflop (trips+ or short SPR). `docs/poker/MODEL.md`, `docs/poker/REPORT.md`, `docs/poker/LEARN_T30.md`, and `docs/poker/traces/2026-10-14_bbbcf543-8bab-4213-93d2-679e30149ace_training.jsonl` updated with this ship. `tank/` and `docs/tank/` untouched. No H1-v3.
- **What posted:** From `main` `7df5f09`, the poker submit POST (`notes` `ship 7df5f09: poker`, same call as `./scripts/submit.sh poker`) returned **HTTP 409** `http_409` (`x-request-id` `620efc7e459f463992e394e5b5e4313c`): 此代码已上传过；版本不可变，请提交有变化的代码. No new version. Live tip is already these bytes: `GET /me/competitions` `current_version` **3**, `code_hash_short` `f11ce8d102c5`, `created_at` `2026-10-14T08:43:26.359707+00:00` (`x-request-id` `a20abf5185bb49f690173a68a3f5969a`). Full `code_hash` `f11ce8d102c512d43f44e526f69050cabf27e346823507e2cbed12dba58e5525` matches sha256 of `poker/runscript.js` and of version 3 `source` (`GET .../versions/3`, `x-request-id` `81eef5aaf870473aa84fee13aea9eff6`). Admission `request_id` for that version is `e5961160-277c-55db-900a-5038b3753e1b` from the earlier feedback post; this 409 did not mint a new id. Version 3 notes still describe the feedback tip. Tank was not posted.

## 2026-10-14 — poker blindfold all-in TEST (not H1)

Temporary `poker/runscript.js`: `{type:'allin'}` when `allin` is in `legal`, else `safeLegal` (`clampTo` max raise if `canRaise`, else call only if committed or trivial pot odds, else fold). Probe vs deterministic bots. Not probabilistic TAG H1.

Posted from `main` `51b2ff1`. POST 202 `admission_checking` (`request_id` `fb46e3e7-ee8b-50ea-a44d-5ef5a08f0211`), GET status `passed`, confirm POST 201 version `1` (`code_hash_short` `21ab37b62bed`, `created_at` `2026-10-14T07:55:27.370459+00:00`, entry `active`, `effective` `next_round`).

Retired as the sole log. Append shipping entries to the competition report:

- Tank: [tank/REPORT.md](tank/REPORT.md)
- Poker: [poker/REPORT.md](poker/REPORT.md)

The v0 template bootstrap entry is in both reports. Models: [tank/MODEL.md](tank/MODEL.md), [poker/MODEL.md](poker/MODEL.md).

## v0 templates — 2026-10-14 HKT

Posted from `main` `7b461ec`. Templates only: `tank/runscript.js` and `poker/runscript.js`.

`./scripts/submit.sh all` printed the tank HTTP 202, then posted poker. The poker HTTP 404 raised, so the script exited 1. HTTP 202 is a success for that script (`urllib` accepts 2xx) and did not stop the second game. The script does not poll `status_url` and does not send the confirming POST. After `passed`, a second POST of the same source returns the version (official account guide).

### Tank — accepted

Competition `4e549814-238e-529f-a048-6dc71fadd109`.

| Step | HKT | HTTP | Result |
| --- | --- | --- | --- |
| POST `/api/v1/competitions/{id}/submissions` | 2026-10-14 15:21:47 | 202 | `code` `admission_checking`, admission `status` `checking`, `retry_after` 3 |
| GET `status_url` | 2026-10-14 15:25:15 | 200 | admission `status` `passed` |
| Confirm POST, same source | 2026-10-14 15:29:49 | 201 | version 1, entry `active`, `effective` `next_round` |

- request_id: `a61d1b64-c836-5a12-bc0b-7a471161ca0f` (same id on the 202 ticket and the 201 receipt)
- source_sha256: `ffe7ac80c0cddbc457698ac39ac65212f892dcbc2866daa6fa6e60f9bd3ee255`
- version: `1`, `code_hash_short` `ffe7ac80c0cd`, `created_at` `2026-10-14T07:29:49.217806+00:00`
- Final admission status: `passed`
- Round job already assigned this version: `b2fa30f7-dab6-4c29-b7d9-80944ed3a6d5` (round `1e1ea253-b8c6-4a81-a57d-8283d70a77e7`, state `completed`)

### Poker — API rejected before admission

Competition `b70f410e-2e0b-5136-8883-2e81f340cb7e`. `GET /api/v1/competitions/{id}` is HTTP 200 (`game_id` `poker`, `status` `open`). The account’s `GET /api/v1/me/competitions` lists tank only.

| Step | HKT | HTTP | Result |
| --- | --- | --- | --- |
| POST `/submissions` via `./scripts/submit.sh` | 2026-10-14 15:21:50 | 404 | `code` `http_404`, `message` 比赛不存在, `message_en` Not found |
| POST `/submissions` retry | 2026-10-14 15:29:50 | 404 | same body |
| POST `/registration` | 2026-10-14 15:31 | 403 | `code` `http_403`, `message` 此操作需要账号会话, `message_en` You do not have permission to do this |

- The 404 bodies include no `request_id`, `source_sha256`, or version.
- Local sha256 of `poker/runscript.js` (computed here; the API did not return one): `4a32535b7f28fcfcf43ddbe52b3ab1656003b4df622580c0c833b21390204aeb`
- Final status: not submitted. Registration for this competition needs a browser account session; the API key cannot open it. A bogus competition id on `/registration` returns HTTP 404 `记录不存在`, so this 403 is the real poker id failing the session check.
