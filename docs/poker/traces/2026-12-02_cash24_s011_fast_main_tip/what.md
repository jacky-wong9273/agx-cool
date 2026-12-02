# What posted

Official MAIN poker only. Competition `b70f410e-2e0b-5136-8883-2e81f340cb7e` (`poker-4-cash`, rules `rsi-poker-4.1`). Account key `AGX_COOL_API_KEY` taken from `agx_cool_api_key`. The TEST key was not used. Tank was not posted. `tank/runscript.js` was not edited. No stamp was written. No Slurm or GPU job was started. The receipt PR is open and unmerged. Merge is left to PA.

## File

`poker/runscript.js` is a byte copy of the attached `cash24_best_fast.js`.

- bytes 3635222
- sha256 `c25b7c72f733932db5779bf19898e954b338ebe7bf1e0563f8e0589c89e1c8da`
- weights sha256 `729309bd0fb4c2feea8a4e005199b148b65cf128c583610045b8f463d07c0a0f`
- source `runs/cash24/best.pt`, snapshot s011, preset full24h, policy sample, int8 weights
- parameters 2548186, updates 1097, hands 18635077, decisions 145647981, elapsed 11.0006 h
- exporter check pass true (1000 views, 0 greedy mismatches, 0 sampled mismatches, 0 action mismatches, 0 illegal)
- int8 drift versus float32: logit max abs 0.22923755645751953, greedy agreement 1.0

The check file is `cash24_best_fast_report.json` in this directory. The QuickJS timing is `cash24_best_fast_timing.json`, `cash24_best_fast_timing.log`, and `FAST_EXPORT.md`. Exporter stdout is `cash24_best_fast_stdout.log`. The same numbers are in `trace.json`.

Before this copy, `poker/runscript.js` on git main `bf7f57c370a27b06306fcccabb8b688919493db5` was sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, 1,184,992 bytes. That is the old MAIN v10 file on git. It is not the live MAIN v11 source.

The copy commit is `577cd878f4a6b2e42d656c62b410132ed7b39489`. The bytes were checked again immediately before the POST and again after the rejection. Both hashes are `c25b7c72f733932db5779bf19898e954b338ebe7bf1e0563f8e0589c89e1c8da`. The platform `source_sha256` on the 202 and on the rejection is that same hash.

## Platform

The notes field sent to agx.cool is `251` and nothing else. `scripts/submit.sh` was not used, because its notes include a git SHA.

Admission did not pass. No confirming POST was sent. No official version was created. Live MAIN poker stayed version **11**.

- Pre-check `GET /me/competitions` **200**, `x-request-id` `cade54da718e4334aacb3a47cf0a41da`. Poker version **11**, `code_hash` `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`, created `2026-11-13T05:15:22.159709+00:00`. Rank 307, rating 1002.4, games 7022, win rate 21. Queue idle. The completed round `45afb9c2-9f82-4889-8742-2e79732659f1` (job `c28bd0c6-c11f-4f7e-b70c-95d9750ce124`, window `2026-12-02T10:50:00+00:00` to `2026-12-02T11:00:00+00:00`) was version 11. Next window `2026-12-02T11:00:00+00:00` to `2026-12-02T11:10:00+00:00`. Tank on that read was version **13**, `code_hash` `3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04`, created `2026-12-02T09:41:24.734075+00:00`. Read only.
- `GET /me/competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/versions/11` **200**, `x-request-id` `9a143723d3ac4ba2bb671b2ab892b331`. Source sha256 equals `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`, 215,829 bytes. Platform notes `MAIN tip GUI-MOCK-1 faea8d788e3422dd6b4318ba472dc7ca0f22d38a Jacky GO 2026-11-13 unchanged policy`.
- POST **202** `admission_checking`, `x-request-id` `5cc99af2f7714d80aeb6a27e5d996288`, `request_id` `ba8525f3-9fe7-525f-b3d3-95dc95559b19`, `source_sha256` `c25b7c72f733932db5779bf19898e954b338ebe7bf1e0563f8e0589c89e1c8da`, `retry_after` 3. Status URL `/api/v1/competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/submission-check?source_sha256=c25b7c72f733932db5779bf19898e954b338ebe7bf1e0563f8e0589c89e1c8da`. Notes `251`.
- First status poll **200** `rejected`, `x-request-id` `3fe0ccc0ef804c589fdf0010174ebfda`. Detail: run 0, kind `init_failed`, seed 0, step 0. Message: "The competition strategy failed initialization." A later read of the same status URL (`x-request-id` `1f5daaf9ec044722a96c80a7357c58d5`) returned the same rejection. There was no intervening `checking` poll.
- After that rejection, `GET /me/competitions` (`x-request-id` `8926d3102f944797ad78b067de601450`) still shows poker version **11**, the same `code_hash`, the same `created_at` `2026-11-13T05:15:22.159709+00:00`. Rank 307, rating 1002.4, games 7022. The same round `45afb9c2-9f82-4889-8742-2e79732659f1` stayed on version 11. There is no new version, no new created time, and no effective or target round for this submission, because confirm did not run. Tank stayed version **13** with the same `3f7fbae51da5` hash.

The file was not edited after the rejection. TEST was not tried. The submission was not repeated.

## What the evidence is

The 1000-view check passed. The self-play panel composite for s011 is 4989.3 on 1,000 decks (report score 4989.303). That composite is inflated by the station panel. This receipt did not recompute it. No official-trace comparison and no live v11 comparison are in this tip. G1, G2, and G3 were not scored. The poker G1, G2, and G3 bars were not loosened. No Nash equilibrium is claimed. No proven improvement versus live MAIN v11 is claimed.

The local QuickJS projection for this file is over both caps on the measurement box: init ×3.2 is 2.28–2.36 s against a 2 s cap, and act ×3.2 is 0.52–0.53 s against a 0.2 s cap. That box is slower than the diagnosis host that produced the ~75 ms act figure, so the 3.2× projection overstates platform time relative to that host. No rescaled admission number is claimed. Those times were not measured on agx.cool. Admission rejected initialization, so this receipt does not claim the init failure is fixed.

## Left alone

TEST was not posted. The TEST key was not sent. `tank/runscript.js` stays the file that was already on git main (sha256 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, 17,631 bytes). That git file is not the live tank version 13 source. Live tank MAIN stayed version 13 and was not posted. PR #250, PR #247, PR #244, and PR #243 were not merged and were not the base of this branch. #250 was not pushed to.
