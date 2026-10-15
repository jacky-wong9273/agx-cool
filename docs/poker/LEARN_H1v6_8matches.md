# H1-v6 eight matches → H1-v7 learn (complete)

**Status: complete.** The Poker Game Expert re-score (2026-10-15) of the eight PR #29 matches is filled. This note is the learn for **H1-v7 next**. It is a docs record. `poker/runscript.js` is unchanged. `tank/` is untouched. Nothing here posts to agx.cool, and git `main` stays where it is.

Decision: **HOLD main**. Keep tip version **6** and keep `LATE_3BET` on.

Source: Poker Game Expert, 2026-10-15, on the eight ranked matches of agx version 6 (code `3ae5c6f3b970`, posted from PR #26). The match log is PR #29. Training traces on that branch: `docs/poker/traces/2026-10-15_h1v6_<jobId>_training.jsonl`, plus `docs/poker/traces/2026-10-15_h1v6_<jobId>_job.json` and the receipt `docs/poker/traces/2026-10-15_h1v6_3ae5c6f3b970_submission.json`.

Fold-to-open below is the same count as that log: the first preflop decision in a hand when exactly one raise is already in and `toCall > 0`. The seat is the **opener's** position. Those eight files sum to **684/712**.

## Gate

**HOLD main.** One bar misses. The other eight pass. `LATE_3BET` stays on because the 4-bet rate is 0%, which is not the “above 25% → off” switch.

| Gate | Bar | Eight matches | Call |
| --- | --- | --- | --- |
| Faults | 0 | **0** | PASS |
| Fold-to-open | ≤ 95% | **684/712 (96.1%)** | **MISS** |
| VPIP | ≥ 6.5% | **8.91%** | PASS |
| BB fold to a sized SB open | ≤ 90% | **25/31 (80.6%)** | PASS |
| 3-bet fold-through | ≥ 45% | **75%** (12/16) | PASS |
| 4-bet against our 3-bet | ≤ 20% (above 25% → `LATE_3BET` off) | **0%** (0/16) | PASS; keep `LATE_3BET` |
| mbb/hand median | ≥ −60 | **−1.8125** | PASS |
| Place median | ≤ 4 | **3** | PASS |
| Above T30 (−363.5) | ≥ 80% of matches | **8/8** | PASS |

The miss is only fold-to-open. It is not a legal miss, and it is not a reason to turn `LATE_3BET` off.

## Where the 96.1% comes from

`LATE_3BET` 3-bets the medium band against a single uncalled min-open from **CO, BTN, or SB**. It does not play an **UTG** or **HJ** open. Those two opener seats are **416/712 (58%)** of the fold-to-open faces, and we still fold them.

| Opener | Fold-to-open | Fold % | Other actions in these faces |
| --- | ---: | ---: | --- |
| UTG | **216/219** | **98.6%** | 3 all-in |
| HJ | **194/197** | **98.5%** | 3 all-in |
| CO | **146/156** | **93.6%** | 5 raise, 5 all-in |
| BTN | **103/109** | **94.5%** | 5 raise, 1 all-in |
| SB | **25/31** | **80.6%** | 6 raise |

CO **93.6%** and BTN **94.5%** are already at or under the 95% bar. The SB row is the same 25/31 as the BB-vs-SB gate (every sized SB open we face, we are the BB), and that gate passes. UTG and HJ are the miss: 410 folds in 416 faces, and the only continues there are 6 all-ins.

The 16 sized 3-bets in the log are the raises in this table (CO 5, BTN 5, SB 6). The 12 all-ins are the other continues. No face in this count is a call.

## Versus the H1-v4 overnight sample

Same gates, H1-v4 overnight (79 matches) to these eight:

| | H1-v4 overnight | H1-v6 eight |
| --- | ---: | ---: |
| mbb/hand median | −83.3 | **−1.8** (−1.8125) |
| Place median | 4 | **3** |
| VPIP | 4.87% | **8.91%** |
| BB fold to a sized SB open | 97.8% | **80.6%** |
| Fold-to-open | 97.3% | **96.1%** |
| Above T30 | 65/79 | **8/8** |

Fold-to-open is the bar that barely moved (97.3% → 96.1%). The mbb median, place, VPIP, and BB defense did move, and every match is above T30 (−363.5). That is why tip v6 stays up and `main` stays closed.

## Matches

Agx version 6, 00:10Z–01:20Z on 2026-10-15. The 00:00Z round was still version 5 and is not in this set. Place is `ranks[seat] + 1`. mbb/hand is engine `scores[seat]`.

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

Per-match VPIP, fold-to-open, BB-vs-SB, and 3-bet columns are in the PR #29 log (`docs/poker/REPORT.md` on `cursor/poker-h1v6-tip-5b85`). This note does not restate that grid. Median mbb is the middle of −4.167 and +0.542. Worst match is −204.292, still above T30.

## Learn call — what H1-v7 does

**Why.** Tip v6 clears every bar except fold-to-open, and the 4-bet rate does not ask for `LATE_3BET` to come off. The fold-to-open miss is the 58% of faces that are UTG or HJ opens, which that switch skips. CO and BTN opens are already inside the 95% bar.

**What.** Locked for the next cut. Not coded in this note.

1. **Extend `LATE_3BET` to an HJ open.** The medium band 3-bets an HJ open under the same gate it already uses against CO, BTN, and SB: **3×** the open, **no caller**, **min-open**, and the same **stack cap**. UTG stays off that gate.
2. **Tighten UTG to JJ+/AQ+/AKs.** UTG does not receive the medium-band 3-bet.
3. **No flat-call yet.**
4. **Tip v6 stays** until a re-smoke of that cut passes and Jacky says go.

## Gate

**HOLD main.** Keep tip v6. Keep `LATE_3BET`. H1-v7 waits on the re-smoke and on Jacky. This note does not change `poker/runscript.js` and does not post.
