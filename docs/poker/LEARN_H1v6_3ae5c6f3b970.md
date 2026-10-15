# H1-v6 version 6 → H1-v7 learn (complete)

**Status: complete.** Our pitfalls and the opponent read below are both filled from the eight ranked matches of agx version **6** (H1-v6, code hash `3ae5c6f3b970`, git `3c5a8fb`). This note is the learn for **H1-v7 on `dev` only**. It is not a `main` ship and it is not a ranked claim. Decision: **tip v6 stays** until Expert re-smoke PASS and Jacky go. `tank/` is untouched.

Version 6 was posted from `3c5a8fb` after the 00:00 UTC quota reset (PR #29). The 00:00Z round was still version 5 and is not in this sample. Matches are 00:10Z–01:20Z, 1,920 hands, 2,045 decisions, faults 0.

| UTC | Job | Seat | Place | mbb/hand |
| --- | --- | ---: | ---: | ---: |
| 00:10 | `f7e5cd7d-a01a-4ea8-8f8c-12f34df3976f` | 2 | 3/6 | 607.667 |
| 00:20 | `a1196bdf-d4b0-4051-96b8-0658c33f37c4` | 4 | 3/6 | −4.167 |
| 00:30 | `9174921e-46dc-4eff-abcc-8162e19da38c` | 5 | 5/6 | −204.292 |
| 00:40 | `2b057587-c43c-411b-9793-34d8a875105a` | 1 | 3/6 | 0.542 |
| 00:50 | `81cf40b1-16b9-4eaf-ad30-08963038dfbc` | 2 | 1/6 | 332.917 |
| 01:00 | `5beb92b0-a19f-4a0d-9587-c937b77b4c6f` | 5 | 4/6 | −46.250 |
| 01:10 | `abb8d912-37a9-4976-8253-990126ac8023` | 3 | 5/6 | −55.000 |
| 01:20 | `f7577960-a275-47c1-a4f2-145cacaeb8c0` | 4 | 1/6 | 2437.208 |

Traces (PR #29): `docs/poker/traces/2026-10-15_h1v6_<jobId>_training.jsonl` and `_job.json`. Receipt: `docs/poker/traces/2026-10-15_h1v6_3ae5c6f3b970_submission.json`. Gate table: `docs/poker/REPORT.md`.

## Gate

| | |
| --- | --- |
| Result | **MISS** — fold-to-open only. Tip v6 stays. Not a `main` ship. |
| Fold-to-open | **684/712 (96.1%)** vs bar ≤ 95% |
| By opener | UTG **216/219 (98.6%)**, HJ **194/197 (98.5%)**, CO **146/156 (93.6%)**, BTN **103/109 (94.5%)**, SB **25/31 (80.6%)** |
| Other bars | Faults 0/2045. VPIP 8.91%. BB fold to a sized SB open 25/31 (80.6%). 3-bet fold-through 12/16 (75%). 4-bet against us 0/16. mbb median −1.8125. Place median 3. Above T30 on 8/8. |
| `LATE_3BET` | Stays **on**. The 4-bet rate is not above 25%. |

## Our pitfalls

H1-v6 did what the overnight plan asked. `LATE_3BET` and `BTN_WIDE` are legal (0/2045 faults), the BB-versus-SB fold rate fell to 80.6%, and nobody 4-bet our 16 sized 3-bets. The shell is too cold against HJ opens and against UTG opens, and the UTG chart still volunteers the late mediums.

- **The 96.1% fold-to-open miss is two openers.** CO (93.6%) and BTN (94.5%) already clear 95%, which is what `LATE_3BET` was built to do. HJ opens are folded **194/197 (98.5%)**. UTG opens are folded **216/219 (98.6%)**. Continuing actions against those two openers were all-ins only (3 and 3). Zero raises.
- **BTN, SB, and BB never continued against an HJ open.** 58/58, 36/36, and 46/46 folds. Inside the medium band, the uncalled min-open folds were BTN 4, BB 1, and SB 0 (SB's one medium hand had a caller already). CO versus HJ was 54/57 (94.7%) and stays on the blocker mix; CO is not a new 3-bet seat.
- **HJ folded the open in front of it.** HJ versus UTG was 45/46 (97.8%). The one continue was an AKs jam. Three medium-band uncalled min-opens from HJ folded (the sample includes JJ).
- **UTG still opened the late mediums.** Sized UTG opens in the eight matches were AQo 6, AJs 2, KQs 2. AJs and KQs are the four hands H1-v7 folds. 99–TT are in the H1-v6 UTG chart and were not dealt as UTG opens here; they fold from UTG anyway. HJ keeps opening that band (77 six times, 88 three times, TT twice, JJ twice).
- **Do not turn `LATE_3BET` off, and do not widen the jam.** 4-bets against our 3-bets were 0/16. Our 51 preflop all-ins were called 14 times out of 49 hands with a `recent` record (showdown pots about 20,100). The called jams are QQ+/AK. The new spots are raises to 3× the open.

## Opponent decisions and reasons

Read from the same eight training logs. "Visible" counts use the longest preflop action list we were dealt in each hand, so they stop when we have folded and are not a full-hand census. Hand results for our own all-ins and opens use the next hand's `recent` record (winner amount and whether cards were shown).

- **Fold to a 3-bet.** Our 16 sized 3-bets (600–900, the 3× open): **12 fold-through, 4 calls, 0 four-bets** (75% fold-through). In the visible history, seats that acted after a non-jam 3-bet folded 79 times, called 13, and 4-bet once, with 46 lists ending before a non-fold. They fold to the size often enough to keep the line, and they do call (4 of our 16). That is a reason to 3-bet the medium band, which has showdown value when called, and not to flat. It is also the reason the HJ extension uses the same 3× size and the same stack-cap fold, not an all-in.
- **Call jams.** Of our 51 preflop all-ins, 49 have a `recent` record: **14 called** (board dealt, pot about 20,100, cards shown) and **35 folded** (no show, pot a few hundred). Two hands have no `recent` row. A jam is not a free steal. H1-v7 does not add a jam. QQ+/AK stay the only preflop all-ins.
- **Overfold versus opens.** Visible responders to a non-jam open folded **828/975 (84.9%)** and called 147. That is the same overfold the overnight sample put at 78–81% by seat. Our own sized opens were uncontested **56/101** (the hand ended with no show and a pot of 450 or less): SB 25/36, BTN 17/27, CO 6/14, HJ 4/14, UTG 4/10. Another 33 were called and 12 were 3-bet. Late steals still take the blinds. Early opens get looked up. That is why UTG tightens to JJ+, AQ+, and AKs, and why HJ opens — which the field is folding at the seat level, and which we folded 98.5% of — join the CO/BTN/SB 3-bet instead of joining the UTG fold.

## What H1-v7 changes

Coded on this branch, not posted.

1. **Extend `LATE_3BET` to HJ** with the CO/BTN/SB medium band (77–JJ, AQ, AJs+, KQs). BTN/SB/BB 3-bet an HJ single uncalled min-open to 3× `openTo`. HJ 3-bets that same band versus the single uncalled min-open in front of it. A caller, a second raise, or an open above 3bb does not 3-bet. A target at 80% of our chips folds. Never an allin.
2. **Tighten UTG.** Open and continue only JJ+, AQ+, AKs. 77–TT, AJs, and KQs stay folds from UTG and are not 3-bet from UTG. HJ/CO/BTN/SB/BB keep the late opens, including those mediums.

Replay of these eight traces through H1-v7 changes 12 decisions versus H1-v6, illegal 0: the 4 UTG AJs/KQs opens fold, and the 8 medium-band min-open folds above become raises (4 BTN and 1 BB versus HJ, 3 HJ versus UTG).
