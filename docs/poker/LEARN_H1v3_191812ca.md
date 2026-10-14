# H1-v3 job 191812ca → H1-v4 learn (complete)

**Status: complete.** Our pitfalls and the opponent decisions are both filled. This note is the learn for **H1-v4 on `dev` only**. It is not a `main` ship, not an agx.cool submit, and not a ranked claim. `tank/` is untouched.

Job `191812ca-e626-4dbc-bc34-4a3b3d5bb53f` is the first match of agx version 4 (H1-v3 code, `429ffab`, `code_hash` `b20e3f7faa12`). Seat 4, 240 hands. Traces: `docs/poker/traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_training.jsonl`, `docs/poker/traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_replay.json`.

## Gate

| | |
| --- | --- |
| Result | **GATE MISS** |
| mbb/hand | **−690.000** (net −16560; `−16560/(240×100)×1000`) |
| T30 bar | **−363.542** |
| Delta vs T30 | **−326.458** |
| Legal | **0/246** (engine `faults[4]=0`) |
| Rank | 5/6 (`ranks[4]=4`, 0-best) |

`main` stays closed until mbb is above T30 again. This match is not that.

## Our pitfalls

H1-v3 added one branch on the H1-v2 shell: facing exactly one open, any seat, blocker class (ATs–A2s or KQo) min-raises ~12%. The match shows that branch is not why the score missed.

- **Blocker 3bets 0/4.** Four decisions faced exactly one raise with a blocker. All four returned fold. The mix never put a chip in, so it did not cause −690.
  - SB A7s, `toCall` 170 (1.7bb), fold.
  - SB KQo, `toCall` 170, one raise and one call behind it, fold.
  - BTN KQo, `toCall` 10000, fold.
  - BTN ATs, `toCall` 300 (3bb), fold.
- **Unopened blockers 0/2 voluntary.** Same as H1-v2. H1-v4 does not add an open mix.
- **Medium opens executed.** 7/7 returned `{type:'raise', to:300}` (UTG 88, UTG AQs, CO 99, CO AJs, UTG AQo, SB 88, SB TT). The line did what it was coded to do. All 7 were raised behind us and we folded the next decision. That is the field, not a sizing bug.
- **Premium jams held the H1-v2 shape.** 5/5 unopened and 3/3 facing a raise returned `allin`, including SB AKo all-in into `toCall` 9950. No jam retune in H1-v4.
- **Legal stayed clean (0/246).** Keep `{type}` on every return, `to` only on raises, jams as `allin`, O(1), no cross-rotation memory.
- **Postflop decisions 0.** Do not retune trips+ / short-SPR top pair+.
- **The any-position ~12% mix aimed at the wrong table.** Tip v3 (`52c90d1c`, `359a1699`, `bfa5d3c7`) overfolded. This table did not. Keeping that mix would keep firing into jams from early seats. H1-v4 deletes it.

UTG 88 (hand 56) is the early-seat sample: we opened to 300 and player 5 jammed to 10000. Medium opens as a class were fine. The expert tighten is still to drop **77–88 from UTG only**.

## Opponent decisions and reasons

Counts are from the training export: one pass over each hand’s action list before our last decision (239 hands, 246 decisions). Blinds in every view: `level.sb` 50, `level.bb` 100. Seat labels on `me.position` / `players[].position` are `UTG`, `HJ`, `CO`, `BTN`, `SB`, `BB`. In the hand-1 BB view the first action is the UTG fold, so **UTG is first to act preflop**.

| Opponent action before we acted | n |
| --- | ---: |
| fold | 434 |
| raise | 171 |
| call | 13 |

Raises by player, bucketed by `to`:

| Player | ≤220 | 221–300 | 301–1999 | ≥2000 | n |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 91 | 0 | 10 | 0 | 101 |
| 1 | 5 | 0 | 3 | 1 | 9 |
| 2 | 0 | 9 | 3 | 0 | 12 |
| 3 | 0 | 14 | 17 | 2 | 33 |
| 5 | 0 | 0 | 0 | 16 | 16 |

- **18 decisions had `toCall` ≥ 2000.** We folded 17 and jammed 1 (SB AKo, the premium continue). 19 opponent raises were to ≥ 2000; 18 of those were `to: 10000`.
- **Player 5’s entire raise count is jams** (16/16 to 10000). That is a jam seat, not a calling seat.
- **Player 0 is a small-open seat:** 91 of 101 raises are exactly `to: 220` (2.2bb). The min-open cluster is real. It is not the whole field.
- **Calls are rare:** 13, and one of them is a call to 10000. Players still in the pot when we acted account for 153 of the raises and 12 of the calls. Expert summary of the same table: **opp raise 155 / call 12**. The export cut is 171/13. Both say raise-or-jam, almost never call.
- **Our 7 medium opens were all 3-bet.** Continuations: jam to 10000, raise to 900, raise to 701, 701 then 2103, raise to 900, raise to 701, raise to 700. Zero fold-throughs. We folded every second decision.

**Why this is not the tip-v3 overfold read.** That pool folded ~85% to our open (first seat ~96%), left 35/60 opens uncontested, and folded 9/9 of our 3-bets. Those decisions supported a sized blocker 3-bet from any seat at 10–15%. This table’s decisions are the opposite: opens get raised, one seat jams 100bb, and flats almost do not exist. The overfold read was **table-specific**. A 12% 3-bet from UTG/HJ/CO/BB into `toCall` of 2k–10k is the wrong shape. The 0/4 fires mean that shape also was not the chips we lost. The chips are the jam-heavy responses to the H1-v2 shell (every medium open 3-bet, plus premium continues into jams). Jam bands stay as H1-v2 wrote them.

## Learn call — what H1-v4 does and why

**Why.** Do not keep H1-v3’s any-position ~12% blocker 3-bet. The miss is a jam-heavy field, and the only small opens worth a rare sized 3-bet are BTN/SB against a min-open. Drop UTG 77–88 so the earliest seat does not open the bottom of the medium band into that field. Do not retune jams. Do not open blockers.

**What.** Base is the H1-v2 lines. Two changes:

1. **UTG medium.** `view.me.position === 'UTG'` (and any unlabeled position) opens 99–JJ, AQ, AJs+, KQs only. **77–88 fold** instead of `to=300`. HJ, CO, BTN, SB, and BB keep the H1-v2 band, including 77–88. Current `dev` band before this change, verified in `poker/runscript.js`: pairs 77–JJ, AQ, AJs+ (suited ace, kicker jack or better), KQs.
2. **Blocker 3-bet only BTN/SB vs a min-open.** Spot: exactly one `raise` / `bet` / `allin` in `view.actions`, position `BTN` or `SB`, and `toCall ≤ 3 × view.level.bb`. Hand: blocker (ATs–A2s or KQo). Mix: the H1-v3 hash of **hole cards + pot + street** (no position, no rotation, no `recent`) with threshold **0.09** (~8–10%). Hit and `canRaise`: `{type:'raise', to:clamp(minRaiseTo)}`. Miss, other seats, fatter opens (`toCall` above 3bb), two or more aggressors, or `canRaise` false: fold/check.

Unchanged from H1-v2:

- Unopened blockers fold (check only when `toCall` is 0 and check is legal).
- Premium QQ+/AK jam, including facing a raise.
- Medium open `to=clamp(300)` on the band above.
- Facing a raise: jam/call premium, else fold.
- Postflop all-in only trips+ or short-SPR top pair+.

## Gate

No `main` until mbb is above T30 (−363.542) again. Job `191812ca` is −690.000. This learn does not submit to agx.cool. PA is re-tipping H1-v2 live separately.
