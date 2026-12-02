# Why this MAIN tip

Jacky, in the Poker Game Expert chat at 16:50:33 HKT Asia/Hong_Kong on 2 Dec 2026, said: "Poker training is completed, runs folder is moved from the gpu node to C:\Users\jackywong\Projects\~\poker-caiduo-v2\. Check the validity and tip to main."

The Expert then held the tip. At 16:52:34 HKT the Expert told Jacky the 24-hour job completed cleanly and was not a live bot yet, because nothing had been exported to `poker/runscript.js`. The Expert also said there was no official-trace comparison and no live v11 comparison, that this is not a Nash claim, that the self-play composite is inflated by the station panel, and that the stronger periodic snapshot is s011 at 11 h (+4,989 on 1,000 decks) rather than `final.pt` (+4,093 mbb/hand on a 4,000-deck eval). At 17:41:38 HKT, after a valid export check, the Expert again held the live MAIN tip for those same reasons and said that if Jacky wanted a live tip anyway, `export/cash24_best.js` was the stronger of the two files.

Jacky, same chat, 17:45:15 HKT Asia/Hong_Kong on 2 Dec 2026, after that warning: "Tip the best first, now. We will then later pull the traces to see tmr 8am, as communicated with agx PA."

This receipt posts official MAIN only. TEST was not posted. Git main was not merged. This receipt was left open. Tank was not posted.

## What this tip does not establish

No official-trace comparison was run. No live official MAIN v11 comparison was run. Official traces are planned for 2026-12-03 08:00 HKT Asia/Hong_Kong. They were not pulled for this tip.

This receipt does not claim a G1, G2, or G3 official-window pass. It does not claim a proven improvement versus live MAIN v11. It does not claim a Nash equilibrium. The poker G1, G2, and G3 bars were not edited and were not lowered.

The self-play composites above are the numbers the Expert reported to Jacky. They are inflated by the station panel. This receipt did not recompute them. The exporter report's `best_eval` for the file that was posted is s011, score 4989.303, at 11.0006 h. That score is the scripted-panel composite, not an official-window result. `final.pt` was not the file posted. `cash24_final.js` (sha256 `9ab0c1ff48fe7b5e4bb84f1db8077305f0edcd18ec6253b6d21bd6913b042ce3`) was not posted.

## Why this file

The posted bytes are `cash24_best.js`, the export of `runs/cash24/best.pt`. That checkpoint is periodic snapshot s011.

- updates/version 1097
- 18,635,077 hands
- 145,647,981 decisions
- 2,548,186 parameters
- int8 weights, policy sample, preset full24h
- checkpoint weights sha256 `729309bd0fb4c2feea8a4e005199b148b65cf128c583610045b8f463d07c0a0f`
- file sha256 `730b85861181ceed6ea05fc2d33e1f6fbc133e0c73c956ac8a7bfbb2e7e83750`
- 3,633,257 bytes (3548.1 KiB of the 4096 KiB AGX cap)

The 1000-view Node versus PyTorch check in `cash24_best_report.json` passed: 0 feature mismatches, 0 greedy mismatches, 0 sampled mismatches, 0 action mismatches, 0 illegal actions. Int8 drift versus float32 on that check: logit max abs 0.22924041748046875, prob max abs 0.04310329634415, TV mean 0.0017794090944225913, TV max 0.04310329634414999, greedy agreement 1.0. Act mean 3.502 ms, worst 8.008 ms, load 54.6 ms. That check is an export parity check. It is not a G1, G2, or G3 official-window score.

The export comment at the top of the file still says "Not a tip" and "No Nash-equilibrium or exploitability claim." The bytes were not edited to change that comment.

The exporter lives on unmerged PR #247 (head `8cecec3f9858eb460863b033b5208c47d077d015`, stacked on #244 / #243). This receipt is the JS file and these docs. The branch starts from git main `bf7f57c370a27b06306fcccabb8b688919493db5`. It does not start from #247, #244, #243, or any other open branch.

## What the platform returned

The MAIN post of these exact bytes was rejected at admission. Status `init_failed` at run 0, seed 0, step 0: "The competition strategy failed initialization." No confirm was sent. Official MAIN poker stayed version 11, `code_hash` `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`. There is no new official version number. The export was not changed to chase that check, and the G1, G2, and G3 bars were not touched.
