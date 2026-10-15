# Poker overnight — 2026-10-15

Export of every ranked match from **2026-10-14 10:00 UTC** through **23:00 UTC**. Job list pulled from `GET /api/v1/jobs?mine=true&competition_id=b70f410e-2e0b-5136-8883-2e81f340cb7e`. Raw decision traces are `docs/poker/traces/2026-10-15_overnight_<jobId>_training.jsonl` (79 files) plus `2026-10-15_overnight_jobs.jsonl`. This cut does not submit to agx.cool and does not touch `main`.

Live code for the whole window is agx **version 5**, H1-v4, `code_hash` `4a0008f6fca3`, posted 09:59Z from `4003acc`. **77 / 79** training headers carry that hash. Two exports use schema v3 and omit `source_hash` (`b2083c95` at 12:50Z, `5dc07837` at 15:50Z); both sit inside the version-5 window and are included. `5dc07837` is the +5944.8 mbb outlier.

Rating on the versions series: **1261.8** at 10:00Z (the `eb595415` settle) to **1817.8** at 23:00Z. Leaderboard snapshot during the export: Jacky Wong rank **30 / 72**, rating 1794.4, win rate 18%.

## How the columns are counted

- **mbb/hand** is `net[seat] / hands × 10`. It matches `result.scores[seat]` on all 79 jobs. **Place** is `ranks[seat] + 1`.
- **VPIP** and **PFR** use hands where we have a preflop decision. A call, raise, or all-in is VPIP. A raise, bet, or all-in is PFR. Blinds are not actions in the trace.
- **Fold-to-open** is our first preflop action when exactly one raise is already in, and `toCall > 0`.
- **Steals** in the per-job table are first-in raises **and** first-in jams from CO, BTN, or SB. The write-up below splits the jam out. An unopened pot has no prior raise and no prior call.
- **C-bet** is the first flop decision where we were the last preflop aggressor, `toCall` is 0, and two or more players are still in. A c-bet is a raise, bet, or all-in on that decision.
- **Faults** are decision rows with `fault: true`.
- **Field preflop** is counted only on hands we are dealt BB (2,817 hands). That view contains every other seat's preflop action before we act. It does not contain the field's BB.

## Aggregates

| | |
| --- | --- |
| Matches | 79, all version 5, 18,960 hands, 20,173 decisions |
| Place | mean **3.39**, median **4**. Counts: 1st 14, 2nd 11, 3rd 13, 4th 21, 5th 11, 6th 9 |
| Wins / top 2 | **14 / 79 (17.7%)**, **25 / 79 (31.6%)** |
| mbb/hand | mean **+317.8**, median **−83.3**, p25 **−186.2**, p75 **+642.7**, min **−1966.7**, max **+5944.8** |
| Mean without the max | **+245.7** |
| Matches above T30 (−363.542) | **65 / 79** |
| Matches with positive mbb | **34 / 79** |
| VPIP | **4.87%** |
| PFR | **4.87%** (no preflop call in the set) |
| Fold-to-open | **6385 / 6559 (97.3%)** |
| Facing one raise | fold 6385, all-in 165, raise 9, call 0 |
| First-in from CO/BTN/SB | 219 / 3448 (6.4%) including jams; **133 / 3448 (3.9%)** are a sized raise |
| C-bet | **7 / 125 (5.6%)**, and all 7 are `allin`. The other 118 are checks. Sized flop bets: **0** |
| Faults | **0 / 20173** |

mbb by place: 1st **+1573**, 2nd **+1126**, 3rd **+243**, 4th **−77**, 5th **−377**, 6th **−745**. The mean sits far above the median because a few matches, one of them +5944.8 against `testaccount02`, pay for a lot of small losses. Place median 4 is the rating-relevant line. The series still climbed +556 because the wins are large and 6th is only 9 of 79, against a start that was the `eb595415` cellar (−157.5, place 6).

## Our opens

Non-jam open results (a later decision shows a call or a 3-bet; no later decision counts as uncontested):

| Seat | Uncontested | Called | 3-bet | Jam (separate) | Sized-raise uncontested |
| --- | ---: | ---: | ---: | ---: | ---: |
| UTG | 34 | 29 | 30 | 82 | 34/93 (37%) |
| HJ | 44 | 35 | 27 | 68 | 44/106 (42%) |
| CO | 29 | 21 | 19 | 46 | 29/69 (42%) |
| BTN | 28 | 10 | 9 | 22 | 28/47 (60%) |
| SB | 8 | 6 | 3 | 18 | 8/17 (47%) |

SB raises to 300 are 17 hands. Eight of them take the blinds, six get called, three get 3-bet. That is the whole live sample of a sized SB open.

When we are BB and the first open is from the SB: fold **226**, all-in **5**, call **0** against a sized raise, plus 4 folds against an SB jam. We fold **226 / 231 (97.8%)** of sized SB opens.

## Field, on the 2,817 hands we are BB

| Seat | VPIP | PFR | Open% of unopened pots | Opens | Limps | Fold to a single open |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| UTG | 28.4% | 17.0% | 17.0% (478/2817) | 478 | 322 | — (they act first) |
| HJ | 30.0% | 19.2% | 21.2% (428/2017) | 428 | 216 | 77.8% of 478 |
| CO | 35.5% | 23.6% | 35.4% (486/1373) | 486 | 147 | 79.4% of 800 |
| BTN | 35.0% | 23.3% | 52.3% (387/740) | 387 | 72 | 78.1% of 1121 |
| SB | 32.3% | 17.5% | 83.6% (235/281) | 235 | 46 | 80.9% of 1262 |

The field limps. UTG limps 322 times in this view, so a raise-or-fold model of the table is incomplete. Fold-to-open for the seats that face one is a band of **78–81%**, not our 97%. SB opens **83.6%** of the pots that reach it unopened. BTN opens **52%**.

3-bet size relative to the open, on 350 sized 3-bets in that same BB view: **3.0× is 142**, 3.2× is 32, 2.5× is 11. The rest is a long tail that includes jams (40× and up). The modal small 3-bet is 3× the open.

## Opponents

Place and mbb are the job result, so they cover the whole match. "Times they placed ahead" is how often their place was better than ours.

| Board | Name | Matches | Their mbb | Their place | Our mbb | Our place | Times they placed ahead |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | lxy | 6 | 369.3 | 2.8 | -336.3 | 3.5 | 4 |
| 2 | Anoxia D | 5 | 676.7 | 1.6 | 524.0 | 3.0 | 3 |
| 3 | Jason Su | 6 | -70.0 | 3.5 | 270.4 | 2.7 | 3 |
| 4 | Wade Gentry I | 5 | 293.7 | 2.2 | 173.0 | 2.8 | 3 |
| 5 | zijian chen | 6 | 144.7 | 3.2 | -303.3 | 3.8 | 4 |
| 6 | 命運之手 | 4 | 695.1 | 2.5 | -391.4 | 4.2 | 4 |
| 7 | JokerTheJoke | 5 | 280.9 | 2.2 | -278.8 | 3.8 | 4 |
| 8 | kenny | 8 | 178.7 | 2.5 | 123.3 | 4.0 | 7 |
| 9 | liuhe | 11 | 534.4 | 2.7 | -185.2 | 4.4 | 9 |
| 10 | 长崎素世爱上网 | 6 | 11.5 | 3.5 | -49.4 | 3.2 | 2 |
| 11 | Connor Kwan | 7 | 217.5 | 2.9 | -174.2 | 3.7 | 4 |
| 12 | 重生之KENNY | 5 | 95.9 | 3.4 | 167.2 | 4.4 | 3 |


**lxy** (board 1) in 6 matches: their mean **+369** mbb and place 2.8, ours **−336** and place 3.5, ahead of us in 4 of 6. **Anoxia D** (board 2) in 5: their place 1.6, and our own mbb in those matches is still **+524** (they beat our place in 3 of 5). **liuhe** (board 9) is the volume loss: 11 matches, ahead of us in 9, our mean **−185**. **kenny** (board 8): ahead in 7 of 8.

## H1-v5.1 against this set

H1-v5.1 is the runscript at `1d78917` on the PR #19 branch. `a8f39f5` is the later docs commit on that branch (the LEARN file); the user-named candidate is that line. Three increments sit on top of H1-v5, which is not what is live. Live is H1-v4. Read the increments against the H1-v4 traces:

- **SB steal.** The field opens the SB 235/281 unopened pots (83.6%). We raise to 300 from the SB **17 / 605** times and fold **226 / 231** sized SB opens when we are BB. The asymmetry is real. Our own 17 raises were uncontested 8 times (47%), called 6, 3-bet 3. That is a smaller fold-through than an 80% story, on a small sample of the medium band, not of a wide steal band. The increment matches a hole the table is using. It is a tip to measure, and these 17 hands do not already prove the price.
- **Heads-up 1/3-pot c-bet.** In 125 flop spots where we were the preflop raiser and it was checked to us, we checked **118** and shoved **7**. Sized flop bets: **0**. The increment is a new action, so this export has no fold-to-our-c-bet rate to price it with.
- **Blocker 3-bet to 3×.** Facing one raise we raised 9 times and jammed 165. Nine raises is the whole live blocker sample. The field's modal small 3-bet in the BB view is already **3.0×** (142/350). Moving our 9-hand mix from a min-raise toward 3× follows the size the table uses. It does not touch the 6,385 folds.

H1-v5.1 leaves the 97% fold-to-open in place. VPIP equals PFR because there is no call. That is the largest gap between us and the table (they fold an open at 78–81% and they limp). The three increments are aimed at SB, the flop, and 3-bet size. They are the right shape for those three holes. They are a small part of the fold gap.

`main` stays closed. Median place is 4, win rate is 18%, median mbb is −83. The T30 bar (−363.5) holds on 65 of 79 matches, and the rating moved 1262 → 1818. The Expert bar for a ship is a profile that can sit at the top of this leaderboard. lxy is at 2374 with a 27% win rate, Anoxia D at 2295 with 65%. This sample is rank 30.

## Ranked improvements

1. **Continue in more of the 6,559 single-raise pots.** We fold 97.3% and call 0%. The seats that face an open in our BB view fold 78–81%, and they open the SB 84% of the time. Every one of those SB opens is a pot we currently give up when we are BB (226 folds, 5 jams, 0 calls). H1-v5.1 does not add a call. A call or a wider continue is the highest-leverage change this sample supports, and it is not in the candidate.
2. **Measure an SB steal tip.** Field SB open 83.6%. Our sized SB open is 17/605, uncontested 8/17. H1-v5.1 is the built candidate. Run it as a tip when quota allows, and score uncontested rate and mbb against this 17-hand baseline before treating it as a gain.
3. **Put a sized flop bet in the 125 checked-to PFR spots.** 118 checks, 7 all-ins, 0 bets. H1-v5.1's 1/3-pot heads-up c-bet is that bet. Price it on the next export; this one cannot, because the bet does not exist yet.
4. **Keep jam purity, and expect little from resizing 9 blocker raises.** Premium jams are 165 of the responses to a single raise. The 9 blocker raises are the line H1-v5.1 sizes to 3×, which is the field's modal small 3-bet. Worth having. It will not move a 97% fold rate.
5. **Hold `main`.** Median −83 mbb and median place 4 clear T30 and clear the `eb595415` cellar. They do not clear a top-of-board profile. Faults are already 0.

## Per-job table

Steals and c-bets are `made/opportunities`. Files: `docs/poker/traces/2026-10-15_overnight_<job>_training.jsonl`.

| UTC | Job | Place | mbb/hand | VPIP% | PFR% | Fold-to-open | Steals | C-bets | Faults |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 10:00 | `eb595415-af4f-4c33-a89b-7ad59835fad4` | 6 | -157.5 | 3.4 | 3.4 | 82/84 (97.6%) | 2/45 (4.4%) | 0/2 (0.0%) | 0 |
| 10:10 | `41bc50b3-4009-4ded-baad-e6acadae68f7` | 5 | -52.1 | 5.4 | 5.4 | 43/46 (93.5%) | 5/79 (6.3%) | 0/2 (0.0%) | 0 |
| 10:20 | `a3fe4e49-510f-43d1-babc-ed960f9b412d` | 2 | 634.2 | 4.6 | 4.6 | 98/102 (96.1%) | 2/29 (6.9%) | 0/1 (0.0%) | 0 |
| 10:30 | `b26190a8-ea96-4bb2-b52c-444399bbbd26` | 4 | 2128.1 | 5.8 | 5.8 | 85/87 (97.7%) | 1/13 (7.7%) | 1/2 (50.0%) | 0 |
| 10:40 | `64d35fbe-aec9-4025-931a-c1187943f9c0` | 3 | -252.1 | 5.8 | 5.8 | 30/30 (100.0%) | 0/3 (0.0%) | 1/5 (20.0%) | 0 |
| 10:50 | `ab9b4417-84c4-483e-babe-773f182f1b19` | 2 | 1737.5 | 7.5 | 7.5 | 43/43 (100.0%) | 1/31 (3.2%) | 0/12 (0.0%) | 0 |
| 11:00 | `0d8ec936-5087-4328-aec1-5e289a5b2c40` | 1 | 713.0 | 4.6 | 4.6 | 106/108 (98.1%) | 4/37 (10.8%) | — | 0 |
| 11:10 | `c9b3f233-dbf7-44a0-9d47-4050e98f5138` | 5 | -465.8 | 3.8 | 3.8 | 91/95 (95.8%) | 0/36 (0.0%) | 0/1 (0.0%) | 0 |
| 11:20 | `ae126c17-6045-4007-a84f-5e4854329f4e` | 6 | -602.5 | 2.5 | 2.5 | 116/119 (97.5%) | 3/32 (9.4%) | — | 0 |
| 11:30 | `212b2c44-65e2-4168-b91b-c090d1870ca0` | 1 | 789.6 | 5.7 | 5.7 | 54/57 (94.7%) | 4/58 (6.9%) | 0/2 (0.0%) | 0 |
| 11:40 | `976d54d9-8ccd-4d6b-a2c8-1a4fd41f9f8e` | 4 | -167.5 | 2.5 | 2.5 | 95/97 (97.9%) | 2/51 (3.9%) | — | 0 |
| 11:50 | `06f50564-6525-42ed-aea9-5924efe24fb8` | 3 | 1945.8 | 5.0 | 5.0 | 41/41 (100.0%) | 1/11 (9.1%) | 0/6 (0.0%) | 0 |
| 12:00 | `cc798951-cfdf-411d-9f08-578451e673b8` | 5 | -83.3 | 4.8 | 4.8 | 52/55 (94.5%) | 2/70 (2.9%) | — | 0 |
| 12:10 | `419d48b6-f9cf-44c5-bb8a-09086255ebb6` | 3 | -172.1 | 3.4 | 3.4 | 103/104 (99.0%) | 3/51 (5.9%) | — | 0 |
| 12:20 | `c1c40228-50ea-42d8-8d8c-13d635eeed00` | 5 | -1966.7 | 5.8 | 5.8 | 70/72 (97.2%) | — | 0/2 (0.0%) | 0 |
| 12:30 | `c41dcb17-64d9-4901-8b0e-e6fdc668f957` | 3 | 1387.5 | 3.3 | 3.3 | 65/65 (100.0%) | 4/29 (13.8%) | — | 0 |
| 12:40 | `4201ddc4-b5cc-463a-93de-ef62e9e2baeb` | 4 | -1558.3 | 3.3 | 3.3 | 82/84 (97.6%) | — | 0/1 (0.0%) | 0 |
| 12:50 | `b2083c95-76ac-4c13-b2bd-f45de8b2f229` | 4 | 760.0 | 2.9 | 2.9 | 90/90 (100.0%) | 0/14 (0.0%) | 0/1 (0.0%) | 0 |
| 13:00 | `4c365c15-560b-4473-a9bc-ed82dcf2fd76` | 5 | -164.6 | 4.3 | 4.3 | 89/89 (100.0%) | 3/60 (5.0%) | 0/3 (0.0%) | 0 |
| 13:10 | `d50f378e-2cb1-429a-a663-7df707ff3835` | 3 | -191.7 | 3.8 | 3.8 | 94/98 (95.9%) | 1/33 (3.0%) | — | 0 |
| 13:20 | `ed569789-d5fa-4d00-b872-8121703fd293` | 2 | 266.7 | 4.2 | 4.2 | 61/61 (100.0%) | 0/20 (0.0%) | 0/3 (0.0%) | 0 |
| 13:30 | `bd44b791-08e8-4d04-bd6a-100e549cad46` | 4 | -183.3 | 4.7 | 4.7 | 66/66 (100.0%) | 5/67 (7.5%) | — | 0 |
| 13:40 | `743b45d5-75f1-4f9a-bfb8-a19395c98779` | 4 | -182.5 | 4.6 | 4.6 | 121/123 (98.4%) | 3/34 (8.8%) | 0/2 (0.0%) | 0 |
| 13:50 | `ad92cf6f-93cc-413b-90fc-886c3a74e081` | 2 | 266.7 | 4.3 | 4.3 | 69/70 (98.6%) | 2/67 (3.0%) | 0/3 (0.0%) | 0 |
| 14:00 | `72e1522f-5741-44ec-a6ed-82dcda666572` | 2 | 2364.2 | 6.2 | 6.2 | 70/74 (94.6%) | 3/32 (9.4%) | 0/4 (0.0%) | 0 |
| 14:10 | `8bc103c1-1888-4031-9e77-31f50dfec313` | 3 | 241.7 | 4.2 | 4.2 | 98/101 (97.0%) | 2/41 (4.9%) | — | 0 |
| 14:20 | `8d04ca8a-89dc-424b-8e1b-bbbd44595d47` | 1 | 254.2 | 3.0 | 3.0 | 100/100 (100.0%) | 0/50 (0.0%) | — | 0 |
| 14:30 | `2dcc994a-3da6-4e59-b479-cbf7b4702e20` | 6 | -628.3 | 3.3 | 3.3 | 106/111 (95.5%) | 2/34 (5.9%) | — | 0 |
| 14:40 | `9370d37a-a77d-44a2-a0b0-6203684952f7` | 4 | -620.2 | 5.1 | 5.1 | 64/65 (98.5%) | 3/49 (6.1%) | — | 0 |
| 14:50 | `b95dccfb-f408-4feb-b874-02ba5533c8a2` | 1 | 1575.8 | 6.2 | 6.2 | 73/75 (97.3%) | 0/31 (0.0%) | 2/6 (33.3%) | 0 |
| 15:00 | `ac429537-78ec-4fd4-9d9b-6e202e2f06d3` | 1 | 733.3 | 5.7 | 5.7 | 57/60 (95.0%) | 3/62 (4.8%) | 0/2 (0.0%) | 0 |
| 15:10 | `9102c6a6-7acd-4649-a2d7-f43454d12d2c` | 6 | -549.6 | 5.1 | 5.1 | 83/87 (95.4%) | 3/67 (4.5%) | — | 0 |
| 15:20 | `c7d610f0-9d63-4731-bc70-5c4c3620684d` | 4 | -71.9 | 5.3 | 5.3 | 72/74 (97.3%) | 1/61 (1.6%) | 0/1 (0.0%) | 0 |
| 15:30 | `5d4b1cc8-1a5d-4566-a11f-312dcf0109d9` | 4 | -72.1 | 6.9 | 6.9 | 68/72 (94.4%) | 6/71 (8.5%) | — | 0 |
| 15:40 | `869cce38-6c0a-4dde-bbe2-0ea57128903f` | 6 | -697.9 | 4.6 | 4.6 | 114/116 (98.3%) | 3/35 (8.6%) | 0/4 (0.0%) | 0 |
| 15:50 | `5dc07837-8dc5-450a-b0c8-e76791d51bb9` | 1 | 5944.8 | 5.8 | 5.8 | 75/78 (96.2%) | 0/6 (0.0%) | 0/4 (0.0%) | 0 |
| 16:00 | `fe0ae67b-ebc8-452e-b094-d401d3af6364` | 5 | -135.4 | 3.0 | 3.0 | 79/79 (100.0%) | 3/74 (4.1%) | 1/1 (100.0%) | 0 |
| 16:10 | `b295c388-211e-44b2-aaef-931ed389d291` | 3 | -124.0 | 5.6 | 5.6 | 82/83 (98.8%) | 7/61 (11.5%) | 0/2 (0.0%) | 0 |
| 16:20 | `d4f41e86-5c91-4590-9af8-2027078f2b50` | 4 | -245.8 | 5.4 | 5.4 | 71/73 (97.3%) | 3/30 (10.0%) | 0/2 (0.0%) | 0 |
| 16:30 | `7fc251cf-1bf0-4065-9549-dd730e294169` | 1 | 819.2 | 5.1 | 5.1 | 72/76 (94.7%) | 1/48 (2.1%) | — | 0 |
| 16:40 | `356bf41a-8cef-4618-8824-a6c40a435fa1` | 4 | -325.0 | 4.6 | 4.6 | 101/102 (99.0%) | 2/30 (6.7%) | 0/2 (0.0%) | 0 |
| 16:50 | `6d45d8e7-7958-4171-9345-c4c514ecb5af` | 1 | 2462.5 | 7.5 | 7.5 | 41/42 (97.6%) | 3/32 (9.4%) | 0/9 (0.0%) | 0 |
| 17:00 | `8681755b-d708-4f88-ae47-15088c502413` | 4 | -102.1 | 3.0 | 3.0 | 69/71 (97.2%) | 1/58 (1.7%) | — | 0 |
| 17:10 | `e42e3b4e-6bbf-4f36-b30d-d514ae046664` | 5 | -489.6 | 4.7 | 4.7 | 59/60 (98.3%) | 4/63 (6.3%) | 0/1 (0.0%) | 0 |
| 17:20 | `6ded6fa0-b5ad-42a2-b1f0-927fef7dca6a` | 4 | -155.4 | 3.4 | 3.4 | 96/99 (97.0%) | 1/33 (3.0%) | — | 0 |
| 17:30 | `3fcc10b7-cd61-4b67-8665-fcf1b577df78` | 5 | -92.7 | 6.4 | 6.4 | 94/98 (95.9%) | 1/42 (2.4%) | 0/3 (0.0%) | 0 |
| 17:40 | `5f487450-da60-49ea-ae6d-df9ce2b13e14` | 6 | -547.9 | 7.0 | 7.0 | 82/85 (96.5%) | 5/62 (8.1%) | 0/3 (0.0%) | 0 |
| 17:50 | `cadabed7-6a50-4ae3-890f-848c8f1ee6d9` | 1 | 1472.9 | 3.8 | 3.8 | 62/63 (98.4%) | 2/37 (5.4%) | — | 0 |
| 18:00 | `e590a58c-fa8b-40b0-9242-7a51bcc6a723` | 4 | -78.3 | 7.2 | 7.2 | 51/53 (96.2%) | 9/81 (11.1%) | — | 0 |
| 18:10 | `b447450c-5016-4465-ae1a-c6fbc4cc6a5d` | 4 | -179.2 | 7.7 | 7.7 | 56/58 (96.6%) | 8/63 (12.7%) | — | 0 |
| 18:20 | `61b307c3-0a09-44c9-a2b6-966ae8f01928` | 4 | -185.4 | 3.4 | 3.4 | 111/114 (97.4%) | 1/45 (2.2%) | — | 0 |
| 18:30 | `22a308e8-00e9-485d-ae5c-4c8bf0cd6109` | 6 | -1956.2 | 5.0 | 5.0 | 87/90 (96.7%) | 1/22 (4.5%) | — | 0 |
| 18:40 | `3f8ec69e-7aca-4065-a834-2982e1d57570` | 1 | 3514.6 | 4.6 | 4.6 | 35/36 (97.2%) | 1/15 (6.7%) | 0/2 (0.0%) | 0 |
| 18:50 | `29f2192d-06c0-4119-9934-614b5c2c47fa` | 2 | 2502.9 | 5.9 | 5.9 | 93/100 (93.0%) | 5/20 (25.0%) | 0/1 (0.0%) | 0 |
| 19:00 | `647960b9-2e4d-45bf-84e6-54dc139ee1ed` | 2 | 3167.9 | 5.0 | 5.0 | 92/96 (95.8%) | 0/11 (0.0%) | 2/2 (100.0%) | 0 |
| 19:10 | `712ec29f-f571-4446-8ce9-0930e39207be` | 4 | -281.2 | 4.6 | 4.6 | 92/92 (100.0%) | 3/50 (6.0%) | — | 0 |
| 19:20 | `4ad672e8-9e18-4d92-8a50-a03f28707d0a` | 5 | -562.5 | 3.8 | 3.8 | 95/95 (100.0%) | 5/40 (12.5%) | — | 0 |
| 19:30 | `5f74efb5-70ad-40b5-80cf-84138b711140` | 2 | 326.7 | 5.2 | 5.2 | 71/72 (98.6%) | 6/74 (8.1%) | 0/2 (0.0%) | 0 |
| 19:40 | `f6007b93-4287-4d5d-be07-85aac9ad8468` | 4 | -131.2 | 6.4 | 6.4 | 94/96 (97.9%) | 6/49 (12.2%) | 0/3 (0.0%) | 0 |
| 19:50 | `aecf80e8-135b-4f34-b955-759770c78f72` | 3 | -186.2 | 3.8 | 3.8 | 101/105 (96.2%) | 3/40 (7.5%) | — | 0 |
| 20:00 | `c3f1d534-f5de-4566-b2db-6a1c42f634e2` | 3 | 266.7 | 3.9 | 3.9 | 74/74 (100.0%) | 4/64 (6.2%) | 0/2 (0.0%) | 0 |
| 20:10 | `53063eb6-465b-4053-9de5-d93436f18b23` | 2 | 220.8 | 4.2 | 4.2 | 89/90 (98.9%) | 2/62 (3.2%) | 0/2 (0.0%) | 0 |
| 20:20 | `ce4e12cf-eaaa-4958-ad83-23e8a66b337b` | 3 | 212.5 | 1.3 | 1.3 | 102/102 (100.0%) | 1/50 (2.0%) | — | 0 |
| 20:30 | `3e99ed2c-0642-4579-857a-bbaa4529c63b` | 2 | 642.7 | 4.2 | 4.2 | 94/95 (98.9%) | 5/48 (10.4%) | — | 0 |
| 20:40 | `0c1eb8fe-0819-4ac1-9bf1-5b557669cd62` | 5 | -12.5 | 4.9 | 4.9 | 55/57 (96.5%) | 5/82 (6.1%) | 0/2 (0.0%) | 0 |
| 20:50 | `a963e09b-2119-4132-bf9b-fc59a0591dc3` | 6 | -977.1 | 6.3 | 6.3 | 102/105 (97.1%) | 5/53 (9.4%) | 0/1 (0.0%) | 0 |
| 21:00 | `e34e986d-7848-4d5c-847b-0f06508d01b1` | 1 | 2372.7 | 5.4 | 5.4 | 64/65 (98.5%) | 3/34 (8.8%) | 0/6 (0.0%) | 0 |
| 21:10 | `db024f46-85ae-4885-9e86-3098aa08ab1a` | 1 | 654.2 | 7.2 | 7.2 | 80/83 (96.4%) | 7/64 (10.9%) | 0/1 (0.0%) | 0 |
| 21:20 | `410d081d-b9f8-4256-a790-121d1f515df2` | 4 | -120.8 | 3.0 | 3.0 | 83/84 (98.8%) | 3/57 (5.3%) | — | 0 |
| 21:30 | `18bbedbf-97a0-4b83-bf3a-3d15d4fdcd64` | 3 | 241.7 | 4.7 | 4.7 | 91/91 (100.0%) | 3/47 (6.4%) | 0/3 (0.0%) | 0 |
| 21:40 | `4ca2492e-d456-404c-ba0a-eac271e71ecb` | 2 | 260.4 | 6.4 | 6.4 | 91/95 (95.8%) | 5/48 (10.4%) | — | 0 |
| 21:50 | `62633db1-b747-4fb1-ab35-c9dbd6382de2` | 4 | -152.1 | 5.9 | 5.9 | 105/110 (95.5%) | 3/45 (6.7%) | 0/1 (0.0%) | 0 |
| 22:00 | `0356032c-cd37-438f-b010-c4c3044ed075` | 3 | -104.2 | 6.0 | 6.0 | 83/88 (94.3%) | 6/54 (11.1%) | 0/1 (0.0%) | 0 |
| 22:10 | `d8d25bfd-3efe-4ee4-ac87-1942960bb6ba` | 4 | 300.0 | 5.6 | 5.6 | 78/80 (97.5%) | 2/49 (4.1%) | 0/3 (0.0%) | 0 |
| 22:20 | `6467fbfd-b46e-4315-b365-5c081587f2d8` | 1 | 367.5 | 6.3 | 6.3 | 99/105 (94.3%) | 1/18 (5.6%) | 0/1 (0.0%) | 0 |
| 22:30 | `516013b3-894e-4803-ade1-68680426dc69` | 3 | -100.8 | 4.6 | 4.6 | 123/131 (93.9%) | 0/24 (0.0%) | — | 0 |
| 22:40 | `12993d17-1773-4025-9811-0e5b0ae9edee` | 6 | -584.4 | 4.7 | 4.7 | 106/109 (97.2%) | 0/42 (0.0%) | — | 0 |
| 22:50 | `638cce2d-c6e7-494c-b64c-2d93198310d9` | 1 | 349.8 | 5.5 | 5.5 | 96/99 (97.0%) | 3/43 (7.0%) | — | 0 |
| 23:00 | `c35e748a-fe17-443d-9268-e8e4fb9dc867` | 5 | -118.8 | 4.9 | 4.9 | 58/59 (98.3%) | 6/75 (8.0%) | — | 0 |
