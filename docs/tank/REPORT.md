# Multiplayer Tank Battle — report

Per-competition shipping + evidence log. **Do not** mix the other game into this file.

## How to use

For every change that affects this competition (especially each `main` push that posts to agx.cool), append an entry covering:

1. **Why** — goal / hypothesis / bug
2. **What changed** — runscript / config / process
3. **Data-driven results** — leaderboard, mbb or score, match outcomes
4. **Traces** — links or paths under `docs/tank/traces/` (`training.jsonl`, replay ids)

## Trace history index

| Date | Tip | Job / match ids | Files | Used for |
| --- | --- | --- | --- | --- |
| 2026-10-15 | v6 `5ad16ec5f35e` | eight ranked rounds 00:05–00:40Z (`f73461f9`, `f24b2e11`, `cd4d3fb0`, `f8ae1fde`, `827c76af`, `a24d0e70`, `e5d2aa23`, `cbfb5e5d`) | `traces/2026-10-15_v6_*` | Live D1–D5 gates. Stars and place pass; deaths and ring off-star deaths miss. D5 stays. |
| 2026-10-15 | v3–v5 overnight | 157 jobs, 10:00–23:00Z (`20c1914c` × 135, `21f256bd` × 21, `4feadae1` × 1) | `traces/2026-10-15_overnight_*_training.jsonl`, `traces/2026-10-15_overnight_jobs.jsonl` | Live star-farm vs cloak; PR #24 low-hp read. Full table in `OVERNIGHT_2026-10-15.md` |
| 2026-10-14 | v3 `4feadae11754` | `085e7fd3-c0d6-497e-8003-548378fc88cc` | `traces/2026-10-14_v3_4feadae11754_085e7fd3-c0d6-497e-8003-548378fc88cc_*` | Version 3 gate miss, seat 2: stars 1, early death tick 352, faults 0/271 |
| 2026-10-14 | v3 `4feadae11754` | `7b9315ca-b560-4108-8d83-b0b52cb243b8` | `traces/2026-10-14_v3_4feadae11754_7b9315ca-b560-4108-8d83-b0b52cb243b8_*` | Version 3 gate miss, seat 2: stars 1, early deaths 0, wait-only 86%, idle t596–1200 at `[4,17]`, faults 0/467 |
| 2026-10-14 | v3 `4feadae11754` | `f7e29dc2-1f48-4379-be89-ddd3736ac237` | `traces/2026-10-14_v3_4feadae11754_f7e29dc2-1f48-4379-be89-ddd3736ac237_*` | Version 3 gate miss, seat 0: stars 4, early death tick 384, faults 0/246 |
| 2026-10-14 | v3 `4feadae11754` | `8f76e226-fe63-469b-8dde-238b8a1ab63e` | `traces/2026-10-14_v3_4feadae11754_8f76e226-fe63-469b-8dde-238b8a1ab63e_*` | Version 3 gate miss, seat 2: stars 2, early deaths at 161 and 360, fire at t121 with `skillCd === 0` and `hp === 1`, faults 0/446 |

Raw exports live on `main` under `traces/` (the version-3 ship commit). This `dev` cut cites them and does not re-post. Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-10-15 — v6 D1–D5 live tip (agx version 6, SHA `3c5a8fb`)

- **Why:** Overnight version 5 (n=135) dies 1.94 times a match, and 174/297 deaths (59%) are at 1 hp inside Chebyshev 3 off a star cell. D5 holds a covered cell in that no-star window instead of the D3 ring cell. The live test is the PR #26 gate list, judged on the first 8 ranked matches after the post.
- **What changed:** Posted `tank/runscript.js` only, bytes of `3c5a8fb880395a6585b9bbd3fec49919831a62a6` (blob `11fd023abc580c6b5b2f3596857c3ea98fdc1484`, 29,980 bytes, sha256 `5ad16ec5f35e1f5b61c7f4b2c0a9cfe0a6644ccb8a6f02c9e4266d9b96728e0d`). The file was not edited for this tip. Poker was not posted. Git `main` was not updated. One admission POST, then one confirm POST. Notes: `v6 D1-D5 low-hp cover from 3c5a8fb (PR #26; tank only; not main)`.
- **Live tip:** agx version **6**, `request_id` `55a73780-190c-5936-8897-c95c2974a80b`, `code_hash` `5ad16ec5f35e1f5b61c7f4b2c0a9cfe0a6644ccb8a6f02c9e4266d9b96728e0d` (`5ad16ec5f35e`), `version_id` `a743cb80-e494-4660-a290-f732931ac435`, `created_at` `2026-10-15T00:03:56.168057+00:00`. POST **202** `admission_checking` (`x-request-id` `8b4d4dcab27a4f5c946e7407521daab0`; `source_sha256` matches the file). Status GET `passed` (`x-request-id` `b3a55f2fc34d400f88dfabf1a1b363c2`). Confirm POST **201** (`x-request-id` `af248660f2aa4381997b653bd1f8db77`), entry `active`, `effective` `next_round`. `GET /me/competitions` shows tank `current_version` 6. All eight training headers carry this `version_id` and `source_hash`.
- **Data-driven results:** Eight ranked rounds, 00:05Z through 00:40Z. Points are the final replay score (`3·kills + 2·stars + 2·lives left`). Ticks at 1 hp count alive simulation ticks with `hp == 1`. A ring off-star death is `hp == 1` before the kill, Chebyshev ≤ 3 from the floored center, and the cell is not one of the five star sites. Place is `ranks[seat] + 1`. Faults are decision `fault: true` plus `result.faults[seat]`. Fire is a `fire` command in the training action. Hit rate is replay hits divided by replay shots.

  | Round | Job | Seat | Place | Points | Stars | Kills | Deaths | 1 hp ticks | Ring 1 hp off-star | Hit | Wait | Longest idle | Faults | Fires |
  | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: |
  | 00:05 | `f73461f9` | 1 | 1 | 55 | 18 | 5 | 1 | 60 | 1/1 | 40.0% | 30.7% | 27 | 0 | 34 |
  | 00:10 | `f24b2e11` | 2 | 1 | 36 | 13 | 2 | 1 | 51 | 1/1 | 36.7% | 35.0% | 33 | 0 | 50 |
  | 00:15 | `cd4d3fb0` | 2 | 1 | 26 | 9 | 2 | 2 | 163 | 1/2 | 20.5% | 14.4% | 12 | 0 | 49 |
  | 00:20 | `f8ae1fde` | 3 | 4 | 7 | 2 | 1 | 3 | 98 | 2/3 | 22.2% | 0.8% | 8 | 0 | 37 |
  | 00:25 | `827c76af` | 2 | 2 | 25 | 8 | 3 | 3 | 338 | 3/3 | 41.7% | 31.3% | 33 | 0 | 40 |
  | 00:30 | `a24d0e70` | 0 | 3 | 14 | 4 | 2 | 3 | 142 | 3/3 | 34.1% | 9.5% | 14 | 0 | 42 |
  | 00:35 | `e5d2aa23` | 1 | 3 | 10 | 5 | 0 | 3 | 289 | 3/3 | 40.7% | 22.5% | 32 | 0 | 27 |
  | 00:40 | `cbfb5e5d` | 2 | 1 | 36 | 10 | 4 | 1 | 356 | 1/1 | 28.2% | 21.8% | 31 | 0 | 40 |

  Deaths, all 17 at 1 hp. The two that are outside the off-star ring bucket are `cd4d3fb0` tick 134 cell `[4, 8]` (Chebyshev 6) and `f8ae1fde` tick 619 cell `[10, 10]` (center star site).

  | Round | Tick | Cell | Killer | Loadout |
  | --- | ---: | --- | --- | --- |
  | 00:05 | 228 | `[11, 10]` | li xintong | boost |
  | 00:10 | 462 | `[8, 9]` | Oliver James | shield |
  | 00:15 | 134 | `[4, 8]` | Joe Lo | boost |
  | 00:15 | 289 | `[8, 10]` | Joe Lo | boost |
  | 00:20 | 110 | `[10, 9]` | Oliver James | shield |
  | 00:20 | 411 | `[11, 11]` | tommy_b | boost |
  | 00:20 | 619 | `[10, 10]` | tommy_b | boost |
  | 00:25 | 115 | `[9, 9]` | 小刘鸭 | shield |
  | 00:25 | 330 | `[9, 9]` | 小刘鸭 | shield |
  | 00:25 | 995 | `[9, 8]` | 小刘鸭 | shield |
  | 00:30 | 196 | `[9, 11]` | COMP7607 Classroom Demo | shield |
  | 00:30 | 385 | `[12, 10]` | PigTester001 | shield |
  | 00:30 | 565 | `[13, 8]` | PigTester001 | shield |
  | 00:35 | 257 | `[12, 8]` | 小刘鸭 | shield |
  | 00:35 | 386 | `[8, 7]` | 小刘鸭 | shield |
  | 00:35 | 652 | `[11, 13]` | Bunz | shield |
  | 00:40 | 111 | `[10, 9]` | probablyjoe | pierce |

  D1–D5 on these eight logs: 41 decisions at 1 hp with the shield down facing a hot center star, 3 of them standing on that star and 4 moving closer. Shield-down close-line windows 135, and the next cell broke the line in 101; 4 deaths landed within 8 ticks of a shield drop. Repair pickups 12, and 0 of them while we were strictly nearest to a live star. D5's window (1 hp, shield down and on cooldown, no live star, a rival in sight) covers 687 ticks, 311 of them (45%) already on a covered cell.

  | Gate | Bar | Result | Call |
  | --- | --- | --- | --- |
  | Faults | 0 | 0 decisions, 0 outcome | PASS |
  | Fire | > 0 every match | 27, 34, 37, 40, 40, 42, 49, 50 | PASS |
  | Deaths / match | ≤ 1.80 | **2.125** (17/8) | MISS |
  | 1 hp ring deaths off a star | ≤ 50% of deaths | **15/17 = 88.2%** | MISS |
  | Ticks at 1 hp | median ≤ 420 | 51, 60, 98, 142, 163, 289, 338, 356 → **152.5** | PASS |
  | Stars | median ≥ 6; drop D5 below 5 | 2, 4, 5, 8, 9, 10, 13, 18 → **8.5** | PASS; D5 stays |
  | Place | median ≤ 2 | 1, 1, 1, 1, 2, 3, 3, 4 → **1.5** | PASS |
  | Wins | ≥ 40% | **4/8 = 50%** | PASS |

  Points median is 25.5 (7, 10, 14, 25, 26, 36, 36, 55). Pooled hit rate is 98/302 = 32.5%. Longest idle is 33. Version 5's overnight reference was deaths 1.94, ring off-star 59%, 1 hp ticks median 488, stars median 6, place median 2, wins 40%. On this sample the star and place bars move the right way, and the time spent at 1 hp is shorter (median 152.5 ticks against 488). The deaths that still happen are the same bucket D5 was built to shrink: 15 of 17.
- **Gate call:** **MISS.** Faults, fire, 1 hp-tick median, stars, place, and wins pass. Deaths per match and the ring off-star share miss. Stars median is 8.5, above 5, so D5 stays. This is not a second post.
- **Traces:** `traces/2026-10-15_v6_<jobId>_{training.jsonl,replay.json,job.json}` and receipt `traces/2026-10-15_v6_5ad16ec5f35e_submission.json`.

### 2026-10-15 — v6 (D1–D5) for the 08:00 HKT round (dev, PR #26)

- **Why:** The overnight export (`OVERNIGHT_2026-10-15.md`, version 5 × 135) puts 265/297 deaths at 1 hp, and the biggest bucket is **174** at 1 hp inside Chebyshev 3 *off* a star cell. v6 (PR #24) covers the on-star deaths (D1) and the shield gap (D2). Its no-star waiting cell (D3) still sits inside Chebyshev 3 at 1 hp, among the center shield tanks that kill us (小刘鸭 17, XDDCC 16, COMP7607 13).
- **Numbering:** PR #24's D1–D4 build (`8e3533c`) was never posted to agx.cool, so this shipping build is tank **v6** = D1–D5. The branch name `cursor/overnight-v7-v6-runscripts-3993` predates the correction and is not a version label.
- **What changed:** `tank/runscript.js` = PR #24's D1–D4 (`8e3533c`) plus **D5**: hp ≤ 1, shield down and on cooldown, no live star, a rival in sight, idle < 30 → hold or path to the nearest covered cell (grass or no open line, inside Chebyshev 5) instead of the D3 ring cell. Star loop, D1–D4, fire, shield casts, boost tag, and safety unchanged. `tank/sim/*` comes in from PR #24. Plan: `docs/tank/PLAN_v6.md` (D5 and §6). No agx.cool submit from this branch. No `main` push.
- **Data-driven results (local, not ranked):** smoke on all 157 overnight training logs PASSED: 29,407 calls, invalid 0, thrown 0, caught 0, p99 1.618 ms, source 29,980 bytes; mirror ×4 faults 0, idle ≤ 34, every seat fires. Against three v5 copies (seeds 31 and 47, 192 matches) D1–D4 → D1–D5: wins 73 → 85, deaths 2.56 → 2.39, place mean 2.15 → 2.05, stars mean 3.58 → 3.56. Against controller + rusher + ambusher: wins 92 → 89, place mean 1.75 → 1.75, stars mean 6.73 → 6.25. Faults 0 in every row.
- **Live gates (≥ 8 matches):** faults 0 and fire every match; deaths ≤ 1.80 (v5 1.94); 1 hp ring deaths off a star ≤ 50% (v5 59%); ticks at 1 hp median ≤ 420 (v5 488); stars median ≥ 6, drop D5 (back to PR #24's D1–D4) below 5; place median ≤ 2, wins ≥ 40%.
- **Traces:** `docs/tank/traces/2026-10-15_overnight_*_training.jsonl` (157).

### 2026-10-15 — overnight export, versions 3–5 (docs only)

- **Why:** Score the live tank window from 2026-10-14 10:00Z through 23:00Z, including cloak version 4 and the star-farm version 5, and hold PR #24 (low-hp discipline, `8e3533c` / runscript `1ea00bb`) up against those matches.
- **What changed:** Nothing in `tank/runscript.js`. No agx.cool submit. No `main` push. Traces: `docs/tank/traces/2026-10-15_overnight_<jobId>_training.jsonl` and `2026-10-15_overnight_jobs.jsonl`. Narrative: `docs/tank/OVERNIGHT_2026-10-15.md`.
- **Versions:** v3 `4feadae11754` × 1 (the 10:00Z round). v4 cloak `21f256bdaac2` × 21. v5 star-farm `20c1914c63ea` × 135 (notes: `v6 shield star-farm from a8f39f5`, posted 11:45Z).
- **Data-driven results:** Version 5 place mean **2.26**, median **2**, wins **54/135**, top 2 **76/135**, points median **19**, stars median **6**, kills median **2**, deaths mean **1.94**, ticks at 1 hp median **488** (49% of the match), wait median **16.6%**, idle ≥ 50 in **4/135**, early death **127/135**, faults **0/24002**. Version 4: wins **0/21**, place median **4**, stars median **2**, kills median **0**, wait median **53%**, idle ≥ 50 in **10/21**, faults 0. Rating series: 1650.7 at 10:00Z, 1091.0 at 11:40Z, 1059.3 at 11:45Z, **1754.9** at 23:00Z. Board snapshot rank 59/94.
- **Place on version 5:** 1st 54 matches, 31.5 pts, 9.59 stars, 3.35 kills, 354 ticks at 1 hp. 4th 30 matches, 9.7 pts, 2.40 stars, 0.97 kills, 588 ticks at 1 hp. Deaths are ~2 in every place.
- **Deaths:** 297 `died` events in the window, 262 of them on version 5. 265/297 start at 1 hp. 174 are 1 hp inside Chebyshev 3 off a star cell, 36 are on a star cell, 55 are 1 hp outside the ring. Version 5 stars: 258 at 1 hp, 258 at 2 hp, 319 at 3 hp. Deaths within 40 ticks of a star: 40.
- **Opponents:** Board leaders Anoxia D, Nira, and hhx200405 are absent. Kills on us come from center shield tanks (小刘鸭 17 in 16, XDDCC 16 in 13, COMP7607 Classroom Demo 13 in 15) and from boost hulls (Nate, boost on 24% of seen ticks, dC 1.6, 11 kills in 10). No cloak rival cleared 5% of seen ticks.
- **PR #24:** Supported as the next tip. It refuses a hot center star at 1 hp unless we have a 6-tick lead and no line, steps off a close line when the shield is down, waits on the quietest cell inside Chebyshev 3, and searches repairs out to 8 steps. That matches the 1 hp ring deaths. The lead exception is required: firsts are first because of stars (9.6 vs 2.4), and 31% of version-5 stars are taken at 1 hp. Cloak stays parked.
- **Ranked:** (1) live at 1 hp in the ring and still take a free star, (2) protect star count, the evening half already fell from star median 6 to 4 and place median 2 to 3, (3) leave cloak parked, (4) drop the early-death gate for this bot (127/135, including wins).
- **Per-job table:**

| UTC | Job | Ver | Place | Points | Stars | Kills | Deaths | Ticks at 1hp | Wait% | Idle | Faults |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 10:00 | `981c2747-7f02-445d-b512-145141b7aeb0` | v3 | 3 | 13 | 3 | 1 | 1 | 191 | 59.1 | 52 | 0 |
| 10:05 | `0695cb8f-7d8e-47df-a359-5bcf272c03c0` | v4 | 4 | 4 | 0 | 0 | 1 | 706 | 83.9 | 512 | 0 |
| 10:10 | `a7b93bc7-ac12-429a-91c5-79eec85f152c` | v4 | 4 | 4 | 1 | 0 | 2 | 348 | 77.2 | 136 | 0 |
| 10:15 | `894c5034-a467-42f5-a24e-126370dc31ed` | v4 | 4 | 2 | 0 | 0 | 2 | 938 | 49.5 | 728 | 0 |
| 10:20 | `2a003634-98f1-4344-bf60-0b4da761bd09` | v4 | 2 | 10 | 2 | 0 | 0 | 649 | 57.0 | 28 | 0 |
| 10:25 | `37c7ea0e-dc6c-4e5a-b123-e68dde828c6f` | v4 | 2 | 15 | 5 | 1 | 2 | 191 | 53.2 | 45 | 0 |
| 10:30 | `3f0cdf3c-9c5b-4663-8879-9b6f901adc28` | v4 | 4 | 6 | 2 | 0 | 2 | 536 | 52.3 | 35 | 0 |
| 10:35 | `df97732f-507d-46cf-9a62-6e5cd2be78a7` | v4 | 4 | 6 | 1 | 0 | 1 | 48 | 36.9 | 33 | 0 |
| 10:40 | `55a076cc-81b5-4958-97c4-af3b767c4f3d` | v4 | 4 | 6 | 2 | 0 | 2 | 146 | 64.9 | 74 | 0 |
| 10:45 | `fd1f0ed3-45f1-4832-8e5a-f4e14e493760` | v4 | 4 | 6 | 2 | 0 | 2 | 379 | 41.3 | 38 | 0 |
| 10:50 | `fa044256-9d08-47e1-93ee-b04e9607b366` | v4 | 2 | 17 | 5 | 1 | 1 | 58 | 47.3 | 33 | 0 |
| 10:55 | `abf711a0-8030-408f-8bcb-f871da3880c7` | v4 | 3 | 4 | 1 | 0 | 2 | 167 | 57.1 | 32 | 0 |
| 11:00 | `f8b49cc4-71f1-4555-a475-f2a4fbdc6ed6` | v4 | 4 | 2 | 0 | 0 | 2 | 794 | 80.0 | 157 | 0 |
| 11:05 | `c5486684-86b7-4da4-8550-9e36299ef523` | v4 | 4 | 7 | 1 | 1 | 2 | 198 | 45.9 | 33 | 0 |
| 11:10 | `a3f430a3-928c-4c27-8b0d-b5ecb86b2190` | v4 | 4 | 2 | 0 | 0 | 2 | 725 | 32.4 | 711 | 0 |
| 11:15 | `813b3757-6cae-4dfd-8e85-9966be6eb3d1` | v4 | 2 | 10 | 4 | 0 | 2 | 172 | 75.8 | 101 | 0 |
| 11:20 | `15a3bc8a-0935-4d10-9e3d-f79702ba001b` | v4 | 4 | 8 | 2 | 0 | 1 | 117 | 21.1 | 40 | 0 |
| 11:25 | `d2a78b2c-9d38-497f-a353-2fe5d594ae99` | v4 | 4 | 6 | 2 | 0 | 2 | 38 | 61.9 | 67 | 0 |
| 11:30 | `74057576-194a-40b2-bd1a-36f249540220` | v4 | 3 | 10 | 4 | 0 | 2 | 31 | 73.2 | 94 | 0 |
| 11:35 | `99556de8-b6c8-4900-8a05-f2a51756253e` | v4 | 3 | 8 | 3 | 0 | 2 | 203 | 36.8 | 34 | 0 |
| 11:40 | `160670ab-29fd-4ac0-a97e-ca37c7a8286a` | v4 | 2 | 14 | 4 | 0 | 0 | 44 | 28.6 | 27 | 0 |
| 11:45 | `6b1a5ec3-d280-48d9-9333-26638aa5354f` | v4 | 4 | 6 | 2 | 0 | 2 | 736 | 87.2 | 375 | 0 |
| 11:50 | `7a873244-d5c5-44cc-8274-27ce7334c137` | v5 | 1 | 30 | 8 | 4 | 2 | 155 | 21.0 | 34 | 0 |
| 11:55 | `0fb4a326-a14e-443e-a250-7975a4b1c5fb` | v5 | 1 | 43 | 13 | 5 | 2 | 149 | 14.0 | 37 | 0 |
| 12:00 | `5763ebf1-4f56-43c0-b438-3e9057a0ca9d` | v5 | 1 | 18 | 5 | 2 | 2 | 519 | 34.9 | 34 | 0 |
| 12:05 | `94c97f5c-0211-46c3-bfeb-f131ec37f996` | v5 | 1 | 31 | 13 | 1 | 2 | 431 | 26.9 | 37 | 0 |
| 12:10 | `f176c9ce-73d6-4f11-b2ff-6ef78d4882c2` | v5 | 1 | 32 | 9 | 4 | 2 | 161 | 10.6 | 46 | 0 |
| 12:15 | `1cc796fd-47e7-4030-9865-c2caef318273` | v5 | 1 | 61 | 21 | 5 | 1 | 33 | 37.6 | 37 | 0 |
| 12:20 | `8300a62a-cb7b-4599-a938-743e0ccf1d82` | v5 | 2 | 22 | 4 | 4 | 2 | 834 | 15.8 | 37 | 0 |
| 12:25 | `c20f9b1b-7400-4759-9b8a-4479f2603013` | v5 | 2 | 15 | 2 | 3 | 2 | 117 | 7.9 | 37 | 0 |
| 12:30 | `5665bd1b-5795-4c86-a372-9433fcf54e3e` | v5 | 1 | 23 | 9 | 1 | 2 | 489 | 30.3 | 36 | 0 |
| 12:35 | `9e876efa-86d7-42c7-8e22-a9e8a8e9e207` | v5 | 1 | 25 | 10 | 1 | 2 | 219 | 9.2 | 33 | 0 |
| 12:40 | `3331114b-c887-4f1a-9cc1-dc5e67ce0172` | v5 | 1 | 35 | 9 | 5 | 2 | 325 | 26.1 | 33 | 0 |
| 12:45 | `8aa593db-51d9-4f57-ad1a-6717f38ccf9f` | v5 | 1 | 26 | 9 | 2 | 2 | 152 | 24.7 | 33 | 0 |
| 12:50 | `0c7e2535-2f8f-445e-a1d2-93e61cdda7d9` | v5 | 1 | 46 | 13 | 6 | 2 | 185 | 18.5 | 34 | 0 |
| 12:55 | `a1113fde-b650-4068-8836-bcc574a181eb` | v5 | 2 | 21 | 8 | 1 | 2 | 702 | 23.2 | 33 | 0 |
| 13:00 | `0acc45a3-7031-4f1d-82c1-7346278b8f26` | v5 | 1 | 19 | 3 | 3 | 1 | 240 | 16.5 | 33 | 0 |
| 13:05 | `8a663e3f-269a-454c-b486-d0d960119a38` | v5 | 3 | 12 | 2 | 2 | 2 | 383 | 6.8 | 34 | 0 |
| 13:10 | `ca26b80d-8483-4280-8d77-0fb6a67c8d9f` | v5 | 1 | 39 | 14 | 3 | 2 | 543 | 31.0 | 34 | 0 |
| 13:15 | `7502ee2b-25b6-4d34-9ed0-0433ea003991` | v5 | 1 | 32 | 9 | 4 | 2 | 263 | 30.0 | 36 | 0 |
| 13:20 | `e5287142-a021-48c0-93a6-3d79e2196ded` | v5 | 3 | 17 | 6 | 1 | 2 | 836 | 9.1 | 38 | 0 |
| 13:25 | `42454c2d-6e2e-4044-b2ad-21de6029d277` | v5 | 1 | 28 | 10 | 2 | 2 | 424 | 24.9 | 34 | 0 |
| 13:30 | `2643ec0d-f1f1-4971-8f6f-60be9587b3a0` | v5 | 1 | 51 | 16 | 5 | 1 | 594 | 34.0 | 36 | 0 |
| 13:35 | `2291e345-5e49-4b35-a81c-e020c2225530` | v5 | 1 | 46 | 13 | 6 | 2 | 548 | 25.0 | 33 | 0 |
| 13:40 | `9ecd5b18-64f3-4234-8bda-4788e1b4ba25` | v5 | 2 | 23 | 9 | 1 | 2 | 758 | 17.5 | 37 | 0 |
| 13:45 | `2254fdd1-06ee-4397-ac45-242784c1c019` | v5 | 4 | 13 | 4 | 1 | 2 | 615 | 6.3 | 37 | 0 |
| 13:50 | `d1194f53-e8e7-48d4-9b5a-76ffd4a02d05` | v5 | 1 | 17 | 6 | 1 | 2 | 123 | 9.3 | 34 | 0 |
| 13:55 | `ddb768ec-c0bb-4981-8299-82c2c0a562e1` | v5 | 4 | 9 | 2 | 1 | 2 | 372 | 6.7 | 33 | 0 |
| 14:00 | `6c1d0f65-eeb4-451a-a871-5feb61d28d1a` | v5 | 1 | 51 | 16 | 5 | 1 | 753 | 49.4 | 36 | 0 |
| 14:05 | `7af4368c-7e24-4973-8210-bd12fe12eed9` | v5 | 1 | 21 | 5 | 3 | 2 | 79 | 18.4 | 32 | 0 |
| 14:10 | `50ec69b0-b199-4aef-a401-e8879ae27368` | v5 | 1 | 29 | 9 | 3 | 2 | 506 | 29.4 | 37 | 0 |
| 14:15 | `d1325ef3-de76-4502-8a11-79ec559a9dce` | v5 | 2 | 20 | 6 | 2 | 2 | 880 | 18.5 | 33 | 0 |
| 14:20 | `581adfb9-a4d9-44f4-88e9-5444f09e7d86` | v5 | 2 | 14 | 3 | 2 | 2 | 214 | 14.2 | 34 | 0 |
| 14:25 | `329a9980-ddf5-4641-9d4a-b7ac8a639343` | v5 | 4 | 8 | 3 | 0 | 2 | 105 | 23.0 | 33 | 0 |
| 14:30 | `9196ba96-da6d-460a-ad16-d73f7ca60edb` | v5 | 1 | 45 | 14 | 5 | 2 | 281 | 25.6 | 34 | 0 |
| 14:35 | `56229601-5311-47a9-af64-81d3d75bd075` | v5 | 3 | 13 | 4 | 1 | 2 | 962 | 10.8 | 39 | 0 |
| 14:40 | `009794d1-4714-411a-978d-0aba3f3f13a8` | v5 | 2 | 16 | 4 | 2 | 2 | 138 | 1.1 | 39 | 0 |
| 14:45 | `3c20353b-6828-4156-8885-2c4c0d67ee0b` | v5 | 2 | 23 | 6 | 3 | 2 | 275 | 30.6 | 35 | 0 |
| 14:50 | `a47d5309-84f8-4c1f-8ad5-9d20f21ad246` | v5 | 2 | 18 | 5 | 2 | 2 | 365 | 13.0 | 35 | 0 |
| 14:55 | `8d9d1420-2cf7-47a7-8e5c-1a0cd4986233` | v5 | 2 | 22 | 7 | 2 | 2 | 664 | 18.3 | 34 | 0 |
| 15:00 | `72e43304-84e1-4970-a959-39f4f9947be5` | v5 | 4 | 14 | 6 | 0 | 2 | 803 | 13.6 | 31 | 0 |
| 15:05 | `97ab104a-8303-4834-9eaa-7199266439db` | v5 | 3 | 16 | 7 | 0 | 2 | 711 | 20.6 | 34 | 0 |
| 15:10 | `4d2464ae-d997-4b33-aaa2-68b39d02fb4d` | v5 | 4 | 15 | 5 | 1 | 2 | 702 | 5.3 | 33 | 0 |
| 15:15 | `8bda7ea3-8e6e-443e-87e9-6775c3a80173` | v5 | 1 | 28 | 7 | 4 | 2 | 483 | 7.0 | 39 | 0 |
| 15:20 | `b1caf95c-4371-4c23-9b3b-baafe019398c` | v5 | 1 | 25 | 6 | 3 | 1 | 33 | 23.1 | 33 | 0 |
| 15:25 | `13dc98aa-ef77-41c5-9fd9-0df9b0bf3cf3` | v5 | 4 | 7 | 1 | 1 | 2 | 938 | 12.1 | 47 | 0 |
| 15:30 | `f84fff5e-a429-4257-a92a-077bda100438` | v5 | 1 | 37 | 10 | 5 | 2 | 115 | 16.1 | 34 | 0 |
| 15:35 | `fc51829b-90c1-4272-9957-173f14298bcc` | v5 | 4 | 9 | 2 | 1 | 2 | 641 | 2.7 | 33 | 0 |
| 15:40 | `7e1c643f-d96c-4bfb-9532-d6ad1d5d13ae` | v5 | 3 | 12 | 2 | 2 | 2 | 876 | 22.0 | 37 | 0 |
| 15:45 | `86d13acd-14ed-4933-95bf-797004838846` | v5 | 1 | 31 | 7 | 5 | 2 | 326 | 17.7 | 35 | 0 |
| 15:50 | `80e99719-94eb-417b-8c94-2335edf903b1` | v5 | 1 | 31 | 10 | 3 | 2 | 135 | 11.0 | 32 | 0 |
| 15:55 | `e334797d-18df-4f86-9ee2-e56dbd61e42a` | v5 | 1 | 39 | 14 | 3 | 2 | 728 | 28.3 | 62 | 0 |
| 16:00 | `2047f8a2-5557-4c57-b27b-2f2cc3ab5baa` | v5 | 1 | 26 | 6 | 4 | 2 | 352 | 14.0 | 36 | 0 |
| 16:05 | `3c7a62a3-87a1-40ff-a6fb-45c85e2aee97` | v5 | 1 | 22 | 7 | 2 | 2 | 468 | 12.2 | 33 | 0 |
| 16:10 | `b4873e9a-26d9-44cc-8aad-cfcd27c8ea52` | v5 | 2 | 27 | 11 | 1 | 2 | 826 | 30.1 | 34 | 0 |
| 16:15 | `119355fc-9e88-4df4-8d6d-5aeaa3f77524` | v5 | 1 | 20 | 6 | 2 | 2 | 218 | 16.0 | 34 | 0 |
| 16:20 | `7ec20009-9ef1-4e18-8882-684ea14f86c2` | v5 | 2 | 17 | 6 | 1 | 2 | 268 | 4.5 | 33 | 0 |
| 16:25 | `ae8199f7-d290-49cb-86e0-071b0326fce9` | v5 | 4 | 9 | 2 | 1 | 2 | 813 | 12.7 | 34 | 0 |
| 16:30 | `270854f3-598e-4f87-a6c9-a584a97b7f98` | v5 | 3 | 15 | 2 | 3 | 2 | 647 | 0.0 | 33 | 0 |
| 16:35 | `d1fedf86-46ee-421e-b7ba-2594ea172aaa` | v5 | 2 | 24 | 5 | 4 | 2 | 760 | 13.1 | 37 | 0 |
| 16:40 | `39562967-55be-4cf0-b2e8-27a892aa15d3` | v5 | 1 | 26 | 9 | 2 | 2 | 621 | 23.2 | 42 | 0 |
| 16:45 | `7ab2a265-845a-4c06-bace-866ecb53283c` | v5 | 1 | 34 | 13 | 2 | 2 | 481 | 13.5 | 35 | 0 |
| 16:50 | `b75b1f22-d7c6-4166-8ddf-8ecd20171b91` | v5 | 4 | 5 | 0 | 1 | 2 | 592 | 0.0 | 33 | 0 |
| 16:55 | `3e8cea45-0f41-46dd-90a1-c0e42bdc470a` | v5 | 1 | 45 | 17 | 3 | 2 | 547 | 16.6 | 35 | 0 |
| 17:00 | `091ed4b9-a0c2-4a65-b53f-15a673e4d99d` | v5 | 3 | 22 | 4 | 4 | 2 | 445 | 12.3 | 35 | 0 |
| 17:05 | `c1dfaeb2-885b-4402-8656-f6a168a2b320` | v5 | 4 | 6 | 2 | 0 | 2 | 152 | 18.9 | 37 | 0 |
| 17:10 | `7e71f991-2dab-4ae8-bf5d-de4e62138755` | v5 | 1 | 34 | 10 | 4 | 2 | 578 | 30.6 | 35 | 0 |
| 17:15 | `2a4a6b76-ee5d-4c62-bbe8-fd2e19fa33ec` | v5 | 4 | 14 | 3 | 2 | 2 | 616 | 2.2 | 34 | 0 |
| 17:20 | `f92c6169-3ba9-461b-8498-3dc787bea5b7` | v5 | 1 | 31 | 10 | 3 | 2 | 724 | 27.6 | 33 | 0 |
| 17:25 | `fdeca2ee-2d0e-4659-a829-dba586dcceb5` | v5 | 4 | 6 | 2 | 0 | 2 | 529 | 5.7 | 32 | 0 |
| 17:30 | `e9c27fe3-8d30-4329-9cf7-463a5f1e94e9` | v5 | 3 | 15 | 2 | 3 | 2 | 200 | 21.7 | 37 | 0 |
| 17:35 | `1b24b71b-0188-4e75-b933-5d5a99e88a8f` | v5 | 4 | 12 | 2 | 2 | 2 | 590 | 8.7 | 34 | 0 |
| 17:40 | `66885a1f-79df-4d6b-b9ab-490484ddc88f` | v5 | 3 | 14 | 3 | 2 | 2 | 391 | 3.2 | 34 | 0 |
| 17:45 | `21506cca-678f-47c6-bdb1-95436fee64d8` | v5 | 2 | 16 | 4 | 2 | 2 | 816 | 17.4 | 35 | 0 |
| 17:50 | `0f274d51-daee-4ac4-be91-2c0c69b78264` | v5 | 2 | 19 | 4 | 3 | 2 | 281 | 10.4 | 40 | 0 |
| 17:55 | `1cc67e56-2583-4eca-942a-f9d40ef7a5e8` | v5 | 4 | 8 | 3 | 0 | 2 | 661 | 19.4 | 34 | 0 |
| 18:00 | `dc8246ab-4e64-4bb0-a3ea-b7321db143ad` | v5 | 1 | 23 | 6 | 3 | 2 | 576 | 21.7 | 34 | 0 |
| 18:05 | `f5823c8d-0c5b-42a0-9933-ceba74b9698f` | v5 | 2 | 24 | 8 | 2 | 2 | 676 | 15.4 | 36 | 0 |
| 18:10 | `cf00259e-ccae-4e05-8ad8-d644edb763f0` | v5 | 1 | 25 | 7 | 3 | 2 | 348 | 13.1 | 32 | 0 |
| 18:15 | `97a6aa66-92bd-4749-b82c-2a32e2855922` | v5 | 3 | 18 | 5 | 2 | 2 | 413 | 26.2 | 37 | 0 |
| 18:20 | `c9b7f7d5-dd61-493e-860d-9375139a1980` | v5 | 3 | 11 | 3 | 1 | 2 | 843 | 18.4 | 36 | 0 |
| 18:25 | `ddffc333-a1b5-49e7-aa55-8b93d919604c` | v5 | 3 | 8 | 3 | 0 | 2 | 883 | 0.0 | 34 | 0 |
| 18:30 | `e21acf8b-1d55-4875-9389-15bebb2ddcf4` | v5 | 4 | 11 | 3 | 1 | 2 | 408 | 9.6 | 33 | 0 |
| 18:35 | `9adfc163-6f79-4a14-9a74-bf89cc951e41` | v5 | 3 | 14 | 3 | 2 | 2 | 899 | 11.1 | 703 | 0 |
| 18:40 | `3109bd6c-0eb3-44bd-b239-7792c88b3fac` | v5 | 3 | 17 | 6 | 1 | 2 | 215 | 16.7 | 34 | 0 |
| 18:45 | `7af74d90-96b7-4955-9594-4a1e52c09763` | v5 | 1 | 22 | 7 | 2 | 2 | 516 | 28.4 | 36 | 0 |
| 18:50 | `7ace10af-2d87-4983-aeaa-1eeab33679c1` | v5 | 4 | 7 | 1 | 1 | 2 | 866 | 23.2 | 35 | 0 |
| 18:55 | `41d68fb3-33c5-4331-a762-fab918af00b3` | v5 | 1 | 29 | 8 | 3 | 1 | 308 | 16.4 | 37 | 0 |
| 19:00 | `4b6fd176-0b28-4d53-a114-07f3fb656773` | v5 | 2 | 13 | 3 | 1 | 1 | 367 | 24.9 | 33 | 0 |
| 19:05 | `fbddf05f-8226-4795-ab8f-59e913370d81` | v5 | 4 | 9 | 2 | 1 | 2 | 78 | 11.4 | 34 | 0 |
| 19:10 | `4c9fb259-c252-4b2b-b70f-9396a7c7b31f` | v5 | 3 | 12 | 5 | 0 | 2 | 869 | 10.7 | 34 | 0 |
| 19:15 | `2307d6b5-f6f5-447c-94ae-6fadba070c06` | v5 | 2 | 27 | 11 | 1 | 2 | 659 | 19.7 | 34 | 0 |
| 19:20 | `11ab010a-6eba-47df-ba3b-7dd8df3f53f4` | v5 | 1 | 45 | 13 | 5 | 1 | 319 | 28.1 | 36 | 0 |
| 19:25 | `329b6e8a-4547-4fd8-bc78-f1a67dcaee72` | v5 | 2 | 19 | 7 | 1 | 2 | 667 | 15.1 | 35 | 0 |
| 19:30 | `dfd0a00e-257c-4d3d-a98c-2e0d30913c6a` | v5 | 4 | 4 | 1 | 0 | 2 | 810 | 17.0 | 32 | 0 |
| 19:35 | `3371be4b-a2d0-4df5-b878-f904f3083e9d` | v5 | 1 | 19 | 4 | 3 | 2 | 139 | 10.1 | 33 | 0 |
| 19:40 | `c3489602-19ae-46ab-9de6-b53031df6d18` | v5 | 4 | 10 | 4 | 0 | 2 | 668 | 15.0 | 33 | 0 |
| 19:45 | `6e8c9623-4cf9-4c23-a404-23663af9a57d` | v5 | 3 | 14 | 3 | 2 | 2 | 253 | 15.3 | 34 | 0 |
| 19:50 | `e67981d6-03d7-4435-84db-4b4757950b7c` | v5 | 1 | 32 | 9 | 4 | 2 | 509 | 40.8 | 34 | 0 |
| 19:55 | `0423b69a-9a5d-43b6-a0a5-e2cca2846333` | v5 | 4 | 6 | 2 | 0 | 2 | 315 | 14.0 | 33 | 0 |
| 20:00 | `caeb871e-ccca-4f91-92cd-28198fcb2b64` | v5 | 1 | 20 | 6 | 2 | 2 | 206 | 23.7 | 41 | 0 |
| 20:05 | `2eab4771-4025-42cf-b2f8-2c9f0d3ef880` | v5 | 3 | 22 | 4 | 4 | 2 | 634 | 24.0 | 34 | 0 |
| 20:10 | `887f0547-8eaa-4401-a77d-4f1643cca3c5` | v5 | 2 | 17 | 3 | 3 | 2 | 456 | 23.0 | 34 | 0 |
| 20:15 | `ec6a0195-a7c3-4b86-9a8f-ee913ce8bbf3` | v5 | 4 | 13 | 1 | 3 | 2 | 266 | 9.5 | 48 | 0 |
| 20:20 | `eb5bfdcf-ff7f-464e-8199-acaf7528c6ef` | v5 | 3 | 14 | 3 | 2 | 2 | 791 | 11.8 | 33 | 0 |
| 20:25 | `c8de4d9a-16d1-4b37-bba5-c8bba67f3440` | v5 | 4 | 15 | 2 | 3 | 2 | 733 | 21.4 | 33 | 0 |
| 20:30 | `3c3b0df0-a2d7-4c20-bb07-93ffa1a2d79c` | v5 | 3 | 16 | 4 | 2 | 2 | 795 | 18.8 | 35 | 0 |
| 20:35 | `852a100d-9dbf-45ee-a0b2-e99a206e8d63` | v5 | 1 | 36 | 11 | 4 | 2 | 248 | 11.7 | 36 | 0 |
| 20:40 | `cc8bf576-9d5d-4957-99ab-34d0a772e5f7` | v5 | 2 | 24 | 8 | 2 | 2 | 304 | 26.5 | 35 | 0 |
| 20:45 | `d29aed79-d7b6-46e3-b2b5-f58f9e4e66b9` | v5 | 3 | 8 | 3 | 0 | 2 | 371 | 3.5 | 33 | 0 |
| 20:50 | `51c05e5e-00f8-43c8-ba2a-79604eaf94f1` | v5 | 1 | 22 | 7 | 2 | 2 | 261 | 24.2 | 34 | 0 |
| 20:55 | `aa5d9eec-be52-4c47-8d9f-1c5898f3d72a` | v5 | 3 | 23 | 9 | 1 | 2 | 724 | 30.0 | 34 | 0 |
| 21:00 | `07f1df29-eafb-4a07-b708-a4ef2f5c5716` | v5 | 3 | 19 | 4 | 3 | 2 | 858 | 17.2 | 33 | 0 |
| 21:05 | `7f69af2f-d9c2-4b1a-ac1c-4090f88667fd` | v5 | 2 | 15 | 5 | 1 | 2 | 147 | 13.7 | 33 | 0 |
| 21:10 | `d5201c37-0a57-4b95-9480-33c645319fc6` | v5 | 4 | 7 | 1 | 1 | 2 | 909 | 23.7 | 35 | 0 |
| 21:15 | `cc5ad173-8204-4db4-9dd5-fd170b50ee1d` | v5 | 1 | 24 | 8 | 2 | 2 | 832 | 27.8 | 36 | 0 |
| 21:20 | `134a0f44-fc91-4b60-9921-6405f8740129` | v5 | 1 | 35 | 9 | 5 | 2 | 124 | 18.1 | 39 | 0 |
| 21:25 | `1b92bb98-206a-41b0-8477-26871e787783` | v5 | 3 | 16 | 4 | 2 | 2 | 581 | 5.5 | 34 | 0 |
| 21:30 | `c55f21c2-9ae7-4352-ab50-da8f06c62e89` | v5 | 3 | 14 | 3 | 2 | 2 | 310 | 5.6 | 33 | 0 |
| 21:35 | `be77a63c-27c7-4290-ba6f-c935a5ba6f89` | v5 | 4 | 9 | 2 | 1 | 2 | 801 | 17.1 | 37 | 0 |
| 21:40 | `050dccd5-5ec4-4915-823b-8dfdada37042` | v5 | 4 | 16 | 7 | 0 | 2 | 857 | 22.3 | 571 | 0 |
| 21:45 | `98746286-b22d-4016-8235-95bf035c2c03` | v5 | 4 | 7 | 1 | 1 | 2 | 543 | 2.9 | 34 | 0 |
| 21:50 | `4cbdd156-4e6f-4e20-9836-71fc306785f6` | v5 | 3 | 17 | 6 | 1 | 2 | 461 | 6.4 | 34 | 0 |
| 21:55 | `ab172761-2e5f-44dc-a17a-34efa909362c` | v5 | 3 | 18 | 5 | 2 | 2 | 697 | 19.6 | 35 | 0 |
| 22:00 | `69e7e7e0-3bb6-4f70-b480-b22f98db901b` | v5 | 1 | 29 | 6 | 5 | 2 | 488 | 23.1 | 36 | 0 |
| 22:05 | `ba083957-5d16-44d7-a385-8f981b7e9916` | v5 | 1 | 26 | 6 | 4 | 2 | 340 | 17.8 | 36 | 0 |
| 22:10 | `5e4a9c3e-062f-4f0e-95e9-1da488a8e551` | v5 | 1 | 32 | 9 | 4 | 2 | 135 | 13.7 | 34 | 0 |
| 22:15 | `ddab0129-d63f-41ba-9c1a-09f30692390d` | v5 | 4 | 10 | 1 | 2 | 2 | 130 | 5.2 | 32 | 0 |
| 22:20 | `f2bf67a7-ba0c-47bf-a195-6cb91ceb9039` | v5 | 1 | 37 | 13 | 3 | 2 | 157 | 19.3 | 34 | 0 |
| 22:25 | `6e7a639f-a7d1-4a13-842c-9fe6c8ebce76` | v5 | 4 | 9 | 2 | 1 | 2 | 512 | 16.2 | 35 | 0 |
| 22:30 | `c0d0259d-ce17-41e6-b24f-f8536323141a` | v5 | 4 | 16 | 4 | 2 | 2 | 786 | 12.9 | 33 | 0 |
| 22:35 | `46ed5047-0444-44c6-97ae-8b3be2b90f44` | v5 | 1 | 28 | 7 | 4 | 2 | 406 | 14.5 | 33 | 0 |
| 22:40 | `229b1a9d-baaa-4596-ab71-4892fb37f964` | v5 | 3 | 17 | 6 | 1 | 2 | 343 | 24.3 | 54 | 0 |
| 22:45 | `8aa6b0b2-8f5f-4195-a9ac-3cbc14b0eb1b` | v5 | 1 | 40 | 16 | 2 | 2 | 207 | 19.5 | 35 | 0 |
| 22:50 | `54027f41-b01a-44ae-ad42-7a5e7e9712a2` | v5 | 3 | 13 | 4 | 1 | 2 | 800 | 12.6 | 37 | 0 |
| 22:55 | `e05c8fc2-a2e9-40bc-abc9-0377029749ed` | v5 | 3 | 10 | 1 | 2 | 2 | 1014 | 1.6 | 32 | 0 |
| 23:00 | `34c379eb-25ba-43d3-b461-6ce4ef426998` | v5 | 4 | 7 | 1 | 1 | 2 | 820 | 5.9 | 38 | 0 |


### 2026-10-14 — H1.0.z cloak Ambush (`dev` only, tip-v4 candidate)

- **Why:** Expert locked Ambush v4 after the version-3 shield tip missed. Roll-up of the four `2026-10-14_v3_4feadae11754_*` matches: kill-gate **3/4** (version 2 was **1/4**), stars **1, 1, 4, 2 median 1.5** (bar was ≥ 3), faults **0**, wait **~71%**, grass **≤ 2.2%**. `7b9315ca` still had 3 lives and spent ticks 596–1200 waiting on open `[4, 17]`. `8f76e226` tick 121 fired while cloak was ready and the hull was at 1 hp. H1.0.x range-4 naked abort plus critical waits produced that miss. Jacky’s override drops shield. The platform axis is Ambusher (grass and cloak); `tank/baselines/ambusher.js` is the in-repo pattern. The live rules panel supplies the star ring, stationary pickups, arena symmetry, fire reveal, and the supply orbit. H1.1 stays parked.
- **What changed:** `tank/runscript.js` loadout is `cloak`. The kit still emits it on `o.first`. Shield pre-cast, `effects.shield`, and critical-shield center entry are gone. Decision order is survive, cloak, star, one shot, hide, supply, `wait(1)`.
  - Cloak when `skillCd === 0` before a star, when `dC ≤ 5`, when a rival within 6 has a clear shot in the open, or when a shell is incoming. No fire in that same decision.
  - Stars come from global `pickups`. With no pickup for 50 ticks, path to one free cell of the five (floored center plus axial ring 3). Stand still to collect. Naked paths do not enter `dC ≤ 4`.
  - Chebyshev-1 contact aborts a cloaked star only if that rival has line of sight. Opaque `b` / `m` / `s` still hides.
  - The shot is the lowest visible hp, angled when a brick sits on the cardinal ray. `hp ≤ 1` cloaks or breaks line of sight and does not star, center, or snipe.
  - After fire, move to mid-ring grass or behind cover. Grass does not hide a clear shot for 5 ticks.
  - Home is passable `g` at `dC` 3–7 (5–7 while naked). Eight waits, or 50 idle ticks with lives left, forces a den or a star.
  - Supply crates at `tick % 150 === 75` (ammo, then repair). Stand still on the crate.
  - Map dens and star cells are rebuilt from `o.map` each match. Passable tiles stay `.` and `g`. `BURST ≤ 4`. No `go` onto a rival or a bomb. Poker is untouched.
- **Data-driven results:** None for this cut. Not on `main`, not sent to agx.cool, not a ranked claim. Version 3 above is the evidence for the change, not a score for cloak. Tip-v4 targets, still unmeasured: early `died` ≤ 1/4, stars median ≥ 3, wait ≤ 45%, grass ≥ 15%, no idle span ≥ 50 ticks with lives left, place median ≤ 2, faults 0. Re-score when PA posts tip version 4 from this `dev` SHA.
- **Traces:** version-3 training, replay, job, and `2026-10-14_v3_4feadae11754_submission.json` on `main`. No new cloak export.

### 2026-10-14 — H1.0.x (`dev`, later shipped on `main` as version 3)

- **Why:** Expert call from 4 v2 traces. Kill-gate fired 1/4 on match `e5598719` seat 0: early center deaths while `skillCd` was high, naked at or near the center with rivals. Stars still worked under H1.0-shield. H1.1 (shield-dump fire) stays parked. These three gates were the shield response to that roll-up. The version-3 post then missed; see the H1.0.z entry.
- **What changed:** `tank/runscript.js` policy was H1.0.x on top of H1.0-shield. `LOADOUT='shield'`. Abort the star when naked and a rival is within 4, or a shell is on the route. `hp ≤ 1` will not take the star or walk a non-repair burst into the center. Pre-cast `useSkill()` before a burst into center radius 4.
- **Data-driven results:** Posted from `main` as agx.cool version **3**, `code_hash_short` `4feadae11754`. Four-match roll-up: kill-gate **3/4**, stars median **1.5**, faults **0**, wait **~71%**, grass **≤ 2.2%**. Not a passing tip.
- **Traces:** `traces/2026-10-14_v3_4feadae11754_*` on `main`.

### 2026-10-14 — H1.0-shield (`dev`, version 2 on `main`)

- **Why:** Short bursts plus a last-life abort, instead of camping the center. Shield casts were meant to line up with `hit_taken`.
- **What changed:** Shield loadout, `BURST ≤ 4`, star abort on last life under threat, passable `.` and `g`, `me.face` + `me.go`, `me.aimAt` then `me.fire()`.
- **Data-driven results:** Version 2 (`f8bbf892a704`): stars 4, 3, 4, 5 (median 4); kill-gate 1/4 on `e5598719`; faults 0.
- **Traces:** version-2 training files indexed on `main`.

### 2026-10-14 — v0 template bootstrap

- **Why:** Seed repo with official template runscript so `dev`/`main` workflow can start.
- **What changed:** Added `tank/runscript.js` from platform `example_code` (baselines under `tank/baselines/` for study).
- **Data-driven results:** Posted from `main` as agx.cool tank version 1.
- **Traces:** none
