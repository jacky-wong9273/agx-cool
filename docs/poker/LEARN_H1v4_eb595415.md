# H1-v4 job eb595415 → H1-v5 learn (complete)

**Status: complete.** The Poker Game Expert opponent-read (2026-10-14, `williams-private-relabel-v1`) is filled. This note is the learn for **H1-v5 next on `dev`**. It is not a `main` ship and it is not a ranked claim. Decision: **HOLD main**. Tip version 5 stays. `tank/` is untouched. `poker/runscript.js` is not changed by this note.

Job `eb595415-af4f-4c33-a89b-7ad59835fad4` is the first match of agx version 5 (H1-v4 code from `4003acc`, `code_hash` `4a0008f6fca3`). Seat 0, 240 hands. Traces already on the repo via PR #14: `docs/poker/traces/2026-10-14_eb595415-af4f-4c33-a89b-7ad59835fad4_training.jsonl`, `docs/poker/traces/2026-10-14_eb595415-af4f-4c33-a89b-7ad59835fad4_replay.json`.

## Gate

| | |
| --- | --- |
| Result | **HOLD main** |
| mbb/hand | **−157.500** (net −3780; `−3780/(240×100)×1000`; engine `scores[0]=-157.5`) |
| T30 bar | **−363.542** |
| Delta vs T30 | **+206.042** |
| H1-v3 (job `191812ca`) | **−690** |
| Delta vs H1-v3 | **+532.5** |
| Legal | **0/252** (engine `faults[0]=0`) |
| Rank | 6/6 (`ranks[0]=5`, 0-best) |

Tip v5 **stays**. This match clears T30 and the H1-v3 bleed is fixed. The preferred bar and rank #1 are not met, so `main` stays closed.

## Expert opponent-read

Source: Poker Game Expert, 2026-10-14, label `williams-private-relabel-v1`. Same job: `eb595415-af4f-4c33-a89b-7ad59835fad4`.

| Signal | Job `eb595415` |
| --- | --- |
| Fold to our opens | **~87%** — overfold still true |
| Steal | **13/18** |
| Blocker mix | **ice-cold** — 1× KQo 3bet; folded Axs/Kxs/Qxs |
| Aggression | **6 raise + 3 allin / 252** acts |

Trace counts already logged in `docs/poker/REPORT.md` agree with that read: returned fold 226, check 17, raise 6, allin 3. Medium opens **5/5** at `to=300`. Facing one min-open, BTN/SB blocker min-raises **1/4** (BTN KQo to 400; three SB blockers folded). Premium jams 1/1 unopened and 1/1 facing a raise. Trace had **0** UTG or unlabeled 77–88 decisions.

## Our pitfalls

H1-v4 did what the H1-v3 learn asked. UTG dropped 77–88. The blocker 3bet was restricted to BTN/SB versus a min-open at ~9%. The match shows that shell is legal, and that it is too cold for a table that still overfolds.

- **Legal stayed clean (0/252).** Keep `{type}` on every return, `to` only on raises, jams as `allin`, O(1), and no cross-rotation memory.
- **The ~9% late blocker mix almost never put a chip in.** One KQo 3bet. Axs, Kxs, and Qxs folded. Ice-cold is the hole. It is not a reason to delete the branch, and it is not a reason to move the mix back to early seats.
- **Opens are too narrow for an overfolding field.** ~87% fold to our opens, and 13/18 steals, say late position is leaving folds on the table. CO and BTN are the seats to widen. UTG stays tight (77–88 still fold).
- **Aggression is thin.** 6 raise + 3 allin out of 252 acts. That is the under-aggression the next cut warms. It is not a return to T30’s ~19% shove.
- **Premium jams held their shape.** QQ+/AK jam purity stays. Do not loosen the jam band to harvest the folds.

The H1-v3 table (`191812ca`) was jam-heavy and the tip-v3 overfold read did not apply there. This table is the other way around: overfold is true again. H1-v4’s tighten fixed the bleed (+532.5 vs −690). It does not harvest the folds this field is giving.

## Learn call — what H1-v5 does and why

**Why.** Tip v5 clears T30 (+206.042) and repairs the H1-v3 bleed (+532.5), so it stays the live tip. Rank 6/6 means the preferred bar is not met, so **HOLD main**. The expert read says the field still overfolds. The response is more late, sized aggression: warm the late blocker 3bet frequency and widen CO/BTN opens so those folds get harvested. Keep QQ+/AK jam purity.

**What.** Next cut on `dev` only. Not coded in this note, and not a submit.

1. **Warm the late blocker 3bet frequency.** The H1-v4 mix (~9%, BTN/SB vs a min-open, ATs–A2s or KQo) fired once (KQo to 400) and folded the rest of that class, including Axs/Kxs/Qxs. Raise that late frequency so the mix is no longer ice-cold. Keep it a sized min-raise, not a jam, and keep it off early seats.
2. **Widen CO/BTN opens.** Harvest the ~87% fold-to-open and the 13/18 steal. Early seats stay as H1-v4 wrote them (UTG still drops 77–88).
3. **Keep QQ+/AK jam purity.** Do not add speculative 100bb jams. The 3 all-ins in 252 acts stay the premium shape.

Until that cut lands, tip version 5 remains the live feedback tip. Git `main` stays T30.

## Gate

**HOLD main.** Tip v5 stays because this match clears T30 (−157.500 vs −363.542) and the H1-v3 bleed is fixed (+532.5). Preferred bar and rank #1 are not met (rank 6/6). No `main` merge from this note. `tank/` is untouched.
