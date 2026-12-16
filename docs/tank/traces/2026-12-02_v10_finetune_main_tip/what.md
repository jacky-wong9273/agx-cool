# What posted

Official MAIN tank only. Competition `4e549814-238e-529f-a048-6dc71fadd109`. Account key `AGX_COOL_API_KEY` taken from `agx_cool_api_key`. The TEST key was not used. Poker was not posted. `poker/runscript.js` was not edited. `VALIDATED.json` was not written. No GPU job was started. The receipt PR is open and unmerged.

## File

`tank/runscript.js` is the exact attached `tank_v10_finetune_export.js`.

- bytes 487860
- sha256 `3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04`
- weights sha256 `582b829e8d58b86c909a178518059e4f24ff5ec42349c38181dfdaf8b4a9215a`
- trained_decisions 2000194298
- loadout boost
- mode argmax
- gates_passed true
- projected_seat_cpu_s 2.326 versus bar 5.0
- projected_worst_call_ms 24.214 versus bar 50.0
- projected_init_s 0.281 versus bar 1.0
- training front end 10211/10211 equal
- QuickJS 10211/10211 equal, throws 0
- packet_faults 0, exceptions 0, forfeits 0
- fault_injection passed (1485 cases, 0 throws, 0 illegal packets)
- cold_start passed (30 cases, 0 timeouts or throws, 0 illegal packets)

The same bytes are `tank_v10_finetune_export.js` in this directory. The check file is `tank_v10_finetune_export.js.check.json`. The training record is `finetune.json`. The job log is `tank-v10-finetune-146788.out`.

## Platform

Posted after this receipt PR existed. The notes field sent to agx.cool is `249` and nothing else.

- POST 202 `admission_checking`, `x-request-id` `662600e4951a46abb3821214d3400e3a`, `request_id` `1e73916e-0166-585e-9a21-c0f2819209dc`
- status passed, `x-request-id` `f0177f50203b4180aecf674ec54c8e67` (three earlier polls were still `checking`)
- confirm POST 201, `x-request-id` `00afb31314ce4cc98d012210a5d166e6`, `as_of` `2026-12-02T09:41:24.798353+00:00`
- official version **13**
- `code_hash` `3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04`
- created `2026-12-02T09:41:24.734075+00:00`, which is 17:41:24 HKT Asia/Hong_Kong
- entry `active`, `auto_match` true, `effective` `next_round`
- target round start `2026-12-02T09:45:00+00:00`, which is 17:45:00 HKT, through `2026-12-02T09:50:00+00:00` (17:50 HKT). The confirm body names `target_round_start_at` and does not name a target round id.

A later `GET /me/competitions/4e549814-238e-529f-a048-6dc71fadd109/versions/13` (`x-request-id` `d2353c2676f2404f8d0f6386915f76a7`) returned source sha256 `3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04`, 487860 bytes, notes `249`. Those source bytes match `tank/runscript.js` on the receipt. `GET /me/competitions` after confirm shows tank current version 13, the same short hash `3f7fbae51da5`, created at the same time.

## What stayed on the previous version

Pre-check `GET /me/competitions` (`x-request-id` `e7cd3663f3724a7a846da5550a282b79`) showed MAIN tank version **12**, `code_hash` `0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe`, created `2026-11-30T03:22:33.382754+00:00`. A version-12 source read (`x-request-id` `e4ac3f74794c4bcb844bfa3d5130f50b`) hashes to that same value, 487860 bytes. The in-flight round `1cdeb2a4-31c8-4765-a3cb-08229ea8d80c` (job `44b72e44-7729-40a1-988d-4f29ecb47ec6`, window `2026-12-02T09:40:00+00:00` to `2026-12-02T09:45:00+00:00`) stayed assigned to version 12. That is the round `effective: next_round` leaves behind. It is not a version-13 result.

Between the pre-check and the post-confirm read, the MAIN tank standing moved from rank 74, rating 3167.84, games 13977 to rank 74, rating 3171.99, games 13978. The assigned version on that round was still 12. That move is not evidence for version 13.

## Screen numbers, repeated so the tip is not mistaken for a pass

200 dev seeds, epoch 2 of 3, delta −0.0125, ub +0.01253573725533845, clean. No `val_vs_league.json`. No 1200-seed claim. No live G2 or Stage 4 claim. No claim that this export is proven better than live MAIN v12.

## Left alone

TEST was not posted. The TEST key was not sent. Poker on the MAIN account stayed version **11**, `code_hash` `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`, created `2026-11-13T05:15:22.159709+00:00`, before and after the tank post. `poker/runscript.js` is unchanged on this branch (sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, 1184992 bytes, the file that was already on git main `bf7f57c`). The written seat bars stay 5.0 s / 50.0 ms / 1.0 s. Merge is left to PA.
