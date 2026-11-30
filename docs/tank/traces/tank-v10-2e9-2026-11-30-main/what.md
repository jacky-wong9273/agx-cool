# What this MAIN 2e9 receipt contains

The transferred export was copied byte for byte onto `tank/runscript.js` and into this directory. It was not regenerated.

| File | sha256 | bytes |
| --- | --- | --- |
| `tank_v10_export.js` | `0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe` | 487860 |
| `tank/runscript.js` | `0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe` | 487860 |
| `tank_v10_export.js.check.json` | `6000706258e41017d8f25104c83a53018068971869764d69e647c2a0f9b1d826` | 1767 |
| weights named in the JS header and in the check | `a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4` | 84226 float32 |

`tank/runscript.js` on this branch is that same export. Before the copy, `tank/runscript.js` on `main` `bf7f57c370a27b06306fcccabb8b688919493db5` was sc45, sha256 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, 17,631 bytes. Live MAIN at the pre-branch read was already tank version 11, the iteration-2123 wall file, which is not the file on `main`.

`poker/runscript.js` was not edited. On this branch it is still sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, 1,184,992 bytes. Live poker MAIN is version 11, sha256 `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`, created `2026-11-13T05:15:22.159709+00:00`. This receipt does not post poker and does not change that live poker version.

`tank/scripted/candidates/sc45.js` and `tank/scripted/candidates/sc51.js` were not overwritten. Their hashes stay `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9` and `60632ebb03a05551d06412022a629cc1e3f6b667d641f2257db9f34e68d5dc3f`.

The artifact directory is `docs/tank/traces/tank-v10-2e9-2026-11-30-main/`. Finished-run figures are iteration 7340, `trained_decisions` 2,000,107,094, and training-run matches 1,598,368. `train_seconds` is 574697.4 and `job_wall_s` is 57463.3. Export opts are loadout `boost` and mode `argmax`. `gates_passed` is true: projected seat CPU 2.316 s against 5.0 s, worst call 25.858 ms against 50.0 ms, init 0.284 s against 1.0 s. No seat-bar waiver is used.

`val_boost.json` is a 1200-seed offline calibration-pool reading against sc45 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`. Delta −0.5083333333333333, standard error 0.013472824681984855, place 1.1102083333333332 versus 1.6185416666666668, 0 errors, 0 faults, and 0 forfeits. That reading is not a live official G2 claim and not a Stage 4 claim.

The post used `POST /api/v1/competitions/4e549814-238e-529f-a048-6dc71fadd109/submissions` with the source read from `tank/runscript.js`. The flow is the one recorded in the prior official tip receipt: HTTP 202 `admission_checking`, poll `status_url` until `passed`, then the confirming POST of the same source. The key was `agx_cool_api_key`, passed as `AGX_COOL_API_KEY`. The TEST key `agx_cool_test_api_key` was not used. `scripts/submit.sh` was not used, because its default notes include a git SHA and the word ship. The notes field sent to agx.cool is the receipt PR number only: `241`.

The platform returned MAIN tank version **12**. `code_hash` `0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe`, 487,860 bytes, created `2026-11-30T03:22:33.382754+00:00` (11:22 HKT), `request_id` `07641e74-cd08-59fa-a730-f0e4c13abcd9`, entry `active`, effective `next_round`, target round `2026-11-30T03:25:00+00:00` (11:25 HKT). The version-12 source matches this file and `tank/runscript.js`. Notes on that version are `241` only.

A read after the confirm (`x-request-id` `68e6220663764cea81ec0461d8d47685`) shows official MAIN tank current version 12. Poker MAIN is still version 11, `code_hash` `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`, created `2026-11-13T05:15:22.159709+00:00`. This post did not change poker. The round already assigned at 11:20 HKT, job `51d0d576-57ea-4cd5-9296-9bfb6a7c1544`, stayed wall version 11. Version 11 source after the confirm (`x-request-id` `8518e6e401b64f06a823fb7c47e19970`) is still `f597fd34ab5c361be54e17ff405deb2eb003d89cc36c535aea1a6f7a5b870c9a`, 487,868 bytes, notes `230`.

Official TEST stays the existing v8 observe file. This receipt did not post to TEST and did not use the TEST key.

Watch official MAIN at https://agx.cool/competitions/4e549814-238e-529f-a048-6dc71fadd109/matches from the 11:25 HKT round. The full call log is `tip.json`.
