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

The post uses `POST /api/v1/competitions/4e549814-238e-529f-a048-6dc71fadd109/submissions` with the source read from `tank/runscript.js`. The flow is the one recorded in the prior official tip receipt: HTTP 202 `admission_checking`, poll `status_url` until `passed`, then the confirming POST of the same source. The key is `agx_cool_api_key`, passed as `AGX_COOL_API_KEY`. The TEST key `agx_cool_test_api_key` is not used. `scripts/submit.sh` is not used, because its default notes include a git SHA and the word ship. The notes field sent to agx.cool is the receipt PR number only.

The platform version is whatever the confirm returns. It is recorded in `tip.json` after that confirm. Official TEST stays the existing v8 observe file. This receipt does not post to TEST.

The full call log, once the confirm returns, is `tip.json`.
