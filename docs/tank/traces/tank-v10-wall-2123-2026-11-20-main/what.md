# What this MAIN wall receipt contains

The transferred export was copied byte for byte onto `tank/runscript.js` and into this directory. It was not regenerated.

| File | sha256 | bytes |
| --- | --- | --- |
| `tank_v10_export_wall.js` | `f597fd34ab5c361be54e17ff405deb2eb003d89cc36c535aea1a6f7a5b870c9a` | 487868 |
| `tank/runscript.js` | `f597fd34ab5c361be54e17ff405deb2eb003d89cc36c535aea1a6f7a5b870c9a` | 487868 |
| `tank_v10_export_wall.js.check.json` | `5c5f2b7c69edc5fa4dad896384f635a4310e89415af2e4ae7b365afdbcb54490` | 1791 |
| weights named in the JS header and in the check | `786d222c945927ebb19e209f52bb9058275ed3314955d879dd98d6bac675fdbe` | 84226 float32 |

`tank/runscript.js` on this branch is that same export. Before the copy, `tank/runscript.js` on `main` `bf7f57c370a27b06306fcccabb8b688919493db5` was sc45, sha256 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, 17,631 bytes. Live MAIN at the pre-branch read was already tank version 10, the iteration-1100 observe file, which is not the file on `main`.

`poker/runscript.js` was not edited. On this branch it is still sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, 1,184,992 bytes. Live poker MAIN is version 11, sha256 `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`, created `2026-11-13T05:15:22.159709+00:00`. This receipt does not post poker and does not change that live poker version.

`tank/scripted/candidates/sc45.js` and `tank/scripted/candidates/sc51.js` were not overwritten. Their hashes stay `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9` and `60632ebb03a05551d06412022a629cc1e3f6b667d641f2257db9f34e68d5dc3f`.

The artifact directory is `docs/tank/traces/tank-v10-wall-2123-2026-11-20-main/`. Host-verified training figures, used in place of the nulls in the check file, are iteration 2123, `trained_decisions` 576,038,551, and training-run matches 515,936. Export opts are loadout `boost` and mode `argmax`.

The post used `POST /api/v1/competitions/4e549814-238e-529f-a048-6dc71fadd109/submissions` with the source read from `tank/runscript.js`. The flow is the one recorded in the prior official tip receipt: HTTP 202 `admission_checking`, poll `status_url` until `passed`, then the confirming POST of the same source. The key was `agx_cool_api_key`, passed as `AGX_COOL_API_KEY`. The TEST key `agx_cool_test_api_key` was not used. `scripts/submit.sh` was not used, because its default notes include a git SHA and the word ship. The notes field sent to agx.cool is the receipt PR number only: `230`.

The platform returned MAIN tank version **11**. `code_hash` `f597fd34ab5c361be54e17ff405deb2eb003d89cc36c535aea1a6f7a5b870c9a`, 487,868 bytes, created `2026-11-20T03:56:25.125080+00:00` (11:56 HKT), `request_id` `a74e297f-4b32-5cf9-8b24-c3acad163e8b`, entry `active`, effective `next_round`, target round `2026-11-20T04:00:00+00:00` (12:00 HKT). The version-11 source matches this file and `tank/runscript.js`. Notes on that version are `230` only.

A read after the confirm (`x-request-id` `0ad115f9d7594fbab9ddb49ac40cd217`) shows official MAIN tank current version 11. Poker MAIN is still version 11, `code_hash` `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`, created `2026-11-13T05:15:22.159709+00:00`. This post did not change poker. The round already assigned at 11:55 HKT, job `5326c59d-1e01-4771-812a-c818f01422ff`, stayed observe version 10. Version 10 source after the confirm (`x-request-id` `1964ae6809d3491f8b4cf827d3e81324`) is still `26869856d763549bfe6ea1bb8dc88bab213441c35bca3a1a475a36b1eb26ea9a`, 487,859 bytes, notes `229`.

Official TEST stays the existing v8 observe file. This receipt did not post to TEST and did not use the TEST key.

Watch official MAIN at https://agx.cool/competitions/4e549814-238e-529f-a048-6dc71fadd109/matches from the 12:00 HKT round. The full call log is `tip.json`.
