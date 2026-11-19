# What this MAIN observe receipt contains

The attached export was copied byte for byte. It was not regenerated.

| File | sha256 | bytes |
| --- | --- | --- |
| `tank_v10_export_observe.js` | `26869856d763549bfe6ea1bb8dc88bab213441c35bca3a1a475a36b1eb26ea9a` | 487859 |
| `tank_v10_export_observe.js.check.json` | `54558feb556e492b89e74ea751bec0a8fc48d09b46c24a039e0853ef49d8b4a5` | 1779 |
| weights named in the JS header and in the check | `243461ee7b12de926a94a6cf02d6dcd193c77dce997df673588a0a19b330797c` | 84226 float32 |

`tank/runscript.js` on this branch is that same export JS. Its sha256 is `26869856d763549bfe6ea1bb8dc88bab213441c35bca3a1a475a36b1eb26ea9a`, 487,859 bytes. That is the official MAIN candidate this receipt posts. Before the copy, `tank/runscript.js` was sc45, sha256 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, 17,631 bytes.

`poker/runscript.js` was not edited. On this branch it is still sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, 1,184,992 bytes. Live poker MAIN is a later version than this branch's file. This receipt does not post poker and does not change that live poker version.

`tank/scripted/candidates/sc45.js` and `tank/scripted/candidates/sc51.js` were not overwritten. Their hashes stay `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9` and `60632ebb03a05551d06412022a629cc1e3f6b667d641f2257db9f34e68d5dc3f`.

The artifact directory is `docs/tank/traces/tank-v10-observe-1100-2026-11-19-main/`. It is separate from the TEST receipt path `docs/tank/traces/tank-v10-observe-1100-2026-11-19/` on PR 228. This branch starts at `bf7f57c370a27b06306fcccabb8b688919493db5` and does not contain that TEST path.

The post uses `POST /api/v1/competitions/4e549814-238e-529f-a048-6dc71fadd109/submissions` with the source read from `tank/runscript.js`. The key is `agx_cool_api_key`, passed as `AGX_COOL_API_KEY`. The TEST key `agx_cool_test_api_key` is not used for the post. `scripts/submit.sh` is not used, because its default notes include a git SHA and the word ship. The notes field sent to agx.cool is the receipt PR number only: `229`.

The platform returned MAIN tank version **10**. `code_hash` `26869856d763549bfe6ea1bb8dc88bab213441c35bca3a1a475a36b1eb26ea9a`, 487,859 bytes, created `2026-11-19T04:42:47.283723+00:00` (12:42 HKT), `request_id` `6fb73b87-574e-559a-8540-e1cec0ac2ba5`, entry `active`, effective `next_round`, target round `2026-11-19T04:45:00+00:00` (12:45 HKT). The version-10 source matches this file and `tank/runscript.js`. Notes on that version are `229` only.

A read after the confirm still shows official TEST tank version 8, the same hash, notes `228`, created `2026-11-19T03:57:14.169165+00:00`. Poker MAIN is still version 11, `code_hash` `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`, created `2026-11-13T05:15:22.159709+00:00`. This post did not change either.

Watch official MAIN at https://agx.cool/competitions/4e549814-238e-529f-a048-6dc71fadd109/matches from the 12:45 HKT round. The round already assigned at 12:40 HKT, job `25a920c8-7c17-4d10-a4ec-86216c9b6750`, stayed sc45 version 9. The full call log is `tip.json`. The trace file next to this note is the pre-post identity of the snapshot.
