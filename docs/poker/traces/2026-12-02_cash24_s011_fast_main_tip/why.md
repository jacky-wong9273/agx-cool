# Why this MAIN tip

Jacky, in the Poker Game Expert chat at 18:40:03 HKT Asia/Hong_Kong on 2 Dec 2026, said: "Load and export a decoded faster script, and tip." PA recorded that sentence as official MAIN only. It is not a TEST tip, and it is not a merge to git main. The Expert does not post.

Before that 18:40 tip-go, Jacky was told that one forward pass may still exceed the 0.2 s per-action cap. The figure he was given was an earlier QuickJS 1.19.4 measurement on the diagnosis host, about 75 ms, which is about 240 ms after this repo's 3.2× `PLATFORM_QUICKJS_FACTOR`. He said to tip anyway.

## What this tip does not establish

No official-trace comparison was run. No live official MAIN v11 comparison was run. Official traces remain planned for 2026-12-03 08:00 HKT Asia/Hong_Kong. They were not pulled for this tip.

This receipt does not claim a G1, G2, or G3 official-window pass. It does not claim a proven improvement versus live MAIN v11. It does not claim a Nash equilibrium. The poker G1, G2, and G3 bars were not edited and were not lowered.

The self-play composite for this snapshot is 4989.3 on 1000 decks. The exporter report's `best_eval` score is 4989.303. That score is inflated by the station panel. This receipt did not recompute it. It is not an official-window result.

## Why this file

The previous official MAIN post of the same s011 weights used the old loader. That file is sha256 `730b85861181ceed6ea05fc2d33e1f6fbc133e0c73c956ac8a7bfbb2e7e83750`, 3,633,257 bytes, `request_id` `bae5137d-1cb4-5c3f-a026-a51f626263c4`, receipt [PR #250](https://github.com/jacky-wong9273/agx-cool/pull/250). Admission rejected it with `init_failed` at run 0, seed 0, step 0. The recorded cause is that top-level weight unpack in QuickJS exceeded the 2 s init cap, so `act` never registered. #250 stays open and unmerged. This tip does not post those bytes and does not push to that branch.

This file is a new export of the same `runs/cash24/best.pt` weights. The checkpoint is periodic snapshot s011 at 11.0006 h, updates 1097, 18,635,077 hands, 145,647,981 decisions, 2,548,186 parameters, preset full24h. Checkpoint weights sha256 `729309bd0fb4c2feea8a4e005199b148b65cf128c583610045b8f463d07c0a0f`. It was re-exported through the faster decoder at PR #247 commit `1bfb3de1d4db994dff1c3479e172bc5d74d8e4e7`. It is a re-export, not a runtime splice of the rejected file. The loader in these bytes is the `CN_B64P` pair decoder and the 256-value int8 lookup. The old `const CN_B64 =` table is not in this file.

- file sha256 `c25b7c72f733932db5779bf19898e954b338ebe7bf1e0563f8e0589c89e1c8da`
- 3,635,222 bytes (3550.0 KiB of the 4096 KiB AGX cap)
- int8 weights, policy sample

The 1000-view Node versus PyTorch check in `cash24_best_fast_report.json` passed: 0 feature mismatches, 0 greedy mismatches, 0 sampled mismatches, 0 action mismatches, 0 illegal actions. Int8 drift versus float32 on that check: logit max abs 0.22923755645751953, prob max abs 0.043103904765971035, TV mean 0.0017794008499214904, TV max 0.04310390476597099, greedy agreement 1.0. Node act mean 3.762 ms, worst 14.686 ms, load 55.6 ms. Node is not the admission check. That check is an export parity check. It is not a G1, G2, or G3 official-window score.

The exporter commit is unmerged PR #247. This receipt branch starts from git main `bf7f57c370a27b06306fcccabb8b688919493db5`. It does not start from #250, #247, #244, or #243.

## Local QuickJS timing of this file

`FAST_EXPORT.md` and `cash24_best_fast_timing.json` record three QuickJS 1.19.4 evals of this file on the measurement box (pip `quickjs==1.19.4`, `time.process_time()` around `ctx.eval` of the full script, memory limit 128 MiB, then one `act` on a 6-max opening view). Factor 3.2 is `PLATFORM_QUICKJS_FACTOR` from `tank/scripted/engine/constants.py` at `1bfb3de1`. Caps used for the comparison are 2 s init and 0.2 s per action. These times were not measured on agx.cool.

| run | init process | init × 3.2 | vs 2 s | act process | act × 3.2 | vs 0.2 s | action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.738661 s | 2.363716 s | over | 0.163251 s | 0.522403 s | over | call |
| 2 | 0.711112 s | 2.275559 s | over | 0.164221 s | 0.525507 s | over | call |
| 3 | 0.722015 s | 2.310448 s | over | 0.163974 s | 0.524717 s | over | raise to 725 |

Init process on this box was 0.711–0.739 s, which is 2.28–2.36 s after ×3.2, over the 2 s cap on this box. Act process was 0.163–0.164 s, which is 0.52–0.53 s after ×3.2, over the 0.2 s cap on this box. `typeof act` was `function`, `CN_ERR` was null, and `act` returned a legal action on every run.

The same note says this box is slower than the earlier diagnosis host. On this box the old rejected file initialized in about 1.22–1.28 s, against about 0.63 s on that host. Applying 3.2× to this box's raw times therefore overstates platform time relative to that calibration host. No rescaled admission number is claimed.

## What the platform returned

The MAIN post of these exact bytes was rejected at admission. Status `init_failed` at run 0, seed 0, step 0: "The competition strategy failed initialization." No confirm was sent. The export was not edited after that rejection, and the submission was not retried. Official MAIN poker stayed version 11, `code_hash` `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`. There is no new official version number. This receipt does not claim the init failure is fixed on agx.cool. The local `typeof act` result does not replace that admission result.
