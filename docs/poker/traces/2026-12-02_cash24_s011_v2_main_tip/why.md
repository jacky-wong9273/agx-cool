# Why this MAIN tip

Jacky, in the Poker Game Expert chat at 19:56:40 HKT Asia/Hong_Kong on 2 Dec 2026, said: "Ok, reexport and tip. But can you double confirm that this is not the issue of our model size is too large?" PA recorded that sentence as official MAIN only. It is not a TEST tip, and it is not a merge to git main. The Expert does not post.

Before that tip-go, at 19:50:32 HKT, the Expert had already told Jacky that local init times are not a claim the platform will admit the file, and that the 0.2 s act budget is still missed. Fixing that act budget needs a smaller network. Jacky authorized the tip anyway.

After the re-export, the Expert also told Jacky that the two prior `init_failed` rejections were not a 4 MiB source overflow and not a 128 MB heap overflow, and that the act budget is still exceeded on this new file.

## What this tip does not establish

No official-trace comparison was run. No live official MAIN v11 comparison was run. Official traces remain planned for 2026-12-03 08:00 HKT Asia/Hong_Kong. They were not pulled for this tip.

This receipt does not claim a G1, G2, or G3 official-window pass. It does not claim a proven improvement versus live MAIN v11. It does not claim a Nash equilibrium. The poker G1, G2, and G3 bars were not edited and were not lowered.

The self-play composite for this snapshot is 4989.3 on 1000 decks. The exporter report's `best_eval` score is 4989.303. That score is inflated by the station panel. This receipt did not recompute it. It is not an official-window result.

## Why this file

Two earlier official MAIN posts of the same s011 / `best.pt` weights failed admission. Both were `init_failed` at run 0, seed 0, step 0. This file is a new loader. It is not those bytes.

- Old loader `cash24_best.js`, sha256 `730b85861181ceed6ea05fc2d33e1f6fbc133e0c73c956ac8a7bfbb2e7e83750`, `request_id` `bae5137d-1cb4-5c3f-a026-a51f626263c4`, receipt [PR #250](https://github.com/jacky-wong9273/agx-cool/pull/250). #250 stays open and unmerged.
- Faster `CN_B64P` loader `cash24_best_fast.js`, sha256 `c25b7c72f733932db5779bf19898e954b338ebe7bf1e0563f8e0589c89e1c8da`, `request_id` `ba8525f3-9fe7-525f-b3d3-95dc95559b19`, receipt [PR #251](https://github.com/jacky-wong9273/agx-cool/pull/251). #251 stays open and unmerged.

This tip does not post either of those hashes and does not push to those branches.

This file is an official re-export of the same `runs/cash24/best.pt` weights through the PR #247 base85 loader. The attached stdout names exporter source commit `d2e7ba55eeaeef7705c14bdd1e6c418b9de9df9f`. The checkpoint is periodic snapshot s011 at 11.0006 h, updates 1097, 18,635,077 hands, 145,647,981 decisions, 2,548,186 parameters, preset full24h. Checkpoint weights sha256 `729309bd0fb4c2feea8a4e005199b148b65cf128c583610045b8f463d07c0a0f`. The loader in these bytes is base85 decode through `cnBytes_` and `cnLoad_`. The old `const CN_B64 =` table is not in this file. The `CN_B64P` pair decoder is not in this file.

- file sha256 `71cb483c54453fe5206a8f54badf5accd38b1edf53934539fe721a8014e114b5`
- 3,410,308 bytes (3330.4 KiB of the 4096 KiB AGX cap)
- int8 weights, policy sample

The 1000-view Node versus PyTorch check in `cash24_best_v2_report.json` passed: 0 feature mismatches, 0 greedy mismatches, 0 sampled mismatches, 0 action mismatches, 0 illegal actions. Int8 drift versus float32 on that check: logit max abs 0.22923755645751953, prob max abs 0.043103904765971035, TV mean 0.0017794008499214904, TV max 0.04310390476597099, greedy agreement 1.0. Node act mean 4.069 ms, worst 12.555 ms, load 86.2 ms. Node is not the admission check. That check is an export parity check. It is not a G1, G2, or G3 official-window score.

This receipt branch starts from git main `bf7f57c370a27b06306fcccabb8b688919493db5`. It does not start from #251, #250, #247, #244, or #243.

## Local QuickJS timing of this file

`cash24_best_v2_report.json` records a local pip quickjs 1.19.4 init gate on the export machine, which is not agx.cool. Load median 0.288 s, 0.355 of the 0.812 s rejected-loader reference (gate 0.5). Projected ×3.2 = 0.922 s, ×4.8 = 1.383 s, ×6 = 1.728 s. Heap used 15,594,612 bytes, 14.9 MiB of the 128 MiB limit (134,217,728 bytes). Six of six concurrent loads under a 2 s time limit finished (1.953 s process CPU). The report's local init gate is pass.

That local result is not a platform measurement and is not a guarantee of admission. This receipt does not claim the init failure is fixed on agx.cool.

The same report still exceeds the 0.2 s act budget: opening 6-max preflop 0.179 s, flop with 21 actions 0.308 s, river with 35 actions 0.382 s, worst ×3.2 = 1.221 s. The stdout says that overage was not gated. Jacky was told the act budget was still missed, and authorized the tip anyway.

The two prior `init_failed` rejections were not a 4 MiB source overflow and not a 128 MB heap overflow. This file is 3330.4 KiB of 4096 KiB. The local heap figure above is 14.9 MiB of 128 MiB.

## What the platform returned

The MAIN post of these exact bytes was rejected at admission. HTTP 202 `admission_checking`, then status `rejected`. Detail: run 0, kind `init_failed`, seed 0, step 0, "The competition strategy failed initialization." No confirm was sent. The export was not edited after that rejection, and the submission was not retried. Official MAIN poker stayed version 11, `code_hash` `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`. There is no new official version number. The local init gate does not replace that admission result.
