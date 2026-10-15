# Multiplayer Texas Hold'em — report

Per-competition shipping + evidence log. **Do not** mix the other game into this file.

## How to use

For every change that affects this competition (especially each `main` push that posts to agx.cool), append an entry covering:

1. **Why** — goal / hypothesis / bug
2. **What changed** — runscript / config / process
3. **Data-driven results** — leaderboard, mbb or score, match outcomes
4. **Traces** — links or paths under `docs/poker/traces/` (`training.jsonl`, replay ids)

## Trace history index

| Date | Job / match ids | Files | Used for |
| --- | --- | --- | --- |
| 2026-10-15 | 8 jobs, H1-v7 v7 `72dbc29446d3`, 02:00–03:10Z | `traces/2026-10-15_h1v7_*_training.jsonl`, `traces/2026-10-15_h1v7_72dbc29446d3_submission.json` | H1-v7 feedback tip vs the H1-v6 gates |
| 2026-10-15 | 8 jobs, H1-v6 v6 `3ae5c6f3b970`, 00:10–01:20Z | `traces/2026-10-15_h1v6_*_training.jsonl` (PR #29) | H1-v6 gate miss; H1-v7 learn `LEARN_H1v6_3ae5c6f3b970.md` |
| 2026-10-15 | 79 jobs, H1-v4 v5 `4a0008f6fca3`, 10:00–23:00Z | `traces/2026-10-15_overnight_*_training.jsonl`, `traces/2026-10-15_overnight_jobs.jsonl` | Overnight H1-v4 sample; H1-v5.1 read. Full table in `OVERNIGHT_2026-10-15.md` |
| 2026-10-14 | `eb595415-af4f-4c33-a89b-7ad59835fad4` (H1-v4 v5, own seat 0) | `traces/2026-10-14_eb595415-af4f-4c33-a89b-7ad59835fad4_training.jsonl`, `traces/2026-10-14_eb595415-af4f-4c33-a89b-7ad59835fad4_replay.json` | H1-v4 feedback tip vs T30 and H1-v3; H1-v5 learn `LEARN_H1v4_eb595415.md` |
| 2026-10-14 | `191812ca-e626-4dbc-bc34-4a3b3d5bb53f` (H1-v3 v4, own seat 4) | `traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_training.jsonl`, `traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_replay.json` | H1-v3 feedback tip vs T30 |
| 2026-10-14 | `52c90d1c`, `359a1699`, `bfa5d3c7` | not exported in this commit; learn note `LEARN_H1v2_v3traces.md` | H1-v3 learn from tip v3 H1-v2 pool |
| 2026-10-14 | `bbbcf543-8bab-4213-93d2-679e30149ace` | `traces/2026-10-14_bbbcf543-8bab-4213-93d2-679e30149ace_training.jsonl` | H1-v2 feedback tip vs T30 |

Raw exports live in `traces/` (jsonl / json). Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-10-15 — H1-v7 feedback tip (agx version 7, git `main` not updated)

- **Why:** Jacky go on H1-v7 after Expert re-smoke PASS and the AD hard-block PASS on `f8cb1d2` (PR #31). H1-v6 missed fold-to-open at 684/712 (96.1%), and the miss was HJ 194/197 (98.5%) and UTG 216/219 (98.6%). Score at least 8 ranked matches on the H1-v6 gates, with fold-to-open watched on HJ and UTG faces.
- **What changed:** Posted `poker/runscript.js` only, the bytes of `f8cb1d2099521ca3164639eab5e4fba05af89ee9`, **17,947** bytes, sha256 `72dbc29446d32fcdffcca97c4c1db96dc636a9c6a6901914c202ec81a213457f`. The file was not edited for this tip. `tank/` was not posted. Git `main` was not updated. One admission POST only. Notes: `H1-v7 feedback tip from f8cb1d2 (PR #31; Expert re-smoke PASS + AD hard-block PASS; HJ LATE_3BET + tighter UTG; git main not updated)`.
- **Live tip:** version **7**, `request_id` `d26d3f46-4488-52f3-a478-3fa194935a76`, `code_hash` `72dbc29446d32fcdffcca97c4c1db96dc636a9c6a6901914c202ec81a213457f` (`72dbc29446d3`), `version_id` `29912f81-e049-433c-aa0b-6b9315c0c7af`, `created_at` `2026-10-15T01:59:12.153427+00:00`. POST **202** `admission_checking` (`x-request-id` `7281f3ffa9aa4ed4ba6c555712db7f2e`, `source_sha256` matches the file). Status GET `passed` (`x-request-id` `f8084d292f184f5aa00e11939a351a5a`). Confirm POST **201** (`x-request-id` `e0307a4520b34d3aa8f4695b49051eb7`), entry `active`, `effective` `next_round`. `GET /me/competitions/.../versions` shows version 7 current (`x-request-id` `242dca77aefc40efaad7df7b26c66978`). The 02:00Z round was already version 7. The eight matches are 02:00Z through 03:10Z. Every training header `source_hash` and `version_id` match version 7.
- **How the columns are counted:** same as the H1-v6 tip. mbb/hand is `result.scores[seat]`. Place is `ranks[seat] + 1`. VPIP is hands with a preflop decision where we call, raise, or all-in, over hands with a preflop decision. Fold-to-open is the first preflop action when exactly one raise or all-in is already in and `toCall > 0`. A sized SB open is an SB `raise` (not `allin`) while we are BB. A 3-bet is our preflop `raise` facing exactly one aggressor. No later decision in that hand is uncontested; a later view with a call and no reraise is a call; a later raise or all-in is a 4-bet. Faults are decision rows with `fault: true`. An even-count median is the mean of the two middle values.
- **Data-driven results:** 8 matches, 1,920 hands, 1,958 decisions, 1,870 hands with a preflop decision. Faults **0/1958** (engine `faults` 0 on every seat). Place counts 2 / 0 / 0 / 4 / 0 / 2, median **4**. mbb/hand mean **+11.7**, median **−84.375** (the two middle matches are −118.75 and −50.0). The mean is the two wins at +807.5 and +777.0 against `7b2b907e` at −864.583 (place 6, net −20750). **7/8** are above T30 (−363.542); the miss is that same match. VPIP **151/1870 (8.07%)**. Fold-to-open **690/728 (94.8%)**. By opener: UTG **223/229 (97.4%)**, HJ **182/194 (93.8%)**, CO **166/174 (95.4%)**, BTN **94/100 (94.0%)**, SB **25/31 (80.6%)**. BB fold to a sized SB open **25/31 (80.6%)**. Sized 3-bets **19**: uncontested **13**, called **6**, 4-bet **0** (fold-through **68.4%**, 4-bet rate **0%**). Sizes were 600–900. `LATE_3BET` stays on.
- **HJ and UTG faces:** HJ fold-to-open fell from 98.5% to **93.8%**. The five sized 3-bets versus an HJ open were the medium band (SB 99, 99, TT, AQs; BB AQo), to 660–900: four uncontested, one called. BTN/SB/BB folded no medium-band min-open from HJ. The one medium BTN fold versus HJ was a shove to 10,000 (`toCall` 10,000, legal fold/call/allin), which the stack-cap guard folds. UTG fold-to-open is **97.4%**, still above 95%. HJ versus UTG was 49 folds and 1 all-in. HJ was not dealt a medium-band hand against a sized UTG open, so the new HJ-versus-UTG 3-bet had no spot. BB, CO, and SB folded the medium band to UTG, which is the chart (only HJ 3-bets that band versus UTG).
- **Rating:** versions series **1878.75** after the 01:50Z version-6 match (game 108) to **1847.82** after the 03:10Z match (game 116). Board snapshot rank **26**, win rate 18%.

| UTC | Job | Seat | Place | mbb/hand | VPIP | Fold-to-open | BB vs sized SB | 3-bets win/call/4bet | Faults |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 02:00 | `cbb76a79-6680-4897-9c3b-e7c4447b7d1a` | 1 | 6/6 | −230.0 | 7.6% (18/238) | 110/116 (94.8%) | 2/5 | 3/1/0 | 0 |
| 02:10 | `c8445cbf-772a-4e2e-a21d-b2ec53b8409b` | 5 | 1/6 | 807.5 | 7.9% (18/229) | 70/75 (93.3%) | 3/3 | 2/1/0 | 0 |
| 02:20 | `77c41b1e-68d7-4093-b868-1c46221cbabd` | 4 | 4/6 | −118.75 | 7.5% (18/240) | 76/79 (96.2%) | 6/6 | 1/0/0 | 0 |
| 02:30 | `3eb00e2c-be86-4e63-978d-bee81e3f9b8d` | 2 | 4/6 | −21.5 | 10.4% (23/222) | 54/56 (96.4%) | 1/1 | 0/0/0 | 0 |
| 02:40 | `957586a2-1aad-4ac4-9850-82eb9151f555` | 5 | 4/6 | −50.0 | 10.1% (24/238) | 94/101 (93.1%) | 1/2 | 4/0/0 | 0 |
| 02:50 | `81255275-a0b4-41f6-b54a-a0843db633c6` | 2 | 1/6 | 777.0 | 8.5% (20/234) | 86/91 (94.5%) | 3/3 | 0/1/0 | 0 |
| 03:00 | `7b2b907e-f82b-464b-8b66-38a54ba3dd9b` | 5 | 6/6 | −864.583 | 8.7% (20/229) | 82/87 (94.3%) | 4/5 | 3/0/0 | 0 |
| 03:10 | `5b4ac1bd-8a90-4570-bedc-931945719298` | 1 | 4/6 | −206.25 | 4.2% (10/240) | 118/123 (95.9%) | 5/6 | 0/3/0 | 0 |

| Gate | Bar | Result | Call |
| --- | --- | --- | --- |
| Faults | 0 | **0/1958** | PASS |
| Fold-to-open | ≤ 95% | **690/728 (94.8%)** | PASS |
| HJ faces | v7 intent, same 95% bar | **182/194 (93.8%)** | under 95% (v6 was 98.5%) |
| UTG faces | v7 intent, same 95% bar | **223/229 (97.4%)** | still above 95% (v6 was 98.6%); no HJ medium spot vs a sized UTG open |
| VPIP | ≥ 6.5% | **8.07%** (151/1870) | PASS |
| BB fold to a sized SB open | ≤ 90% | **25/31 (80.6%)** | PASS |
| 3-bet uncontested | ≥ 45% | **13/19 (68.4%)** | PASS |
| 4-bet against our 3-bet | ≤ 20% (above 25% → `LATE_3BET = false`) | **0/19 (0%)** | PASS; keep `LATE_3BET` |
| mbb/hand median | ≥ −60 | **−84.375** | MISS |
| Place median | ≤ 4 | **4** | PASS |
| Above T30 (−363.542) | ≥ 80% of matches | **7/8** | PASS |

  Versus the H1-v6 eight (PR #29): fold-to-open **96.1% → 94.8%**, HJ **98.5% → 93.8%**, UTG **98.6% → 97.4%**, VPIP **8.91% → 8.07%**, BB fold to a sized SB open **80.6% → 80.6%**, 3-bet fold-through **75% → 68.4%**, 4-bet **0/16 → 0/19**, mbb median **−1.8125 → −84.375**, place median **3 → 4**, T30 **8/8 → 7/8**.
- **Gate:** **MISS.** Median mbb/hand is −84.375, below −60. Fold-to-open clears 95%, and the HJ face clears it. The UTG face does not. The 4-bet rate does not call for turning `LATE_3BET` off. Not a `main` ship. Git `main` was not updated. `tank/` was not posted. Version 7 stays the live tip.
- **Traces:** `docs/poker/traces/2026-10-15_h1v7_<jobId>_{training.jsonl,job.json}` and receipt `docs/poker/traces/2026-10-15_h1v7_72dbc29446d3_submission.json`.

### 2026-10-15 — H1-v7 HJ 3-bet and tighter UTG (dev, PR #31, prep)

- **Why:** H1-v6 (agx version 6, `3ae5c6f3b970`, SHA `3c5a8fb`) played eight ranked matches after the quota reset (PR #29). Fold-to-open is **684/712 (96.1%)**, above the 95% bar. Split by opener: **UTG 216/219 (98.6%)**, **HJ 194/197 (98.5%)**, CO **146/156 (93.6%)**, BTN **103/109 (94.5%)**, SB **25/31 (80.6%)**. CO and BTN already clear 95% because `LATE_3BET` 3-bets those opens. BTN/SB/BB folded every HJ open (58/58, 36/36, 46/46). The other gates pass, including 4-bet against our 3-bet **0/16**, so `LATE_3BET` stays on. This is not a `main` ship and not an agx.cool submit. Tip v6 stays live until Expert re-smoke PASS and Jacky go.
- **What changed:** `poker/runscript.js` is H1-v7. `LATE_3BET` includes HJ on the same medium band as CO/BTN/SB (77–JJ, AQ, AJs+, KQs), to `clamp(3 × openTo)`, with the same guards: exactly one preflop raise, zero preflop callers, min-open only, fold at ~80% of our stack or at `maxRaiseTo`, never an allin. BTN/SB/BB 3-bet that band versus an HJ open. HJ 3-bets that band versus the single uncalled min-open in front of it. UTG and unlabeled open only JJ and AQ; QQ+/AK still jam (JJ+, AQ+, AKs). 77–TT, AJs, and KQs fold from UTG and are not 3-bet from UTG. Late opens, SB steal, the heads-up c-bet, the blocker mix, `BTN_WIDE`, and BB versus SB are unchanged. `poker/sim/smoke.js` asserts the new spots. `tank/` untouched.
- **Data-driven results (local replay, not ranked):** smoke **51 PASS / 0 FAIL**. Legal fuzz 40,000 views, invalid 0, thrown 0, 0 new jams versus `418d984`. Blocker grids still 2333/11280 on a single uncalled min-open and 0 with a caller. Medium-band `LATE_3BET` with a caller: **0 / 253,800**. HJ and BTN/SB/BB 3-bet all 54 medium combos to 660 versus the single min-open; UTG folds all 32 of 77–TT/AJs/KQs unopened and facing an open. Replay of the eight live traces versus H1-v6: 2,045 views, illegal 0, thrown 0, p99 0.052 ms, 12 differences (4 UTG AJs/KQs opens fold, 4 BTN and 1 BB raise versus HJ, 3 HJ raises versus UTG). Overnight replay: 20,173 views, illegal 0, p99 0.026 ms, 81 differences, all UTG opens folding or medium 3-bets versus HJ / from HJ. Source 17,947 bytes (H1-v6 17,404).
- **Traces:** `docs/poker/traces/2026-10-15_h1v6_<jobId>_{training.jsonl,job.json}` on PR #29. Jobs `f7e5cd7d`, `a1196bdf`, `9174921e`, `2b057587`, `81cf40b1`, `5beb92b0`, `abb8d912`, `f7577960`. Learn: `docs/poker/LEARN_H1v6_3ae5c6f3b970.md`.

### 2026-10-15 — H1-v6 for the 08:00 HKT round (dev, PR #26)

- **Why:** The overnight export (`OVERNIGHT_2026-10-15.md`, 79 H1-v4 matches) shows fold-to-open **97.3%** with **0** calls, and **226 / 231** folds as BB to a sized SB open. The field opens SB 83.6%, BTN 52.3%, CO 35.4% and folds a single open 78–81%; its modal 3-bet is 3×. We fold 77–JJ/AQ/AJs+/KQs to those opens. Our BTN opens are uncontested 60%.
- **What changed:** `poker/runscript.js` = H1-v5.1 (`a8f39f5`: SB steal, 1/3-pot heads-up c-bet, 3× blocker 3-bet) plus **`LATE_3BET`** (BTN/SB/BB 3-bet the medium band to 3× a single uncalled min-open from CO/BTN/SB; BB vs SB also 3-bets the CO/BTN extras and 22–66, KTs, QTs, JTs, KJo, A9o) and **`BTN_WIDE`** (BTN first-in adds 22–66, KTs, QTs, JTs, KJo, A9o). New `poker/sim/diff.js` replays recorded decisions through two scripts. `poker/sim/*` comes in from PR #19. Plan: `docs/poker/PLAN_v6.md`. No agx.cool submit from this branch. No `main` push.
- **Data-driven results (local replay, not ranked):** smoke on the overnight traces **36 PASS / 0 FAIL** (legal fuzz 0 invalid, 0 new jams vs `418d984`). Replay of 20,173 recorded decisions: illegal 0, thrown 0, p99 0.028 ms. 146 `fold → raise` changes vs H1-v5.1: BTN first-in 48, BB vs SB 34, BTN vs CO 16, BB vs CO 15, SB vs CO 14, SB vs BTN 11, BB vs BTN 8. Expected about +10 to +20 mbb/hand over H1-v5.1 (estimate, not measured).
- **Live gates (≥ 8 matches):** faults 0; fold-to-open ≤ 95%; VPIP ≥ 6.5%; BB fold to a sized SB open ≤ 90%; our 3-bet fold-through ≥ 45% and 4-bet against us ≤ 20% (above 25% → `LATE_3BET = false`); mbb median ≥ −60; place median ≤ 4; T30 floor on ≥ 80%.
- **Traces:** `docs/poker/traces/2026-10-15_overnight_*_training.jsonl` (79).

### 2026-10-15 — overnight export, H1-v4 version 5 (docs only)

- **Why:** Score every live H1-v4 match from 2026-10-14 10:00Z through 23:00Z, and hold H1-v5.1 (`1d78917` on the PR #19 line; `a8f39f5` is the docs commit on that line) up against those matches.
- **What changed:** Nothing in `poker/runscript.js`. No agx.cool submit. No `main` push. Traces: `docs/poker/traces/2026-10-15_overnight_<jobId>_training.jsonl` and `2026-10-15_overnight_jobs.jsonl`. Narrative: `docs/poker/OVERNIGHT_2026-10-15.md`.
- **Live tip:** agx version **5**, `4a0008f6fca3`, 77/79 headers. Two schema-v3 exports omit the hash (`b2083c95` 12:50Z, `5dc07837` 15:50Z) and stay in the set. `5dc07837` is +5944.8 mbb.
- **Data-driven results:** 79 matches, 18,960 hands, 20,173 decisions, faults **0**. Place mean **3.39**, median **4** (14 / 11 / 13 / 21 / 11 / 9). Wins **14/79**. mbb/hand mean **+317.8**, median **−83.3**, p25 −186, p75 +643, and **65/79** above T30 (−363.542). VPIP **4.87%** = PFR **4.87%** (no preflop call). Fold-to-open **6385/6559 (97.3%)**. Facing one raise: fold 6385, all-in 165, raise 9, call 0. Sized first-in from CO/BTN/SB **133/3448 (3.9%)**; another 86 of those spots are jams. C-bet **7/125**, all 7 all-ins, **118 checks**, **0** sized flop bets. Rating **1261.8 → 1817.8**. Board snapshot rank **30/72**, win rate 18%.
- **Field, 2,817 hands we are BB:** SB opens **235/281 (83.6%)** of unopened pots, BTN **52.3%**, CO **35.4%**. Fold-to-open for HJ/CO/BTN/SB is **77.8 / 79.4 / 78.1 / 80.9%**. UTG limps 322 times in this view. Modal small 3-bet is **3.0×** the open (142/350).
- **Our SB raise to 300:** 17/605 unopened SB hands. Result 8 uncontested, 6 called, 3 three-bet. When we are BB against a sized SB open we fold **226/231**.
- **Opponents:** lxy (board 1) in 6 matches, their +369 mbb vs our −336, ahead in 4/6. Anoxia D (board 2) place 1.6 in 5 matches while our mbb in those matches is +524. liuhe ahead in 9/11. kenny ahead in 7/8.
- **H1-v5.1:** The SB-steal increment matches a real hole (field opens SB 84%, we sized-open it 17 times). The 1/3-pot c-bet fills 118 checks and cannot be priced here because we never bet a size. The 3× blocker retargets 9 raises toward the field's modal 3×. None of the three increments adds a call, and the 97% fold-to-open is the largest gap. `main` stays closed: median place 4, median −83 mbb.
- **Ranked:** (1) continue in more of the 6,559 single-raise pots, (2) measure an SB-steal tip against the 8/17 uncontested baseline, (3) add a sized flop bet in the 125 checked-to spots, (4) keep jam purity, (5) hold `main`.
- **Per-job table:**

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


### 2026-10-14 — H1-v5 hotfix: blocker 3bet requires no preflop caller (`dev` only)

Expert re-smoke of `8d70654` failed because the CO/BTN/SB blocker 3bet still fired **324/1624** when the preflop open already had a caller: `aggressiveCount` only counts raise/bet/allin, so a limp or call in `view.actions` was invisible and the ~21% mix treated open+caller like a single open. The blocker line now requires that one preflop raise and zero preflop `call` actions (limps before the open and calls after it; blind posts are not calls). Any caller folds or checks. QQ+/AK jam, opens at `to=clamp(300)`, UTG 77–88 fold, `mix < 0.21`, `toCall ≤ 3×bb`, and seats CO/BTN/SB are unchanged. Local smoke on the same 48-combo × 235-pot grid: single-open blocker **2333/11280 (20.68%)** on CO, BTN, and SB; open+caller (call before or after the raise) **0/11280** on those seats. Folds around the open stay on the mix (2333/11280). No `main`, no agx submit. `tank/` and LEARN files untouched.

### 2026-10-14 — H1-v5 warmer late blocker and wider CO/BTN opens (`dev` only)

- **Why:** Job `eb595415` (H1-v4 tip v5, git `4003acc`) scored **−157.500** mbb/hand, legal **0/252**, rank **6/6**. It clears T30 (−363.542, Δ **+206.042**) and H1-v3 (−690.000, Δ **+532.500**) and is still last. Learn `docs/poker/LEARN_H1v4_eb595415.md`: the blocker mix was ice-cold (1 raise, BTN KQo); after our opens the field folded ~87% (20 fold / 2 call / 1 raise); we took only 6 raise + 3 allin in 252 acts. Expert call: HOLD `main`, keep tip v5, cut H1-v5 before the #1 cycle. Harvest the overfold with a warmer late blocker and a wider CO/BTN open. Keep QQ+/AK jam purity.
- **What changed:** `poker/runscript.js` on `dev` is **H1-v5**. Base is H1-v4. Premium jam QQ+/AK, medium open `to=clamp(300)`, facing a raise jam/call premium else the blocker line, postflop trips+ or short-SPR top pair+. **CO and BTN unopened** also open ATs–A2s, KQo, KJs, QJs, and ATo at `to=clamp(300)`. UTG still drops 77–88. HJ/SB/BB do not open those extras. Unopened blockers outside CO/BTN stay fold (BB checks when `toCall` is 0). **Blocker 3bet** seats are CO, BTN, and SB. In the `eb595415` trace, `view.me.position` is exactly `UTG` / `HJ` / `CO` / `BTN` / `SB` / `BB` (3 unlabeled views stay off this line). LEARN lists CO facing `toCall` 50–300 with BTN and SB, so CO is on the mix. Gate stays exactly one aggressor and `toCall ≤ 3 × view.level.bb`. Mix rises from `mix < 0.09` to `mix < 0.21` (hole cards + pot + street), sized min-raise `clamp(minRaiseTo)`, not a jam. A miss, or `canRaise` false, folds or checks. No jam retune. `tank/` untouched. Not merged to `main`. Not posted to agx.cool. This commit cites the LEARN path and does not rewrite Expert’s LEARN text.
- **Smoke (local, not a match):** UTG 77 and 88 fold; UTG 99, TT, JJ, AQo, AJs, AQs, KQs open `{type:'raise', to:300}`; unlabeled 88 and ATs fold. HJ/CO/BTN/SB/BB 77 and 88 open to 300. CO/BTN unopened ATs, A5s, A2s, KQo, KJs, QJs, ATo open `{type:'raise', to:300}`. Those hands fold from UTG, HJ, and SB; BB with `toCall` 0 checks. AJo, K9s, QTs, and 72o do not open from CO/BTN. Unopened AA/KK/QQ/AKo/AKs → `allin` from every seat. Facing one min-open, blocker class (36 suited ATs–A2s + 12 KQo) over 235 pots (pot 150..384) hash-min-raises **2333/11280 (20.68%)** on CO, BTN, and SB, `to` clamped to `minRaiseTo` (400 on this grid). The same grid is **0** raises from UTG, HJ, BB, and unlabeled, **0** at `toCall` 301 (3bb+1), **0** on a 4bb open, **0** facing a jam (`toCall` 10000), **0** facing two aggressors, and **0** when `level.bb` is missing. `toCall` 300 (exactly 3bb) stays on the mix (20.68%). `canRaise: false` does not raise. KJs, QJs, ATo, K9s, AJo, 77, and JJ facing a min-open are not in the blocker class (0 raises on that grid). QQ and AK facing an open jam; JJ and AJo facing an open fold. Card order, `recent`, and `rotation` do not change the mix. Postflop trips → allin; missed ace-high → check; missed ace-high facing a bet → fold. Every sampled return is `{type}` only, with `to` only on raises.
- **Data-driven results:** None in this code commit. Do not read job `eb595415` (−157.500) as an H1-v5 result. It is the H1-v4 tip this version answers. Tip v5 stays live.
- **Gate:** no `main` until Expert preferred bar (not cellar / aiming #1). Tip v5 stays.
- **Traces:** `docs/poker/traces/2026-10-14_eb595415-af4f-4c33-a89b-7ad59835fad4_training.jsonl`, `docs/poker/traces/2026-10-14_eb595415-af4f-4c33-a89b-7ad59835fad4_replay.json`. Learn: `docs/poker/LEARN_H1v4_eb595415.md`.

### 2026-10-14 — H1-v4 feedback tip (agx version 5, git `main` still T30)

- **Why:** Job `191812ca` (H1-v3, agx version 4) missed the gate on a jam-heavy field (−690.000 mbb/hand vs T30 −363.542). Learn `docs/poker/LEARN_H1v3_191812ca.md`: tighten UTG (drop 77–88) and restrict the blocker 3bet to BTN/SB vs a min-open. Put that H1-v4 code on agx.cool as a feedback tip and score one match. `main` stays closed.
- **What changed:** Posted `poker/runscript.js` only from `4003acc0cde654e0c9cb89d4888f50299551b4fb` via `POST /competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/submissions` (same body as `scripts/submit.sh`; notes set for this run). Notes: `H1-v4 feedback tip from 4003acc (Expert re-smoke PASS; git main still T30/prior)`. `tank/` untouched. Git `main` not updated. Runscript not changed in this docs commit.
- **Live tip:** version **5**, `request_id` `198244db-b249-5d67-a306-10691a80a546`, `code_hash` `4a0008f6fca39ff82c2255739a0378c808dc4f7211ad0fc5ffd4a6d31ec448f8` (`4a0008f6fca3`), `created_at` `2026-10-14T09:59:23.503990+00:00`. POST **202** `admission_checking` (`x-request-id` `13beb46449224b519f9a9d175a0a6993`, `source_sha256` matches the file). Status GET passed. Confirm POST **201** (`x-request-id` `9b804e4583804f52af5b2521d4cf9387`), entry `active`, `effective` `next_round`. `GET /me/competitions/.../versions` shows version 5 current (`x-request-id` `836cd5a5fdf84b76997e41fbb0da8b35`).
- **Data-driven results:** Round `90e4aaed-ae22-4449-b077-a180660983b1` (10:00–10:10Z) assigned version 5. Job `eb595415-af4f-4c33-a89b-7ad59835fad4` succeeded `2026-10-14T10:00:52.947911+00:00`, seat 0, 240 hands. Training `version_id` `bc39361d-3897-4cad-b0b6-f538c154f4ef`, `source_hash` matches version 5. Legal faults **0/252** (engine `faults[0]=0`). **−157.500 mbb/hand** (net −3780; `−3780/(240×100)×1000`; engine `scores[0]=-157.5`). Rank 6/6 (`ranks[0]=5`, 0-best). Delta vs T30: **+206.042** mbb/hand (−157.500 vs −363.542). Delta vs H1-v3 job `191812ca`: **+532.500** mbb/hand (−157.500 vs −690.000). Returned actions: fold 226, check 17, raise 6, allin 3. Three returned allins applied as `raise`, all `fault: false`. Medium opens **5/5** at `to=300` (UTG TT, UTG TT, HJ 99, HJ JJ, CO JJ). Trace had **0** UTG or unlabeled 77–88 decisions. Facing one min-open, BTN/SB blocker min-raises **1/4** (BTN KQo to 400; three SB blockers folded). Premium jams 1/1 unopened and 1/1 facing a raise. Postflop decisions 18.
- **Gate:** This match is above T30 (−157.500 vs −363.542). It is one match and rank 6/6. Not a `main` ship. Git `main` was not updated. `tank/` was not posted.
- **Traces:** `docs/poker/traces/2026-10-14_eb595415-af4f-4c33-a89b-7ad59835fad4_training.jsonl`, `docs/poker/traces/2026-10-14_eb595415-af4f-4c33-a89b-7ad59835fad4_replay.json`

### 2026-10-14 — H1-v4 UTG 77–88 fold, BTN/SB min-open blocker 3bet (`dev` only)

- **Why:** Job `191812ca` (H1-v3, agx version 4) is a **GATE MISS**: **−690.000** mbb/hand vs T30 **−363.542** (Δ **−326.458**), legal **0/246**, rank 5/6. The blocker mix fired **0/4** and did not cause the miss. Medium opens were fine (7/7 at `to=300`). The field was jam-heavy (18× `toCall` ≥ 2000; opponent raise 171 / call 13 in the training views, expert cut raise 155 / call 12). The tip-v3 overfold read was table-specific. Learn: `docs/poker/LEARN_H1v3_191812ca.md`.
- **What changed:** `poker/runscript.js` on `dev` is **H1-v4**. Base is H1-v2, not the H1-v3 any-position ~12% mix. Premium jam QQ+/AK, medium open `to=clamp(300)`, facing a raise jam/call premium else fold, postflop trips+ or short-SPR top pair+. **UTG** (`view.me.position === 'UTG'`, and unlabeled seats) drops **77–88**; 99–JJ, AQ, AJs+, KQs stay. HJ/CO/BTN/SB/BB keep 77–88. **Blocker 3bet** only BTN/SB, only vs exactly one open with `toCall ≤ 3 × view.level.bb`, blocker class (ATs–A2s or KQo), hash of hole cards + pot + street, ~9% (`mix < 0.09`) min-raise to `clamp(minRaiseTo)`. Else fold/check. Unopened blockers stay fold. No jam retune. `tank/` untouched. Not merged to `main`. Not posted to agx.cool (PA is re-tipping H1-v2 live separately).
- **Smoke (local, not a match):** UTG 77 and 88 fold; UTG 99, TT, JJ, AQo, AJs, AQs, KQs open `{type:'raise', to:300}`; unlabeled position folds 88. HJ/CO/BTN/SB/BB 77 and 88 open to 300. Unopened AA/AK/QQ → `allin`. Unopened ATs and KQo fold; BB KQo with `toCall` 0 checks. AJo, KQs, and JJ facing an open fold; AA facing an open jams. Facing one min-open, blocker class (36 suited ATs–A2s + 12 KQo) over 235 pots hash-min-raises **994/11280 (8.81%)** on both BTN and SB, `to` clamped to `minRaiseTo`. The same grid is **0** raises from UTG, HJ, CO, and BB, **0** when `toCall` is 3bb+1, **0** on a 4bb open, **0** facing a jam, **0** facing two aggressors, and **0** when `level.bb` is missing. `canRaise: false` folds a spot that otherwise min-raises. Card order, `recent`, and `rotation` do not change the mix. Postflop trips → allin; missed ace-high → check.
- **Data-driven results:** None in this code commit. The feedback tip is the entry above (agx version 5, job `eb595415`). Do not read job `191812ca` (−690.000) as an H1-v4 result. It is the H1-v3 miss this version answers.
- **Gate:** no `main` until mbb is above T30 (−363.542) again.
- **Traces:** `docs/poker/traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_training.jsonl`, `docs/poker/traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_replay.json`

### 2026-10-14 — H1-v3 feedback tip (agx version 4, git `main` still T30)

- **Why:** Put the `dev` H1-v3 sized blocker 3bet on agx.cool as a feedback tip and score it against T30 **−363.542** mbb/hand. `main` stays closed until Expert says that bar holds.
- **What changed:** Posted `poker/runscript.js` only from `429ffaba3c700fc9fe1d5d47c0e94cb70c8cf32f` via `POST /competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/submissions`. Notes: `H1-v3 feedback tip from 429ffab (dev match; git main still T30)`. `tank/` untouched. Git `main` not updated.
- **Live tip:** version **4**, `request_id` `59801a38-724c-53d6-ac5c-9b41769b523d`, `code_hash` `b20e3f7faa12937e9fe29a74ff76e4ff6c3dc8e40ea7c316fef2e5ed3eac8694` (`b20e3f7faa12`), `created_at` `2026-10-14T09:38:54.743998+00:00`. POST **202** `admission_checking` (`x-request-id` `79620e660df74c21bc747d2a3e1f53a8`, `source_sha256` matches the file). Status GET passed. Confirm POST **201** (`x-request-id` `ba14e13f2cbd4a4f9437a137f369fc17`), entry `active`, `effective` `next_round`. `GET /me/competitions/.../versions` shows version 4 current (`x-request-id` `dffd6b13a5594343b7a70ce1a60a0016`).
- **Data-driven results:** Round `666fc7f8-c906-4964-8ff0-ee8c0d5509da` (09:40–09:50Z) assigned version 4. Job `191812ca-e626-4dbc-bc34-4a3b3d5bb53f` succeeded `2026-10-14T09:40:38.241471+00:00`, seat 4, 240 hands. Training `version_id` `f43acd55-69b5-425f-8447-6c412e9b930d`, `source_hash` matches version 4. Legal faults **0/246** (engine `faults[4]=0`). **−690.000 mbb/hand** (net −16560; `−16560/(240×100)×1000`). Rank 5/6 (`ranks[4]=4`, 0-best). Delta vs T30: **−326.458** mbb/hand. Returned actions: fold 231, raise 7, allin 8. Seven returned allins applied as `raise` and one as `call`, all `fault: false`. Medium opens **7/7** at `to=300`. Premium jams 5/5 unopened and 3/3 facing a raise. Facing one open, blocker min-raises **0/4**. Unopened blockers stayed fold (**0/2** voluntary). Postflop decisions 0.
- **Gate:** This match is below T30 (−690.000 vs −363.542). No `main` merge until Expert says mbb holds vs T30.
- **Traces:** `docs/poker/traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_training.jsonl`, `docs/poker/traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_replay.json`

### 2026-10-14 — H1-v3 blocker 3bet mix (`dev` only)

- **Why:** Tip v3 H1-v2 pool (jobs `52c90d1c`, `359a1699`, `bfa5d3c7`) was legal **0/715** and pooled **+25.4 mbb**, with medium opens **22/22** to 300 and premium jams solid. Blocker 3bets were **0/38** and unopened blockers **0/57**. Postflop was too small to retune. Learn: `docs/poker/LEARN_H1v2_v3traces.md`.
- **What changed:** `poker/runscript.js` on `dev` is **H1-v3**. H1-v2 lines stay (premium jam QQ+/AK, medium open `to=clamp(300)`, facing raise jam/call premium else fold, postflop trips+ or short-SPR top pair+). **Added only:** facing exactly one raise/bet/allin, blocker class (ATs–A2s or KQo) takes a deterministic hash of hole cards + pot + street and, ~12% of the time when `canRaise`, returns `{type:'raise', to:clamp(minRaiseTo)}`. The other ~88% fold/check as before. Unopened blockers stay fold. No jam retune. `tank/` untouched. Not merged to `main`. Not posted to agx.cool.
- **Opponent read (Expert, same jobs):** field overfolds — after our open ~85% fold (first seat ~96%); 35/60 opens uncontested; after our 3bet 9/9 fold (small n). Opp mix is raise-or-fold, rarely calls. That supports a sized blocker 3bet in the 10–15% band, not a jam.
- **Smoke (local, not a match):** unopened AA/AK → `{type:'allin'}`; unopened JJ, 77, AQo, AJs, AQs, KQs → `{type:'raise', to:300}`; unopened ATs and KQo → `{type:'fold'}`; AJo and KQs facing an open → fold. Facing one open, blocker class (36 suited ATs–A2s combos + 12 KQo) hash-min-raises **1347/11280 (11.94%)**, inside 10–15%, `to` clamped to `minRaiseTo`; the rest fold. Facing two raises, ATs folds. Postflop trips → allin; missed ace-high → check. Mix ignores card order, `recent`, and `rotation`.
- **Data-driven results:** None for H1-v3 — `dev` only, not posted. Do not read the H1-v2 tip v3 pool (+25.4 mbb) as an H1-v3 result, and do not treat it as a rank or a `main` ship.
- **Gate:** no `main` until a feedback match holds mbb vs T30 (−363.542 mbb/hand).

### 2026-10-14 — H1-v2 feedback tip (agx version 3, git `main` still T30)

- **Why:** Expert asked for a `dev` match of H1-v2. Gate: legal faults 0 and mbb ≫ T30 **−363.542** mbb/hand. Temporary live tip only — do not treat this as a `main` ship.
- **What changed:** Posted `poker/runscript.js` from `dev` @ `239956b` via `POST /competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/submissions` (202 `admission_checking` → passed → **201**). Notes: `H1-v2 feedback tip from 239956b (dev match; git main still T30)`. `tank/` untouched. Git `main` not updated.
- **Live tip:** version **3**, `request_id` `e5961160-277c-55db-900a-5038b3753e1b`, `code_hash` `f11ce8d102c512d43f44e526f69050cabf27e346823507e2cbed12dba58e5525` (`f11ce8d102c5`). `GET /me/competitions/.../versions` shows version 3 active (`current_version`).
- **Data-driven results:** Job `bbbcf543-8bab-4213-93d2-679e30149ace` succeeded 2026-10-14T08:50:34Z, seat 1, 240 hands. Trace: **0/252** legal faults (rate 0; engine `faults[1]=0`). **+258.333 mbb/hand** (net +6200; `6200/(240×100)×1000`). Rank 2/6. Delta vs T30: **+621.875** mbb/hand. Returned actions: fold 222, check 18, raise 8, allin 4 (shove ~1.6% vs T30 ~19%); 18 postflop decisions.
- **Gate:** **pass** — legal faults 0 and +258.333 ≫ −363.542. Still a temporary feedback tip; git `main` poker runscript remains T30 (`e963c3bb…` on `origin/main`).
- **Traces:** `docs/poker/traces/2026-10-14_bbbcf543-8bab-4213-93d2-679e30149ace_training.jsonl`

### 2026-10-14 — H1-v2 premium jam (`dev` only)

- **Why:** T30 scored **−363 mbb/hand** (0 legal faults) and shoved ~**19%**, including speculative 100bb jams. `p > 0.30` → jam is too loose. See `docs/poker/LEARN_T30.md` (match `22b9d6d5-69a6-4f9a-b683-28a7928e5660`).
- **What changed:** `poker/runscript.js` on `dev` is **H1-v2**. Premium jam only (QQ+/AK). Medium band (77–JJ, AQ, AJs+, KQs) opens `to=clamp(300)` and does not jam. Facing a raise: jam/call premium, else fold. Postflop all-in only trips+ or short-SPR top pair+; otherwise check/fold/call. `tank/` untouched. Not merged to `main`.
- **Smoke:** unopened AA/AK → `{type:'allin'}`; unopened JJ → `{type:'raise', to:300}`; 72o and JTo facing a raise → `{type:'fold'}`.
- **Gate:** no `main` ship until a `dev` match mbb is better than T30 (−363). Live `main` tip stays T30.
- **Data-driven results:** None yet — `dev` only, not posted to agx.cool.
- **Traces:** learn note cites `docs/poker/traces/2026-10-14_22b9d6d5-69a6-4f9a-b683-28a7928e5660_training.jsonl` (not on this branch).

### 2026-10-14 — H1 connector gate `rLo>=2` (`dev`)

- **Why:** Expert verified H1 on `dev` at `00c5991`. Suited connectors still used `rLo>=3`; patch to `rLo>=2` (54s+). Rest of Probabilistic TAG H1 stays.
- **What changed:** `poker/runscript.js` wide chart uses `rHi-rLo===1 && rLo>=2`. H1 = deterministic TAG shell; mix next after metrics; connectors gate is `rLo>=2` after this patch. Split poker/tank docs brought from `7b461ec`.
- **Data-driven results:** None — `dev` only, not posted to agx.cool.
- **Traces:** none

### 2026-10-14 — v0 template bootstrap

- **Why:** Seed repo with official template runscript so `dev`/`main` workflow can start.
- **What changed:** Added `poker/runscript.js` from platform `example_code` (baselines under `poker/baselines/` for study).
- **Data-driven results:** None yet — not posted to agx.cool.
- **Traces:** none
