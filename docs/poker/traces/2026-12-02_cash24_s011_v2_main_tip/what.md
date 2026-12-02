# What posted

Official MAIN poker only. Competition `b70f410e-2e0b-5136-8883-2e81f340cb7e` (`poker-4-cash`, rules `rsi-poker-4.1`). Account key `AGX_COOL_API_KEY` taken from `agx_cool_api_key`. The TEST key was not used. Tank was not posted. `tank/runscript.js` was not edited. No stamp was written. No Slurm or GPU job was started. The receipt PR is open and unmerged. Merge is left to PA.

## File

`poker/runscript.js` is a byte copy of the attached `cash24_best_v2.js`.

- bytes 3410308
- sha256 `71cb483c54453fe5206a8f54badf5accd38b1edf53934539fe721a8014e114b5`
- weights sha256 `729309bd0fb4c2feea8a4e005199b148b65cf128c583610045b8f463d07c0a0f`
- source `runs/cash24/best.pt`, snapshot s011, preset full24h, policy sample, int8 weights
- parameters 2548186, updates 1097, hands 18635077, decisions 145647981, elapsed 11.0006 h
- exporter check pass true (1000 views, 0 greedy mismatches, 0 sampled mismatches, 0 action mismatches, 0 illegal)
- int8 drift versus float32: logit max abs 0.22923755645751953, greedy agreement 1.0
- loader: base85 / `cnBytes_` / `cnLoad_`. No `const CN_B64 =` table. No `CN_B64P` pair decoder.
- exporter source commit recorded in the attached stdout: `d2e7ba55eeaeef7705c14bdd1e6c418b9de9df9f`

The check file is `cash24_best_v2_report.json` in this directory. Exporter stdout is `cash24_best_v2_stdout.log`. The same numbers are in `trace.json`.

Before this copy, `poker/runscript.js` on git main `bf7f57c370a27b06306fcccabb8b688919493db5` was sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, 1,184,992 bytes. That is the old MAIN v10 file on git. It is not the live MAIN v11 source.

The copy commit is `c0204cff12d53b9b6ed03f21ff672c0029c61bc5`. The bytes were checked again immediately before the POST and again after the rejection. Both hashes are `71cb483c54453fe5206a8f54badf5accd38b1edf53934539fe721a8014e114b5`. The platform `source_sha256` on the 202 and on the rejection is that same hash.

## Platform

The notes field sent to agx.cool is `252` and nothing else. `scripts/submit.sh` was not used, because its notes include a git SHA.

Admission did not pass. No confirming POST was sent. No official version was created. Live MAIN poker stayed version **11**.

- Pre-check `GET /me/competitions` **200**, `x-request-id` `c58c6535ca964e88a94608ebd376e01e`. Poker version **11**, `code_hash` `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`, created `2026-11-13T05:15:22.159709+00:00`. Rank 306, rating 1020.45, games 7029, win rate 21. Queue idle. The completed round `638e4707-e165-4cf2-b401-7410f71a4a78` (job `1b7da69f-aa05-4872-9786-2b4a21162718`, window `2026-12-02T12:00:00+00:00` to `2026-12-02T12:10:00+00:00`) was version 11. Next window `2026-12-02T12:10:00+00:00` to `2026-12-02T12:20:00+00:00`. Tank on that read was version **13**, `code_hash` `3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04`, created `2026-12-02T09:41:24.734075+00:00`. Read only.
- `GET /me/competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/versions/11` **200**, `x-request-id` `8a4424decee1455cad0a09cb3a3fab0c`. Source sha256 equals `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`, 215,829 bytes. Platform notes `MAIN tip GUI-MOCK-1 faea8d788e3422dd6b4318ba472dc7ca0f22d38a Jacky GO 2026-11-13 unchanged policy`.
- POST **202** `admission_checking`, `x-request-id` `5fb5e67f1fc74c7caaed925ff1239c3c`, `request_id` `ede4de33-415e-5bc9-b00a-652f84a8e6f4`, `source_sha256` `71cb483c54453fe5206a8f54badf5accd38b1edf53934539fe721a8014e114b5`, `retry_after` 3. Status URL `/api/v1/competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/submission-check?source_sha256=71cb483c54453fe5206a8f54badf5accd38b1edf53934539fe721a8014e114b5`. Notes `252`. Message: "The competition strategy is being checked."
- First status poll **200** `rejected`, `x-request-id` `53b1dbf9ec734708b65b07aae50a815c`. Detail: run 0, kind `init_failed`, seed 0, step 0. Message: "The competition strategy failed initialization." A later read of the same status URL (`x-request-id` `47e0109324984243bc3235635240351d`) returned the same rejection. There was no intervening `checking` poll. That second read is not a new submission.
- After that rejection, `GET /me/competitions` (`x-request-id` `456e994b88b9457694470174683108de`) still shows poker version **11**, the same `code_hash`, the same `created_at` `2026-11-13T05:15:22.159709+00:00`. Rank 306, rating 1020.45, games 7029. The same round `638e4707-e165-4cf2-b401-7410f71a4a78` stayed on version 11. There is no new version, no new created time, and no effective or target round for this submission. Tank stayed version **13** with the same `code_hash`.

The posted file was not edited after the rejection. The POST was not repeated.
