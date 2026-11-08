# Multiplayer Texas Hold'em — report

Per-competition shipping + evidence log. **Do not** mix the other game into this file.

### 2026-11-09 04:47 HKT — read-only health (no tip)

- **Why:** This cycle watches MAIN v10 and the known-bad TEST tip. It does not train, merge, or post poker. Autonomy for a new poker tip stays gated until an initial v11 is live on MAIN.
- **What changed:** Nothing. `poker/runscript.js` was not edited. Draft PR #125 was not merged.
- **Data-driven results:** Live MAIN poker is still version **10**, `code_hash` `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc` (`GET /me/competitions` `x-request-id` `a579e82fd4f34de58ba8e9f48878ae37` at `2026-11-08T20:47:19Z`; version source `x-request-id` `ee7066131b3241c89e10341ea93452f5`). Rank **223**, rating **1283.11**, games 3,675. The closing leaderboard (`x-request-id` `9f9fd74b13d245c0ac1668458000a5fd`, 261 entries) has fifth `Isidore Chan` at 2405.54. The own row (`x-request-id` `4e8ff2e1db884eee9870fb6acf0731db`) is rank 223, rating 1283.11, the same cell as `/me`. The gap to fifth is 1122.43. Forty-nine rated succeeded jobs from `2026-11-08T12:40:02Z` through `2026-11-08T20:40:07Z` all carry that same source hash and version id `89f7b5cd-ba58-4dba-bb46-ac89de26d070`. Mean **+729.042** mbb/hand (median 479.1875, the midpoint of 474.542 and 483.833, min −2189.375, max +7106.292, 17 negative). Decision faults **0**. VPIP **24.5%** (2,809/11,459), PFR **24.3%** (2,779/11,459). Premium first-action folds (QQ+/AK) **0/301**. No schema-v3 export was excluded. The prior tail `145b0631` matches its stored sha256. The trailing 4 hours through `72c76727` is 24 jobs from `a8590428`, mean **+606.057** mbb/hand, median 205.7295, premium folds **0/161**, VPIP **24.5%** (1,375/5,623), PFR **24.2%** (1,361/5,623), faults 0. `c3b854db` is 6.056 seconds before that window. TEST poker is still version **3**, `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e`, rank 234, rating 1163.62, games 3,407. Newest succeeded TEST job `7e842507-e44e-46d4-8114-edba82de9fe2` (`2026-11-08T20:40:01Z`) returned fold 225 and check 4, place 5, and folded AA, KK, QQ, and AK on 7/7 first actions (AK three times, AA twice).
- **Traces:** `traces/2026-11-09_04hkt_readonly.json`.

### 2026-11-08 20:36 HKT — read-only health (no tip)

- **Why:** This cycle watches MAIN v10 and the known-bad TEST tip. It does not train, merge, or post poker. Autonomy for a new poker tip stays gated until an initial v11 is live on MAIN.
- **What changed:** Nothing. `poker/runscript.js` was not edited. Draft PR #125 was not merged.
- **Data-driven results:** Live MAIN poker is still version **10**, `code_hash` `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc` (`GET /me/competitions` `x-request-id` `9ac190df5e93426a9d388526d5d70c6e` at `2026-11-08T12:36:59Z`; version source `x-request-id` `584f5e825a354a508f8ca804b8ad62c6`). Rank **224**, rating **1282.19**, games 3,626. The closing leaderboard (`x-request-id` `de6a52cd7ace46338febb660b03b552f`, 261 entries) has fifth `bot` at 2393.14. The own row (`x-request-id` `8556267466f84feeadd16b6add0c7867`) is rank 224, rating 1282.19, the same cell as `/me`. The gap to fifth is 1110.95. Twenty-seven rated succeeded jobs from `2026-11-08T08:10:01Z` through `2026-11-08T12:30:02Z` all carry that same source hash and version id `89f7b5cd-ba58-4dba-bb46-ac89de26d070`. Mean **+1197.284** mbb/hand (median 473.042, the 14th of 27, min −3012.708, max +9065.125, 9 negative). Decision faults **0**. VPIP **24.3%** (1,536/6,331), PFR **23.8%** (1,509/6,331). Premium first-action folds (QQ+/AK) **0/158**. No schema-v3 export was excluded. The prior tail `12448f74` matches its stored sha256. The trailing 4 hours through `145b0631` is 24 jobs from `a632f80b`, mean **+1264.769** mbb/hand, median 530.375, premium folds **0/148**, VPIP **24.3%** (1,371/5,633), PFR **23.9%** (1,344/5,633), faults 0. `530d5951` is 0.637 seconds before that window. TEST poker is still version **3**, `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e`, rank 231, rating 1207.68, games 3,354. Newest succeeded TEST job `27482412-82ee-4404-b14a-5e6bd8411f7e` (`2026-11-08T12:00:01Z`) returned fold 229 and check 24, and folded QQ+/AK on 8/9 first actions (AK four times, QQ three times, KK once). The ninth premium was AK checked from the big blind.
- **Traces:** `traces/2026-11-08_20hkt_readonly.json`.

### 2026-11-08 16:12 HKT — read-only health (no tip)

- **Why:** This cycle watches MAIN v10 and the known-bad TEST tip. It does not train, merge, or post poker. Autonomy for a new poker tip stays gated until an initial v11 is live on MAIN.
- **What changed:** Nothing. `poker/runscript.js` was not edited. Draft PR #125 was not merged.
- **Data-driven results:** Live MAIN poker is still version **10**, `code_hash` `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc` (`GET /me/competitions` `x-request-id` `daa4e7c0d3d742a2862e4a56753ab015` at `2026-11-08T08:12:09Z`; version source `x-request-id` `f32e904aba934c5b8ae1864ca0fef0f0`). Rank **227**, rating **1247.68**, games 3,599. The closing leaderboard (`x-request-id` `e5e0be6545e640279f456c86c4f73d25`, 260 entries) has fifth `k1ngsleyyu` at 2380.12. The own row on the following page (`x-request-id` `873f83f90cd34b6dbdd9e68d66f8939e`) is rank 227, rating 1247.68, the same cell as `/me`. The gap to fifth is 1132.44. Twenty rated succeeded jobs from `2026-11-08T04:40:01Z` through `2026-11-08T07:50:01Z` all carry that same source hash and version id `89f7b5cd-ba58-4dba-bb46-ac89de26d070`. Mean **+53.160** mbb/hand (median −101.6875, the midpoint of −128.625 and −74.75, min −2526.208, max +2546.375, 12 negative). Decision faults **0**. VPIP **24.7%** (1,152/4,667), PFR **24.1%** (1,125/4,667). Premium first-action folds (QQ+/AK) **0/128**. Job `b6bcd1c5` (`2026-11-08T04:30:01Z`, place 1, +15073.792 mbb/hand) came back as schema v3 with `source_hash` null and is outside those 20. Its export body has faults 0 and premium folds 0/5. One later job, `12448f74` (place 2, +747.917), hashes as v10, faults 0, premium folds 0/4. The trailing 4 hours through `12448f74` is 23 hash-verified jobs, mean **+233.116** mbb/hand, median −28.333, premium folds **0/141**, VPIP **25.0%** (1,343/5,364), PFR **24.5%** (1,315/5,364), faults 0. TEST poker is still version **3**, `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e`, rank 231, rating 1169.87, games 3,330. Newest succeeded TEST job `4d0335e6-4ffe-4f3e-86f5-0a506017d95e` (`2026-11-08T07:50:01Z`) returned fold 228 and check 5, and folded AA, KK, QQ, and AK on 6/6 first actions (AK three times).
- **Traces:** `traces/2026-11-08_16hkt_readonly.json`.

### 2026-11-08 12:22 HKT — read-only health (no tip)

- **Why:** This cycle watches MAIN v10 and the known-bad TEST tip. It does not train, merge, or post poker. Autonomy for a new poker tip stays gated until an initial v11 is live on MAIN.
- **What changed:** Nothing. `poker/runscript.js` was not edited. Draft PR #125 was not merged.
- **Data-driven results:** Live MAIN poker is still version **10**, `code_hash` `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc` (`GET /me/competitions` `x-request-id` `f1da6889fa354f6ea21fcc24d62f69dd` at `2026-11-08T04:22:48Z`; version source `x-request-id` `383d6a0693e040479694735603adc056`). Rank **222**, rating **1279.30**, games 3,576. The closing leaderboard a few seconds later (`x-request-id` `435471aa7b214ccfa85fb684b6ead61d`, 258 entries) has fifth `Isidore Chan` at 2368.15 and an own row of rank 222, rating 1288.51. The gap to fifth is 1088.85 from the `/me` rating and 1079.64 from that board row. Twenty-three rated succeeded jobs from `2026-11-08T00:20:01Z` through `2026-11-08T04:00:01Z` all carry that same source hash and version id `89f7b5cd-ba58-4dba-bb46-ac89de26d070`. Mean **+339.431** mbb/hand (median +504.167, min −3051.167, max +4759.958, 9 negative). Decision faults **0**. VPIP **24.2%** (1,305/5,385), PFR **23.8%** (1,279/5,385). Premium first-action folds (QQ+/AK) **0/119**. Two later jobs, `d8252ee5` (place 1, +678.625) and `9e6f44cc` (place 1, +2871.917), hash the same way, faults 0, premium folds 0/4 and 0/5. The trailing 4 hours through `9e6f44cc` is 25 jobs, mean **+454.298** mbb/hand, median +589.708, premium folds **0/128**, VPIP **24.4%** (1,428/5,842), PFR **24.0%** (1,402/5,842), faults 0. No schema-v3 export was excluded. TEST poker is still version **3**, `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e`, rank 237, rating 1119.57, games 3,308. Newest succeeded TEST job `e256e907-a1f8-4efa-828b-df53d7a3f627` (`2026-11-08T04:10:01Z`) returned fold 211 and check 8, and folded AA, AK, and QQ on 5/5 first actions (AA twice, AK twice, QQ once).
- **Traces:** `traces/2026-11-08_12hkt_readonly.json`.

### 2026-11-08 08:18 HKT — read-only health (no tip)

- **Why:** This cycle watches MAIN v10 and the known-bad TEST tip. It does not train, merge, or post poker. Autonomy for a new poker tip stays gated until an initial v11 is live on MAIN.
- **What changed:** Nothing. `poker/runscript.js` was not edited. Draft PR #125 was not merged.
- **Data-driven results:** Live MAIN poker is still version **10**, `code_hash` `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc` (`GET /me/competitions` `x-request-id` `96db1338a0b24ad990cceaefecc432be` at `2026-11-08T00:18:37Z`; version source `x-request-id` `8005f2cfe67042e98572d25e49068af7`). Rank **223** / 258, rating **1289.36**, games 3,552. Fifth on the closing leaderboard was `gogogo` at 2406.69 (`x-request-id` `9f8757b1301b4d6f98ea66377ca619da`). Sixty-seven rated succeeded jobs from `2026-11-07T12:40:01Z` through `2026-11-08T00:10:01Z` all carry that same source hash and version id `89f7b5cd-ba58-4dba-bb46-ac89de26d070`. Mean **+1210.216** mbb/hand (median +787.5, min −2935.083, max +8410.667, 27 negative). Decision faults **0**. VPIP **24.7%** (3,890/15,733), PFR **24.3%** (3,822/15,733). Premium first-action folds (QQ+/AK) **0/425**. The trailing 4 hours, 24 jobs from `2026-11-07T20:10:01Z`, mean **+1529.535** mbb/hand, median +966.25, premium folds **0/158**, VPIP **24.6%** (1,377/5,591), PFR **24.2%** (1,353/5,591), faults 0. One export (`2190705f`, +3432.5 mbb, place 3) came back as schema v3 with `source_hash` null and is outside those 67. One platform-failed job (`3703bbf5`) has no score. TEST poker is still version **3**, `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e`, rank 234, rating 1155.51, games 3,284. Newest succeeded TEST job `e3d667e3-ae16-4e9d-a6d1-97408b8323f6` (`2026-11-08T00:10:01Z`) returned fold 228 and check 2, and folded AA, QQ, and AK on 5/5 first actions (AA twice, AK twice, QQ once).
- **Traces:** `traces/2026-11-08_08hkt_readonly.json`.

### 2026-11-07 20:31 HKT — read-only health (no tip)

- **Why:** This cycle watches MAIN v10 and the known-bad TEST tip. It does not train, merge, or post poker. Autonomy for a new poker tip stays gated until an initial v11 is live on MAIN.
- **What changed:** Nothing. `poker/runscript.js` was not edited. Draft PR #125 was not merged.
- **Data-driven results:** Live MAIN poker is still version **10**, `code_hash` `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc` (`GET /me/competitions` `x-request-id` `39831fa0cdbc4fdd9e79f30d6babdc5c` at `2026-11-07T12:31:32Z`; version source `x-request-id` `db52f81cd8424dbd9235aefd74d07fe5`). Rank **226** / 258, rating **1250.57**, games 3,484. Fifth on the closing leaderboard was `廣州市第十六中學` at 2390.23 (`x-request-id` `a050eb12102a4b1183ca121a327147d5`). Twenty-five rated succeeded jobs from `2026-11-07T08:30:01Z` through `2026-11-07T12:30:01Z` all carry that same source hash and version id `89f7b5cd-ba58-4dba-bb46-ac89de26d070`. Mean **+799.813** mbb/hand (median −260.542, min −3463.792, max +13250.5, 14 negative). The mean sits above the median because one job is +13250.5 and the last job, `cd780ad3`, is −3463.792. Decision faults **0**. VPIP **25.4%** (1,485/5,851), PFR **25.0%** (1,464/5,851). Premium first-action folds (QQ+/AK) **0/142**. The trailing 4 hours is the same 25 jobs. No schema-v3 export was excluded. TEST poker is still version **3**, `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e`, rank 235, rating 1134.42. Newest succeeded TEST job `102f75ae-6d29-4ff4-80e5-64a322c0fa49` (`2026-11-07T12:30:01Z`) returned fold 232 and check 4, and folded QQ/KK/AK on 6/6 first actions.
- **Traces:** `traces/2026-11-07_20hkt_readonly.json`.

### 2026-11-07 16:24 HKT — read-only health (no tip)

- **Why:** This cycle watches MAIN v10 and the known-bad TEST tip. It does not train, merge, or post poker. Autonomy for a new poker tip stays gated until an initial v11 is live on MAIN.
- **What changed:** Nothing. `poker/runscript.js` was not edited.
- **Data-driven results:** Live MAIN poker is still version **10**, `code_hash` `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc` (`GET /me/competitions` `x-request-id` `a2eac2f4e6264d67b2134e4b3bda6b65` at `2026-11-07T08:23:50Z`; version source `x-request-id` `85e52837a8f94ae1ad934de0e65dd37e`). Rank **227** / 257, rating **1247.44**, games 3,459. Fifth on the closing leaderboard was `ha2333ley` at 2402.57 (`x-request-id` `538c3d1922484c6f93d558ae52fb5bf0`). Twenty-one rated succeeded jobs from `2026-11-07T04:50:01Z` through `2026-11-07T08:20:01Z` all carry that same source hash and version id `89f7b5cd-ba58-4dba-bb46-ac89de26d070`. Mean **+507.556** mbb/hand (median +230.667, min −2930.125, max +6121.542, 9 negative). Decision faults **0**. VPIP **24.1%** (1,186/4,925), PFR **23.8%** (1,172/4,925). Premium first-action folds (QQ+/AK) **0/105**. The trailing 4 hours, 23 jobs from `2026-11-07T04:30:01Z`, mean **+400.757** mbb/hand, premium folds **0/115**, faults 0. One export (`2bf35a93`, +4630.667 mbb) came back as schema v3 with `source_hash` null and is excluded from those 21. TEST poker is still version **3**, `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e`, rank 235, rating 1115.38. Newest succeeded TEST job `37f6fd5b-11cb-4622-834f-03c0d888bc17` (`2026-11-07T08:00:01Z`) returned fold 229 and check 8, and folded QQ/KK/AK on 4/4 first actions.
- **Traces:** `traces/2026-11-07_16hkt_readonly.json`.

### 2026-11-07 12:40 HKT — read-only health (no tip)

- **Why:** This cycle watches MAIN v10 and the known-bad TEST tip. It does not train, merge, or post poker. Autonomy for a new poker tip stays gated until an initial v11 is live on MAIN.
- **What changed:** Nothing. `poker/runscript.js` was not edited.
- **Data-driven results:** Live MAIN poker is still version **10**, `code_hash` `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc` (`GET /me/competitions` `x-request-id` `69e41eb98670458abe2cda48e01a7afa` at `2026-11-07T04:40:29Z`; version source `x-request-id` `d4ce85db3d81429da99065ff66971b52`). Rank **222** / 257, rating **1273.30**, games 3,436. Fifth on the following leaderboard page was `gogogo` at 2388.27. Ninety-five rated succeeded jobs from `2026-11-06T12:40:01Z` through `2026-11-07T04:40:01Z` all carry that same source hash and version id `89f7b5cd-ba58-4dba-bb46-ac89de26d070`. Mean **+750.509** mbb/hand (median +270.167, min −3798.792, max +9456.042, 39 negative). Decision faults **0**. VPIP **25.0%** (5,575/22,283), PFR **24.7%** (5,499/22,283). Premium first-action folds (QQ+/AK) **0/573**. The trailing 4 hours, 25 jobs from `2026-11-07T00:40:01Z`, mean **+367.470** mbb/hand, premium folds **0/155**, faults 0. Two large exports (`a355b14f`, `5ae089d3`) came back as schema v3 with `source_hash` null and are excluded from those 95. TEST poker is still version **3**, `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e`, rank 236, rating 1107.95. Newest succeeded TEST job `d8f5dd78-555e-4623-9100-c8beb8cdcd59` (`2026-11-07T04:30:01Z`) returned fold 211 and check 54, and folded AK on 2/2 first actions.
- **Traces:** `traces/2026-11-07_12hkt_readonly.json`.

### 2026-11-06 20:32 HKT — read-only health (no tip)

- **Why:** The 20:03 HKT cycle watches MAIN v10 and the known-bad TEST tip. It does not train, merge, or post poker.
- **What changed:** Nothing. `poker/runscript.js` was not edited.
- **Data-driven results:** Live MAIN poker is still version **10**, `code_hash` `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc` (`GET /me/competitions` `x-request-id` `27909031e3e64d3ebfbf1dc13a0cd8db` at `2026-11-06T12:32:16Z`). Rank **219** / 254, rating **1249.77**, games 3,340. Fifth on that board is `ha2333ley` at 2426.77. Twenty-five rated succeeded jobs from `2026-11-06T08:30:01Z` through `2026-11-06T12:30:01Z` all carry that same source hash. Mean **+1244.58** mbb/hand (median +681.875, min −3944, max +11508.542, 8 negative). Decision faults **0**. VPIP **23.5%**, PFR **23.0%**. Premium first-action folds (QQ+/AK) **0/137**. TEST poker is still version **3**, `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e`, rank 227, rating 1199.14. Newest TEST job `e34fb0c6-b063-42df-b122-9bd2455a6a00` (`2026-11-06T12:30:01Z`) returned fold 236 and check 36, and folded QQ+/AK on 3/3 first actions, including pocket aces.
- **Traces:** `traces/2026-11-06_20hkt_readonly.json`.

### 2026-10-18 — layout only, not a tip

- **Why:** Version folders on `main`, match dumps off `main`.
- **What changed:** Paradigm source moved into version folders. Tip runscript bytes were not edited and were not posted.
- **Data-driven results:** None. This commit is not a submission.
- **Traces:** Removed from `main`. Data belongs on the revision train branch.

## How to use

For every change that affects this competition (especially each `main` push that posts to agx.cool), append an entry covering:

1. **Why** — goal / hypothesis / bug
2. **What changed** — runscript / config / process
3. **Data-driven results** — leaderboard, mbb or score, match outcomes
4. **Traces** — links or paths under `docs/poker/traces/` (`training.jsonl`, replay ids)

## Trace history index

| Date | Job / match ids | Files | Used for |
| --- | --- | --- | --- |
| 2026-11-09 04:47 HKT | MAIN v10 49 jobs `12:40Z`–`20:40Z`; TEST sample `7e842507-e44e-46d4-8114-edba82de9fe2` | `traces/2026-11-09_04hkt_readonly.json` | Read-only. MAIN premium folds 0/301 in the 49 and 0/161 across the trailing 24, faults 0. TEST still fold/check, premium folds 7/7. No tip. v11 is not live. |
| 2026-11-08 20:36 HKT | MAIN v10 27 jobs `08:10Z`–`12:30Z`; TEST sample `27482412-82ee-4404-b14a-5e6bd8411f7e` | `traces/2026-11-08_20hkt_readonly.json` | Read-only. MAIN premium folds 0/158 in the 27 and 0/148 across the trailing 24, faults 0. TEST still fold/check, premium folds 8/9. No tip. v11 is not live. |
| 2026-11-08 16:12 HKT | MAIN v10 20 jobs `04:40Z`–`07:50Z`; schema-v3 `b6bcd1c5`; after the snapshot `12448f74`; TEST sample `4d0335e6-4ffe-4f3e-86f5-0a506017d95e` | `traces/2026-11-08_16hkt_readonly.json` | Read-only. MAIN premium folds 0/128 in the 20 and 0/141 across the trailing 23, faults 0. TEST still fold/check, premium folds 6/6. No tip. v11 is not live. |
| 2026-11-08 12:22 HKT | MAIN v10 23 jobs `00:20Z`–`04:00Z`; after the freeze `d8252ee5`, `9e6f44cc`; TEST sample `e256e907-a1f8-4efa-828b-df53d7a3f627` | `traces/2026-11-08_12hkt_readonly.json` | Read-only. MAIN premium folds 0/119 in the 23 and 0/128 across the trailing 25, faults 0. TEST still fold/check, premium folds 5/5. No tip. v11 is not live. |
| 2026-11-08 08:18 HKT | MAIN v10 67 jobs `12:40Z`–`00:10Z`; schema-v3 `2190705f`; TEST sample `e3d667e3-ae16-4e9d-a6d1-97408b8323f6` | `traces/2026-11-08_08hkt_readonly.json` | Read-only. MAIN premium folds 0/425, faults 0. TEST still fold/check, premium folds 5/5. No tip. v11 is not live. |
| 2026-11-07 20:31 HKT | MAIN v10 25 jobs `08:30Z`–`12:30Z`, including `cd780ad3`; TEST sample `102f75ae-6d29-4ff4-80e5-64a322c0fa49` | `traces/2026-11-07_20hkt_readonly.json` | Read-only. MAIN premium folds 0/142, faults 0. TEST still fold/check, premium folds 6/6. No tip. v11 is not live. |
| 2026-11-07 16:24 HKT | MAIN v10 21 jobs `04:50Z`–`08:20Z`; redacted `2bf35a93`; TEST sample `37f6fd5b-11cb-4622-834f-03c0d888bc17` | `traces/2026-11-07_16hkt_readonly.json` | Read-only. MAIN premium folds 0/105, faults 0. TEST still fold/check, premium folds 4/4. No tip. |
| 2026-11-07 12:40 HKT | MAIN v10 95 jobs `12:40Z`–`04:40Z`; TEST sample `d8f5dd78-555e-4623-9100-c8beb8cdcd59` | `traces/2026-11-07_12hkt_readonly.json` | Read-only. MAIN premium folds 0/573, faults 0. TEST still fold/check. No tip. |
| 2026-11-06 20:32 HKT | MAIN v10 25 jobs `08:30Z`–`12:30Z`; TEST sample `e34fb0c6-b063-42df-b122-9bd2455a6a00` | `traces/2026-11-06_20hkt_readonly.json` | Read-only. MAIN premium folds 0/137, faults 0. TEST still fold/check. No tip. |
| 2026-11-02 | MAIN v10 soft-watch n=1021 FLIP KEEP→ROLLBACK; code_hash 9fb1d1cdee0b6443 | `SOFTWATCH_MAINv10_net3_h505000_mbb96.md`; `traces/softwatch_n1021_summary.json`; `traces/softwatch_n1021_latest.json` | Expert ROLLBACK (mean 839.52 mbb; premium folds 1/6096 FAIL; fat_dom false). Docs only. Tip stays LIVE until Jacky tip-go / override. |
| 2026-10-29 | MAIN v10 soft-watch n=435; code_hash 9fb1d1cdee0b6443 | `SOFTWATCH_MAINv10_net3_h505000_mbb96.md`; `traces/softwatch_n435_summary.json` | Expert KEEP (+806.843 mbb; fat-tail not dominating). No tip/merge. |
| 2026-10-26 | MAIN tip v10 `net3_h505000_mbb+96` land; `code_hash` `9fb1d1cdee0b6443` | `poker/runscript.js` byte copy of `train/poker-v10` `poker/v10/export/net3_h505000_mbb+96.js` | Jacky OVERRIDE despite Expert (d) soft HOLD. Skip TEST once. Not #106 +92. Tank not tipped. |
| 2026-10-21 | PR #98 land train/poker-v10 @ b19d0e32… | RESMOKE_PR98_rnn_constant_fold.md; DESIGN_v10_rnn_constant_fold.md; INTENT_v10_rnn_constant_fold.md | Expert re-smoke PASS GRU H=128 + constant-fold. HARD-BLOCK PASS. No tip. MAIN v9 held. |
| 2026-10-20 | PR #91 land tip train/poker-v10 @ 5cc38749… | RESMOKE_PR91_foldbot_retrain_cuts.md | Expert re-smoke PASS Terms A/B/C. Jacky cleared to train. No tip. MAIN v9 held. |
| 2026-10-20 | Jacky RTX 4080 full train ~19.2M table-hands (target 20M); league-ppo @ `06c2c989…` | `DIG_v10_foldbot_collapse_19m.md` | v10 foldbot collapse @~19.2M. No tip. MAIN v9 held. |
| 2026-10-19 | Job `ce35b1b7-3c3f-45c4-a576-e8c7a6d47b7c` hand 111; TEST tip v3 `799ebfe6…` | `CORR_SOFTWATCH_TESTv3_799ebfe6_qqfold.md` | Retracts “NORMAL / looking good” from `SOFTWATCH_TESTv3_799ebfe6_fold.md` + deep note EV-only framing. Jacky catch: BB QQ fold vs open to 220. Mask: No — AD confirmed tip mask does not coerce fold. KEEP TEST tip v3 (`799ebfe6…`) as broken probe only; HOLD MAIN v9; full ~20M retrain required. No tip/runscript. |
| 2026-10-19 | TEST v3 jobs `44b5a9a1-1e09-4a8f-a658-52c0a5af29cb`, `926f497e-7fbb-473f-8245-db459e0b3573`, `3a52fb81-c1d4-4b60-a0be-69b0abc94024`; `code_hash` `799ebfe6…` | `SOFTWATCH_TESTv3_799ebfe6_deep.md`; cites PR #81 `data/poker/version_3_799ebfe66d31_consolidated.json` | Deep soft-watch: KEEP TEST / HOLD MAIN v9 / ~20M retrain required. Mean −216.7 mbb vs MAIN −52.7. Legal, VPIP/PFR, size PASS; EV FAIL for MAIN tip. No tip/runscript. |
| 2026-10-19 | same 3 TEST v3 jobs; named `44b5a9a1-1e09-4a8f-a658-52c0a5af29cb` | `SOFTWATCH_TESTv3_799ebfe6_fold.md` | Fold dig NORMAL (not foldbot). VPIP 19.58% / PFR 16.25%. No tip/runscript. |
| 2026-10-19 | PR #79 tip SHA `b86af91b`; live job `44b5a9a1-1e09-4a8f-a658-52c0a5af29cb` | `RESMOKE_TEST_v10_midabort_799ebfe6.md` | Expert re-smoke PASS-with-soft of mid-abort tip `799ebfe6…`. MAIN `c85b255a…` unchanged. No tip/runscript. |
| 2026-10-17 | admission `83ddafa8-dfde-5726-92b1-ce1962659a4e` (MAIN v9 tip, agx version 9; no version-9 match yet) | `poker/runscript.js` on `main` `4157cfe2f8ec2edb1e82e48f2f147f0bb106590b` | live tip of continuous net1_h4330000; sha256 match; HTTP 202 then 201 |
| 2026-10-17 | MAIN v9 land / tip-prep (no agx job; TEST skipped per Jacky) | `poker/runscript.js` byte copy of [PR #58](https://github.com/jacky-wong9273/agx-cool/pull/58) export `net1_h4330000_cont.js` | continuous net1_h4330000; greedy +49.3245 mbb @ 4,330,000; sha256 `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36`; AD tip-artifact PASS |
| 2026-10-14 | `52c90d1c-1d1d-40bf-ba87-2db7c2467a8f` (H1-v2 v3, own seat 4) | [2026-10-14_52c90d1c-1d1d-40bf-ba87-2db7c2467a8f_training.jsonl](traces/2026-10-14_52c90d1c-1d1d-40bf-ba87-2db7c2467a8f_training.jsonl) | v3 medium-open / blocker mix + mbb vs T30 |
| 2026-10-14 | `359a1699-68c3-47d1-98b2-fc09264a6351` (H1-v2 v3, own seat 2) | [2026-10-14_359a1699-68c3-47d1-98b2-fc09264a6351_training.jsonl](traces/2026-10-14_359a1699-68c3-47d1-98b2-fc09264a6351_training.jsonl) | v3 medium-open / blocker mix + mbb vs T30 |
| 2026-10-14 | `bfa5d3c7-b664-4ca8-bbce-323d64131f85` (H1-v2 v3, own seat 1) | [2026-10-14_bfa5d3c7-b664-4ca8-bbce-323d64131f85_training.jsonl](traces/2026-10-14_bfa5d3c7-b664-4ca8-bbce-323d64131f85_training.jsonl) | v3 medium-open / blocker mix + mbb vs T30 |
| 2026-10-14 | `bbbcf543-8bab-4213-93d2-679e30149ace` (H1-v2 gate, own seat 1) | [2026-10-14_bbbcf543-8bab-4213-93d2-679e30149ace_training.jsonl](traces/2026-10-14_bbbcf543-8bab-4213-93d2-679e30149ace_training.jsonl) | H1-v2 legal faults + mbb vs T30 |
| 2026-10-14 | `22b9d6d5-69a6-4f9a-b683-28a7928e5660` (version 2, own seat 2) | [2026-10-14_22b9d6d5-69a6-4f9a-b683-28a7928e5660_training.jsonl](traces/2026-10-14_22b9d6d5-69a6-4f9a-b683-28a7928e5660_training.jsonl) | T30 legal-fault rate + mbb |

Raw exports live in `traces/` (jsonl / json). Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-11-02 — MAIN v10 soft-watch FLIP KEEP→ROLLBACK (n=1021)

- **Why:** Expert soft-watch of LIVE MAIN tip v10 `net3_h505000_mbb+96` (`code_hash` `9fb1d1cdee0b6443…`) flipped KEEP → ROLLBACK after premium-fold FAIL. Docs land only.
- **What changed:** Docs only. Updated `docs/poker/SOFTWATCH_MAINv10_net3_h505000_mbb96.md` (deepen history kept in the file). Added `docs/poker/traces/softwatch_n1021_summary.json` and `docs/poker/traces/softwatch_n1021_latest.json`. Prior `docs/poker/traces/softwatch_n435_summary.json` kept. `poker/runscript.js` / tank / tip untouched. **Tip stays LIVE until Jacky tip-go / override.**
- **Data-driven results:** n 604 → **1021** (+417); mean 833.425 → **839.52** mbb/hand; last25 **1496.03**. faults=0; VPIP/PFR **24.7%/24.3%**; premium folds **1/6096 FAIL** → recommend **ROLLBACK**. `fat_dom` false; core abs10k<15 mean **+139.524** (n=564); fat-tail WARN huge10/job≈16.3 war2/job≈28.7. Last tracked `5450a727` @ 10:10Z; skipped unfinished `1d9a3f6c` @ 10:30Z. Tip identity: platform version **10**, label `net3_h505000_mbb+96`, `code_hash` `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`. Checked 2026-11-02 ~19:10 HKT (`2026-11-02T11:10:58Z`).
- **Traces:** `docs/poker/traces/softwatch_n1021_summary.json`; `docs/poker/traces/softwatch_n1021_latest.json`; narrative `docs/poker/SOFTWATCH_MAINv10_net3_h505000_mbb96.md`. Prior n=435 summary retained.

### 2026-10-29 — MAIN v10 soft-watch KEEP (n=435)

- **Why:** Expert soft-watch after Jacky OVERRIDE MAIN tip v10 `net3_h505000_mbb+96` (`code_hash` `9fb1d1cdee0b6443…`). Gate (d) fat-tail WARN remained; need live mbb before quieting soft-watch.
- **What changed:** Docs only. Landed `docs/poker/SOFTWATCH_MAINv10_net3_h505000_mbb96.md` + `docs/poker/traces/softwatch_n435_summary.json`. `poker/runscript.js` / tank / tip untouched.
- **Data-driven results:** n=435 jobs; mean **+806.843** mbb/hand; faults=0; VPIP/PFR 24.8%/24.4%; premium folds 0/2640; fat-tail WARN but not dominating (`fat_dom` false); core abs10k<15 mean **+124.548** (n=253). Recommend **KEEP**. Tip identity: `net3_h505000_mbb+96`, `code_hash` `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, platform version **10**, land #107 @ `042dbe82`. Checked 2026-10-29 16:39 HKT.
- **Traces:** `docs/poker/traces/softwatch_n435_summary.json`; narrative `docs/poker/SOFTWATCH_MAINv10_net3_h505000_mbb96.md`.

### 2026-10-26 — MAIN tip v10 net3_h505000_mbb+96 land

- **Why:** Jacky OVERRIDE to tip MAIN poker v10 `net3_h505000_mbb+96` despite Expert (d) soft HOLD. Skip TEST this once. Do not tip #106 +92. Do not tip tank.
- **What changed:** `poker/runscript.js` is a byte-identical copy of `poker/v10/export/net3_h505000_mbb+96.js` from `train/poker-v10` `b8fc33d7b14f70258af258b340f869e512aecae2` (same blob as `cursor/v10-main-tip-net3-h505000-caa1` @ `e7c66f0c38a94bebb944dda25b59658cf603a192`). `sha256sum` `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc` (`code_hash` `9fb1d1cdee0b6443`, first 16 hex). Size 1184992 bytes / 1157 KiB. `tank/` is untouched. The export file was not edited. #106 +92 was not copied.
- **Data-driven results:** `sha256sum poker/runscript.js` on this land is `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc` (`code_hash` `9fb1d1cdee0b6443`, first 16 hex). Offline label +96 mbb at hand 505000 (net3). MAIN post used `AGX_COOL_API_KEY` from `agx_cool_api_key` only. The test key was not used. Tank was not posted. Notes `MAIN tip v10 net3_h505000_mbb+96 code_hash 9fb1d1cdee0b6443 Jacky OVERRIDE skip TEST`. POST **202** `admission_checking` (`request_id` `c8759a6f-2b67-5591-b7c4-f80c01071563`, `x-request-id` `24415d6fe5d04150b571830464c6ad6b`, `source_sha256` `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, `status_url` `/api/v1/competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/submission-check?source_sha256=9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`). GET status **200** `passed` (`x-request-id` `da874ad0e53f4c9aa956f8bca1605d35`). Confirm POST **201** at `2026-10-26T08:08:42.275352+00:00`, version **10**, platform `code_hash` `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`, `code_hash_short` `9fb1d1cdee0b`, entry `active`, `effective` `next_round`, `auto_match` true, confirm `x-request-id` `cb29d219c5d84c85b5e0523132a2f0ef`. Admission id is that same `request_id`. `GET /me/competitions` poker `current_version` number **10**, `code_hash_short` `9fb1d1cdee0b`, `created_at` `2026-10-26T08:08:42.275352+00:00` (`x-request-id` `db780a0f3b4a4bc88c2b102377340d16`). `GET .../versions/10` notes match; version `source` sha256 equals the file (`x-request-id` `b18f79349ffa41269419aea45763cd64`). The completed 08:00 round `806ce7bb-2250-45c2-aaee-f382e2a2928b` still assigned version **9** (`c85b255a1ced`). Next round starts `2026-10-26T08:10:00+00:00`. Tank `current_version` stayed **7**. No version-10 match score yet.
- **Traces:** none. Offline +96 label only. No version-10 agx job yet.

### 2026-10-21 — Expert re-smoke PASS PR #98 RNN + constant-fold

- **Why:** Local GAE still made fold safest after the PR #91 heat cuts. Revised paradigm: single-layer GRU trunk, heat dropped as the primary anti-war tool, constant-neg fold in GAE. `docs/poker/DESIGN_v10_rnn_constant_fold.md`, `docs/poker/INTENT_v10_rnn_constant_fold.md`, `docs/poker/RESMOKE_PR98_rnn_constant_fold.md`.
- **What:** GRU H=128 + GELU; heat off; constant-neg fold GAE (R1=−0.02, R2=−0.20, R3=+0.01); raw chip GAE; tip JS runs the RNN. HARD-BLOCK + Expert re-smoke PASS. `train/poker-v10` @ `b19d0e324776ec91e1bd217dfce08ae593d5020b` (PR #98). Jacky cleared to train.
- **Tip:** No tip. MAIN v9 held. `poker/runscript.js` untouched. No tip / no runscript / no `data/` change.

### 2026-10-20 — Expert re-smoke PASS PR #91 foldbot retrain cuts

- **Why:** Expert re-smoke of PR #91 foldbot retrain cuts after PA land on live tip `train/poker-v10`. `docs/poker/RESMOKE_PR91_foldbot_retrain_cuts.md`.
- **What:** Terms A/B/C PASS (fold_dist_abort, heat_fold_bias anneal, explore floors + ent-bonus OFF). Live tip `train/poker-v10` @ `5cc38749828abb2037c399c4ff64e36cb2b260e9`. Jacky cleared to train.
- **Tip:** No tip. MAIN v9 held. `poker/runscript.js` untouched. No tip / no runscript / no `data/` change.

### 2026-10-20 — DIG v10 foldbot collapse @~19.2M

- **Why:** Jacky RTX 4080 full train (~19.2288M table-hands) collapsed from a healthy early dist to a late foldbot. `docs/poker/DIG_v10_foldbot_collapse_19m.md`.
- **What:** Late dist ≈0.94–0.98 fold, raise/allin ≈0. Ranked causes: entropy/eps/T anneal lock-in, non-annealing heat bias, anti-war clamp plus fold/jam escalators. best3 stuck early +5; latest is not tippable.
- **Tip:** No tip. MAIN v9 held. Do not tip latest @19.2M. Do not promote mid-abort `799ebfe6` to MAIN. No tip / no runscript / no `data/` change.

### 2026-10-19 — CORR TEST tip v3 `799ebfe6…` QQ fold (retract softwatch confidence)

- **Why:** This correction **retracts** “NORMAL / looking good” confidence from `SOFTWATCH_TESTv3_799ebfe6_fold.md` + deep note EV-only framing. `docs/poker/CORR_SOFTWATCH_TESTv3_799ebfe6_qqfold.md`.
- **What:** Jacky catch job `ce35b1b7-3c3f-45c4-a576-e8c7a6d47b7c` hand **111**: BB **QQ** fold vs open to **220**. Mask coerces fold: **No — AD confirmed tip mask does not coerce fold.** Mid-abort TRAINING policy remains primary.
- **Tip:** KEEP TEST tip v3 (`799ebfe6…`) as broken probe only; HOLD MAIN v9; full ~20M retrain required. No tip / no runscript / no `data/` change.

### 2026-10-19 — TEST tip v3 `799ebfe6…` soft-watch + mid-abort re-smoke

- **Why:** Expert notes for TEST tip v3 mid-abort `799ebfe6…` (PR #79 / tip SHA `b86af91b`). `docs/poker/RESMOKE_TEST_v10_midabort_799ebfe6.md`, `docs/poker/SOFTWATCH_TESTv3_799ebfe6_fold.md`, `docs/poker/SOFTWATCH_TESTv3_799ebfe6_deep.md`.
- **What:** Re-smoke **PASS-with-soft**; fold dig **NORMAL**; deep soft-watch **KEEP TEST / HOLD MAIN v9 / ~20M retrain required**; mean mbb **−216.7** vs MAIN **−52.7**; consolidate PR **#81**.
- **Tip:** KEEP TEST tip · HOLD MAIN v9. No tip / no runscript / no `data/` change.

### 2026-10-17 — MAIN v9 continuous net1_h4330000 tip

- **Why:** Jacky GO to tip the landed v9 runscript on the MAIN account and skip TEST. [PR #59](https://github.com/jacky-wong9273/agx-cool/pull/59) squash `4157cfe2f8ec2edb1e82e48f2f147f0bb106590b` already recorded AD tip-artifact PASS and land no-drift PASS. The bytes are the [PR #58](https://github.com/jacky-wong9273/agx-cool/pull/58) export: continuous net1_h4330000, greedy **+49.3245 mbb** @ **4,330,000** hands. Tank stays. The test key was not used.
- **What changed:** Nothing in the runscript. `poker/runscript.js` and `tank/` were not edited. This entry is the MAIN post of the bytes already on that `main` commit.
- **Data-driven results:** Before POST, `sha256sum poker/runscript.js` on `main` `4157cfe2f8ec2edb1e82e48f2f147f0bb106590b` was `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36` (`code_hash` `c85b255a1ced1048`, first 16 hex). `./scripts/submit.sh poker` with `AGX_COOL_API_KEY` taken from `agx_cool_api_key`. Notes `ship 4157cfe: poker`. POST **202** `admission_checking` (`request_id` `83ddafa8-dfde-5726-92b1-ce1962659a4e`, `source_sha256` `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36`, `status_url` `/api/v1/competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/submission-check?source_sha256=c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36`). The script does not print POST `x-request-id` and does not poll. GET status **200** `passed` (`x-request-id` `92af02103fda453b93503b290dd579ae`; the prior poll was still `checking`, `x-request-id` `2c577c9e48c9469fbcb72826b801970c`). Confirm POST through the same script **201** at `2026-10-17T02:15:06.394388+00:00`, version **9**, platform `code_hash` `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36`, `code_hash_short` `c85b255a1ced`, entry `active`, `effective` `next_round`, `auto_match` true. Admission id is that same `request_id`. `GET /me/competitions` poker `current_version` number **9**, `code_hash_short` `c85b255a1ced`, `created_at` `2026-10-17T02:15:06.394388+00:00` (`x-request-id` `3f4121f759f0424f8ce44c60e8133686`). `GET .../versions/9` notes `ship 4157cfe: poker`; version `source` sha256 equals the file (`x-request-id` `582d8f27fef54d2ca0ba6c10e21074b0`). The completed 02:10 round `35920163-727f-4f9b-940e-aec4a2a8f2f9` still assigned version **8** (`98f0bbd2c6d1`). Next round starts `2026-10-17T02:20:00+00:00`. Tank `current_version` stayed **7**. No version-9 match score yet.
- **Traces:** none

### 2026-10-17 — MAIN v9 continuous net1_h4330000 land (tip-prep)

- **Why:** Jacky GO to land the v9 MAIN tip runscript and skip TEST. The artifact is continuous net1 at 4,330,000 hands, exported in [PR #58](https://github.com/jacky-wong9273/agx-cool/pull/58), after AD tip-artifact PASS.
- **What changed:** `poker/runscript.js` is a byte-identical copy of `poker/v9nn/export/net1_h4330000_cont.js` from PR #58. Checkpoint `poker/v9nn/runs/full_4080_20m/snapshots/net1_h4330000_mbb+49.pt`. Architecture continuous-v1 (4-way class + size μ/logσ), greedy. `tank/` is untouched. The export file was not edited. Nothing was posted to agx.cool.
- **Data-driven results:** Greedy **+49.3245 mbb** @ **4,330,000** hands. sha256 `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36` (`code_hash` `c85b255a1ced1048`, first 16 hex). AD tip-artifact **PASS**: illegal actions 0; continuous-v1; all-in when `canRaise` is false is allowed. Export `--check`: 718 views, size-map mismatches 0, action mismatches 0, illegal 0. This entry is the git land (tip-prep). LIVE waits until the tip agent confirms a post.
- **Traces:** none. Offline greedy score only. No agx job.

### 2026-10-14 — H1-v2 version 3 follow-up traces

- **Why:** Next learn cut needs more scored version-3 matches after gate job `bbbcf543-8bab-4213-93d2-679e30149ace`. Interest only, not implemented: medium-open / blocker mix rates, legal faults, mbb versus T30 **−363.542**.
- **What changed:** Nothing in strategy. `poker/runscript.js` and `tank/` are untouched. Three new own-seat `training.jsonl` files from succeeded `mine=true` jobs whose metadata `source_hash` is `f11ce8d102c512d43f44e526f69050cabf27e346823507e2cbed12dba58e5525` and `version_id` is `7fcc4166-acfc-49a3-a902-e85986b5200e` (same hash as the live version 3 gate trace). `GET /me/competitions` still shows poker `current_version` number `3`, `code_hash_short` `f11ce8d102c5` (`x-request-id` `fbff2361b16f4371bf2b015545ac33f4`).
- **Data-driven results:** Each match is 240 hands, bb 100. mbb/hand is platform `scores[seat]`. Legal faults are `fault: true` decision rows (platform `faults[seat]` is also 0). Returned action counts. Unopened = preflop with no prior bet/raise/allin. Open = unopened `raise`; jam = unopened `allin`. Medium band = 77–JJ, AQ, AJs+, KQs. Blocker = off-chart ace, or KQ/KJ/KT/QJ outside that band. Every returned `allin` was applied as `raise` with `fault: false` (10/10); those rows stay in the allin column.

| Job | Finished (UTC) | Seat | Legal faults | mbb/hand | Δ vs T30 | Rank | fold/check/raise/allin | Unopened open / jam | Medium open | Blocker voluntary |
| --- | --- | --- | --- | ---: | ---: | ---: | --- | --- | --- | --- |
| `52c90d1c-1d1d-40bf-ba87-2db7c2467a8f` | 09:00:39 | 4 | 0/230 | −88.292 | +275.250 | 3/6 | 218/5/3/4 | 3/153 · 3/153 | 3/3 to 300 | 0/16 |
| `359a1699-68c3-47d1-98b2-fc09264a6351` | 09:10:32 | 2 | 0/241 | +364.583 | +728.125 | 1/6 | 209/16/13/3 | 13/169 · 2/169 | 13/13 to 300 | 0/27 |
| `bfa5d3c7-b664-4ca8-bbce-323d64131f85` | 09:20:42 | 1 | 0/244 | −200.000 | +163.542 | 5/6 | 233/2/6/3 | 6/120 · 0/120 | 6/6 to 300 | 0/14 |
| pooled | — | — | 0/715 | +25.431 | +388.973 | — | 660/23/22/10 | 22/442 · 5/442 | 22/22 to 300 | 0/57 |

Hand-weighted pooled mbb is net +1831 over 720 hands. Calls and bets: 0. Facing a raise, medium 20/20 fold and blocker 38/38 fold; premium jam 5/5 unopened and 5/5 facing. Postflop decisions 22, all check or fold (0 allin). Blocker mix rate is 0 on these three traces. All three beat T30’s −363.542; two are still negative in absolute mbb.
- **Traces:** `docs/poker/traces/2026-10-14_52c90d1c-1d1d-40bf-ba87-2db7c2467a8f_training.jsonl`, `docs/poker/traces/2026-10-14_359a1699-68c3-47d1-98b2-fc09264a6351_training.jsonl`, `docs/poker/traces/2026-10-14_bfa5d3c7-b664-4ca8-bbce-323d64131f85_training.jsonl`

### 2026-10-14 — H1-v2 premium jam → main

- **Why:** `docs/poker/LEARN_T30.md` on match `22b9d6d5-69a6-4f9a-b683-28a7928e5660`: T30 shoved ~19% and scored **−363.542 mbb/hand** (legal faults 0). Gate match `bbbcf543-8bab-4213-93d2-679e30149ace` cleared the ship bar: legal **0/252**, **+258.333 mbb/hand** vs T30 −363.542, **Δ +621.875**. Poker Game Expert and AGX Cool PA green-lit this `main` land. No H1-v3.
- **What changed:** `poker/runscript.js` is the H1-v2 `act(view)` from `dev` `239956b683eebf6fa3d23656862de0ec5458041b`. Premium jam QQ+/AK. Medium band (77–JJ, AQ, AJs+, KQs) opens `to=clamp(300)` and does not jam. Facing a raise: jam or call premium, else fold. Postflop all-in only trips+ or short SPR with top pair+; otherwise check, fold, or call. `tank/runscript.js` and `docs/tank/` are unchanged. Learn note and the gate trace are on this branch: `docs/poker/LEARN_T30.md`, `docs/poker/traces/2026-10-14_bbbcf543-8bab-4213-93d2-679e30149ace_training.jsonl` (from `dev` `8651d69`).
- **Data-driven results:** Gate job `bbbcf543-8bab-4213-93d2-679e30149ace` succeeded 2026-10-14T08:50:34Z, seat 1, 240 hands. Trace legal faults **0/252**. **+258.333 mbb/hand** (net +6200). Rank 2/6. Delta vs T30 **+621.875** mbb/hand. Returned actions on that trace: fold 222, check 18, raise 8, allin 4. Source sha256 `f11ce8d102c512d43f44e526f69050cabf27e346823507e2cbed12dba58e5525`. After this landed on `main` `7df5f09`, poker submit POST returned **HTTP 409** (`x-request-id` `620efc7e459f463992e394e5b5e4313c`): code already uploaded, versions immutable. Live tip stays version **3**, `code_hash_short` `f11ce8d102c5`, `created_at` `2026-10-14T08:43:26.359707+00:00` (`GET /me/competitions` `x-request-id` `a20abf5185bb49f690173a68a3f5969a`; version detail `81eef5aaf870473aa84fee13aea9eff6`). Version 3 `source` sha256 equals the shipped file. Admission `request_id` `e5961160-277c-55db-900a-5038b3753e1b` is from that earlier post; the 409 did not create a new one. Version 3 notes still say the feedback tip. Tank was not posted.
- **Traces:** `docs/poker/traces/2026-10-14_bbbcf543-8bab-4213-93d2-679e30149ace_training.jsonl`

### 2026-10-14 — T30 first complete match (legal faults + mbb)

- **Why:** Confirm the live tip independently, then score the first version-2 match. This pass scores legal faults and mbb only.
- **What changed:** Nothing in strategy. `poker/runscript.js` untouched. H1 TAG stays on `dev`.
- **Data-driven results:** Tip **yes**. Latest poker version is `2`, and it is T30. `GET /me/competitions` `current_version` number `2`, `code_hash_short` `e963c3bb47f8`, `created_at` `2026-10-14T08:24:08.969956+00:00` (`x-request-id` `40ea3dfef9a4440eb1485208de8cbf2e`, rechecked `36bcba83ebb4473a9ba4c36f4c351fa4`). `GET /me/competitions/{id}/versions` and `/versions/2` return the same version (`x-request-id` `96c1a20f96c34e458f0168e902be50d5`, version detail `73a4fcbe004d4df68f79261d6cbd1725`); notes `ship 0a768a5: poker`. Full `code_hash` `e963c3bb47f82adb8648b33ea97525a0f3bf4d4e08de324b7c3493038d5fe4e7` equals sha256 of `poker/runscript.js` on main tip `9459242f81d51fc9e6a49ff340299cd93a36c307` (same bytes at `23e4a71ce4b3c50243f163160753fb516a0d0336` and `0a768a5a66a2e4b94d1061970e73712d838488cd`). These GET bodies have no separate `entry` / `effective` fields. Active entry is `current_version` 2. It was not on the 08:20 round (that round stayed version 1); the next round `b920f98f-6f70-4a71-8178-95d128c1399e` (08:30:00Z–08:40:00Z) assigned version 2. Admission `request_id` `a25a08d1-dc90-5c17-b7cc-92c5fa5447c5` is from the prior ship log; `GET /competitions/{id}/submissions/{request_id}` is HTTP 404 on this pass.
- **Match:** Job `22b9d6d5-69a6-4f9a-b683-28a7928e5660` succeeded (`created_at` `2026-10-14T08:30:00.601500+00:00`, `finished_at` `2026-10-14T08:30:50.596313+00:00`). Own seat 2. Training metadata `version_id` `c6b93856-3be4-46d3-b1df-4c3987544976`, `source_hash` matches version 2 (`x-request-id` `c8cbd3ec3b5d460a843cbf2f190eaf57`). Legal faults `0` / `241` decision rows (`0%`). Outcome net for seat 2 is `-8725` over `240` hands at bb `100` → **-363.542 mbb/hand** (platform `scores[2]` `-363.542`). Rank index `2` (3rd of 6). Rating after this job `942.13` (games `4`). Jobs `mine=true` limit 30: `succeeded` 4, no other statuses (`x-request-id` `58a8538d437c4b829fbb5a6818c36797`). The other three succeeded jobs are version 1 (`source_hash` `21ab37b62bed…`) and are not in this T30 score.
- **Traces:** `docs/poker/traces/2026-10-14_22b9d6d5-69a6-4f9a-b683-28a7928e5660_training.jsonl` (own seat 2)

### 2026-10-14 — T30 blindfold 30% split → main (landed)

- **Why:** Jacky override — try trivial winprob split live on agx.cool before H1; future H1 builds on probabilistic all-in by strength/street.
- **What changed:** `poker/runscript.js` on `main` (`23e4a71ce4b3c50243f163160753fb516a0d0336`). Proxy winprob `p` (O(1), no Monte-Carlo): preflop = p4Preflop-style score/20; postflop = p4Strength-style made+draw. `p <= 0.30` → fold or check only (never call/bet/raise/allin); `p > 0.30` → `{type:'allin'}` if `allin` is legal, else safeLegal. Locks: always `{type}`; emit `allin` (not `all_in`); empty `legal` → check/fold/call/allin else `{type:'check'}`; no cross-rotation memory.
- **Data-driven results:** Landed on `main` in `23e4a71ce4b3c50243f163160753fb516a0d0336` (docs `0a768a5a66a2e4b94d1061970e73712d838488cd`). POST 202 `admission_checking` (`request_id` `a25a08d1-dc90-5c17-b7cc-92c5fa5447c5`, `source_sha256` `e963c3bb47f82adb8648b33ea97525a0f3bf4d4e08de324b7c3493038d5fe4e7`); status `passed`; confirm POST 201 at 2026-10-14T08:24:08Z, version `2`, `code_hash_short` `e963c3bb47f8`, entry `active`, `effective` `next_round`. First complete-match score is in the entry above.
- **Traces:** none on this entry (trace is on the first-match entry)

### 2026-10-14 — H1 deterministic TAG shell on `dev`

- **Why:** First Jacky green-light experiment — Probabilistic TAG path; ship preflop chart first, get clamp/legal feedback before mix freqs.
- **What changed:** `poker/runscript.js` on `dev` at `00c5991` (tight/wide charts, premium 3bet, postflop passive). Label: **deterministic TAG shell**. Connectors one-liner: `rLo>=2` (`84f2a33`). Left on `dev` only; not copied onto this `main` ship.
- **Data-driven results:** Pending — await `dev` match / JSONL. Kill thresholds: legal failures >0 on happy path; clamp rate >5% on raise acts → fix sizing before strategy claims.
- **Traces:** none yet (`docs/poker/traces/`)

### 2026-10-14 — blindfold all-in TEST (not H1)

- **Why:** Probe deterministic opponents with a legal always-shove before any H1 ship.
- **What changed:** `poker/runscript.js` returns `{type:'allin'}` when `legal` contains `allin`; otherwise `safeLegal` uses `clampTo` / `canRaise` for a max bet or raise, and calls only if already committed or pot odds are trivial, else folds.
- **Data-driven results:** version 1 created. POST 202 `admission_checking` at 2026-10-14T07:55:14Z (`request_id` `fb46e3e7-ee8b-50ea-a44d-5ef5a08f0211`, `source_sha256` `21ab37b62bedc9f087dc65cc49379d7ad6c7658d3f78dc83aa7feb6767ae29c0`); status `passed`; confirm POST 201 at 2026-10-14T07:55:27Z, version `1`, `code_hash_short` `21ab37b62bed`, entry `active`, `effective` `next_round`. Match results not in yet.
- **Traces:** none yet

### 2026-10-14 — v0 template bootstrap

- **Why:** Seed repo with official template runscript so `dev`/`main` workflow can start.
- **What changed:** Added `poker/runscript.js` from platform `example_code` (baselines under `poker/baselines/` for study).
- **Data-driven results:** None yet — not posted to agx.cool.
- **Traces:** none
