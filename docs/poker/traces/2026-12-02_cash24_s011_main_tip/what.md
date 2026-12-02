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

The notes field sent to agx.cool is this receipt PR's number and nothing else. `scripts/submit.sh` was not used, because its notes include a git SHA. The platform version, `code_hash`, request id, created time, and effective round are recorded in `tip.json` after confirm, on this same unmerged branch.

## What the evidence is

The 1000-view check passed. The self-play panel composite the Expert reported for s011 is +4,989 on 1,000 decks (report score 4989.303). The Expert reported `final.pt` at +4,093 mbb/hand on 4,000 decks and said the station panel inflates those composites. This receipt did not recompute either figure. No official-trace comparison and no live v11 comparison are in this tip. G1, G2, and G3 were not scored. The poker G1, G2, and G3 bars were not loosened. No Nash equilibrium is claimed. No proven improvement versus live MAIN v11 is claimed.

## Left alone

TEST was not posted. The TEST key was not sent. `tank/runscript.js` stays the file that was already on git main (sha256 `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, 17,631 bytes). The in-flight tank MAIN tip was not edited and was not reposted. PR #247, PR #244, and PR #243 were not merged and were not the base of this branch.
