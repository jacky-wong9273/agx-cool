# What posted

Official MAIN poker only. Competition `b70f410e-2e0b-5136-8883-2e81f340cb7e` (Multiplayer Texas Hold'em). Account key `AGX_COOL_API_KEY` taken from `agx_cool_api_key`. The TEST key was not used. Tank was not posted. `tank/runscript.js` was not edited. No stamp was written. No Slurm or GPU job was started. The receipt PR is open and unmerged. Merge is left to PA.

## File

`poker/runscript.js` is a byte copy of the attached `cash24_best.js`.

- bytes 3633257
- sha256 `730b85861181ceed6ea05fc2d33e1f6fbc133e0c73c956ac8a7bfbb2e7e83750`
- weights sha256 `729309bd0fb4c2feea8a4e005199b148b65cf128c583610045b8f463d07c0a0f`
- source `best.pt`, snapshot s011, preset full24h, policy sample, int8 weights
- parameters 2548186, updates 1097, hands 18635077, decisions 145647981, elapsed 11.0006 h
- exporter check pass true (1000 views, 0 illegal)

The check file is `cash24_best_report.json` in this directory. The same numbers are in `trace.json`.

Before this copy, `poker/runscript.js` on git main `bf7f57c370a27b06306fcccabb8b688919493db5` was sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, 1,184,992 bytes. That is the old MAIN v10 file on git. It is not the live MAIN v11 source.

## Platform

The notes field sent to agx.cool is `250` and nothing else. `scripts/submit.sh` was not used, because its notes include a git SHA.

Admission did not pass. No confirming POST was sent. No official version was created. Live MAIN poker stayed version **11**.

- POST 202 `admission_checking`, `x-request-id` `54bc52b139194bdd8faea00daf11c21e`, `request_id` `bae5137d-1cb4-5c3f-a026-a51f626263c4`, `source_sha256` `730b85861181ceed6ea05fc2d33e1f6fbc133e0c73c956ac8a7bfbb2e7e83750`
- status still `checking`, `x-request-id` `2209298b57514de89a9f6f2f99c45407`
- status `rejected`, `x-request-id` `f522d05aec3a4513af7a79aeeaf23243`. Detail: run 0, kind `init_failed`, seed 0, step 0. Message: "The competition strategy failed initialization." A later read of the same status URL (`x-request-id` `69919d8ddf2841e3862eaa5e9e727f35`) returned the same rejection.
- After that rejection, `GET /me/competitions` (`x-request-id` `64d689d562254d18865d837a3a088989`) still shows poker version **11**, `code_hash` `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`, created `2026-11-13T05:15:22.159709+00:00`. Rank 306, rating 1001.89, games 7016. The in-flight round `a91e050d-63c2-4fed-b45e-6402a0dfcbaf` (job `8bcf613b-70cb-4f50-b0ab-1b28a082fbe2`, window `2026-12-02T09:50:00+00:00` to `2026-12-02T10:00:00+00:00`) stayed on version 11. There is no new effective round and no new created time, because confirm did not run.

In this environment, Node loaded the same bytes in 64 ms, `ready_` was true, and `loadError_` was null. That local load is not the platform admission check. The platform check is the one that rejected initialization. The file was not edited after that rejection. TEST was not tried.

## What the evidence is

The 1000-view check passed. The self-play panel composite the Expert reported for s011 is +4,989 on 1,000 decks (report score 4989.303). The Expert reported `final.pt` at +4,093 mbb/hand on 4,000 decks and said the station panel inflates those composites. This receipt did not recompute either figure. No official-trace comparison and no live v11 comparison are in this tip. G1, G2, and G3 were not scored. The poker G1, G2, and G3 bars were not loosened. No Nash equilibrium is claimed. No proven improvement versus live MAIN v11 is claimed.

## Left alone

TEST was not posted. The TEST key was not sent. `tank/runscript.js` stays the file that was already on git main (sha256 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, 17,631 bytes). The in-flight tank MAIN tip was not edited and was not reposted. PR #247, PR #244, and PR #243 were not merged and were not the base of this branch.
