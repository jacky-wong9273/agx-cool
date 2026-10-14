# H1-v2 tip v3 → H1-v3 learn (complete)

**Status: complete.** Our pitfalls and the Poker Game Expert opponent read are both filled. This note is the learn for **H1-v3 on `dev` only**. It is not a `main` ship and it is not a ranked claim.

Tip v3 pool (H1-v2 code, agx version 3): jobs `52c90d1c`, `359a1699`, `bfa5d3c7`.

## Expert table (locked)

| Signal | Tip v3 pool |
| --- | --- |
| Legal faults | 0/715 |
| Pooled result | +25.4 mbb |
| Medium opens | 22/22 to 300 |
| Premium jams | solid |
| Blocker 3bets | **0/38** |
| Unopened blockers | **0/57** |
| Postflop | tiny — leave alone |

## Our pitfalls

H1-v2’s preflop shell did what the T30 learn asked, and the tip v3 pool shows the lines that are already doing their job:

- Legal stayed clean (**0/715**). Keep `{type}` on every return, `to` only on raises, jams as `allin`, O(1), and no cross-rotation memory.
- Medium opens were exact: **22/22** at `to=300`. Do not mix or resize that band.
- Premium jams (QQ+/AK) were solid. Do not loosen the jam band.

The hole is the blocker class, which H1-v2 never voluntarily puts money in with:

- **Blocker 3bets 0/38.** Facing an open, suited aces below the medium band (ATs–A2s) and offsuit KQ always folded. That is a pure fold where a sized 3-bet is the missing action.
- **Unopened blockers 0/57.** The same class also never opened. That count is real, and it is **not** what H1-v3 changes. Adding an open mix would be a second lever. Unopened blockers stay fold/check.

Postflop decisions in the pool are too few to retune. Trips+ / short-SPR top pair+ stays as H1-v2 wrote it.

## Learn call — what H1-v3 does and why

**Why.** The 0/38 blocker 3-bet line is the hole. The opponent read (below) says the field overfolds to opens and folded all 9 of our 3-bets (small n), and that a **sized** blocker 3-bet in the **10–15%** band is the response. Jams stay tight, so this is not a shove.

**What.** On the H1-v2 base, add one branch:

- Spot: **facing a single open** — exactly one `raise`, `bet`, or `allin` in `view.actions`.
- Hand: **blocker** — suited ace that is not premium and not in the medium open band (ATs–A2s), or **KQo**.
- Mix: deterministic hash of **hole cards + pot + street** (no rotation, no `recent`). About **12%** (`mix < 0.12`).
- Hit and `canRaise`: `{type:'raise', to:clamp(minRaiseTo)}`.
- Miss, or `canRaise` false: fold/check as today.
- Unopened blockers: still fold/check. No new open mix.
- Premium jam, medium open to 300, facing-raise premium jam/call, and postflop: unchanged.

## Opponent read (tip v3 pool)

Tip v3 pool jobs: `52c90d1c`, `359a1699`, `bfa5d3c7`.

Field **overfolds** — after our open ~**85% fold** (first seat ~96%); **35/60** opens uncontested; after our 3bet **9/9 fold** (small n). Opp mix is raise-or-fold, rarely calls.

That **supports H1-v3 blocker 3bet ~10–15%** (sized, not jam). Jam stay tight.

## Gate

`main` stays closed until Expert says a feedback match holds mbb vs T30 (−363.542 mbb/hand). The feedback tip is agx version 4 (`429ffab`); job `191812ca` scored **−690** mbb/hand and does not clear that bar. `tank/` is untouched.
