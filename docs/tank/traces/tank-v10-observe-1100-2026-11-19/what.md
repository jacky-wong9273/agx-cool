# What this receipt saves

The posted bytes are the attached export, saved here and not regenerated. `export.py` was not run. No new JS was generated. The iteration-1090 pin, sha256 `dc06b0a466df5b85de8c2ac5396d154a4741c0e532cf4d291e36f0f2dab89892`, was not used. Job 141395 was not started, stopped, or otherwise touched. Nothing was merged. `VALIDATED.json` was not stamped.

Saved artifact, re-hashed after the copy into this tree:

- `tank_v10_export_observe.js`, sha256 `26869856d763549bfe6ea1bb8dc88bab213441c35bca3a1a475a36b1eb26ea9a`, 487859 bytes
- `tank_v10_export_observe.js.check.json`, sha256 `54558feb556e492b89e74ea751bec0a8fc48d09b46c24a039e0853ef49d8b4a5`, 1779 bytes

The JS header says `tank-v10.0` and `trained on 297636126 decisions (run.json)`. It records weights sha256 `243461ee7b12de926a94a6cf02d6dcd193c77dce997df673588a0a19b330797c`. `V10_OPTS` is `{"loadout": "boost", "mode": "argmax"}`. The JS text does not contain the training-run match count 288240 and does not contain an iteration field. Those two facts are the host pin Jacky authorized: iteration 1100, and 288240 matches as the training-run match count. They are not the 24 equality-check matches in the check file (`recorded.matches` is 24). The check file's `trained_decisions` is 297636126, `stage` is `main`, and `version` is `tank-v10.0`, which matches the JS header.

Source pin, as authorized: `runs/main1/weights/latest_observe_20261119_113413.bin` on gpu2gate1, copied from live `latest.bin` of job 141395. The export was already written on gpu2gate1 at 11:34 HKT (Asia/Hong_Kong) on 19 Nov 2026 at `runs/main1/tank_v10_export_observe.js`. This receipt stores that JS. It does not re-export it.

`tank/runscript.js` stays sc45, sha256 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, 17,631 bytes. It is not replaced in this PR. Merging this PR would not replace live MAIN sc45 v9. `tank/scripted/candidates/sc45.js` and `tank/scripted/candidates/sc51.js` were not overwritten. `poker/runscript.js` stays sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc` and was not posted.

The TEST post used `POST /api/v1/competitions/4e549814-238e-529f-a048-6dc71fadd109/submissions` from `https://agx.cool/api/openapi.json`. The key name was `agx_cool_test_api_key`. The notes field is `228` and nothing else. `scripts/submit.sh` was not used. Poker was not submitted. The MAIN key was not used for the post. `tank/runscript.js` was not written.

The platform returned TEST tank version 8. `code_hash` `26869856d763549bfe6ea1bb8dc88bab213441c35bca3a1a475a36b1eb26ea9a`, 487859 bytes, created `2026-11-19T03:57:14.169165+00:00`, `request_id` `65c64487-5033-55e7-aa9a-b1e251f21863`, entry `active`, `effective` `next_round`. Version 8 source matches this saved JS. The notes on that version are `228`.

Trace data: `observe.json`. Platform receipt: `tip.json`.
