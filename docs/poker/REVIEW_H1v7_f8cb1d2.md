# H1-v7 Expert re-smoke — PASS (`f8cb1d2`, PR #31)

**Status: PASS.** Expert re-smoke of commit `f8cb1d2` (`f8cb1d2099521ca3164639eab5e4fba05af89ee9`, draft PR #31) passes. Tip **v6** stays live. Tip H1-v7 only on Jacky go. No `main`. No agx.cool submit. This note does not change `poker/runscript.js`. `tank/` is untouched.

## Spots

- **HJ** medium `LATE_3BET` (77–JJ, AQ, AJs+, KQs) versus a UTG min-open raises to **660**. **AKs still jams first.**
- **BTN, SB, and BB** medium versus an HJ min-open raise to **660** on that same band.
- **UTG** drops 77–TT, AJs, and KQs unopened. **JJ and AQ** open to **300**. **QQ+ and AK** jam.
- A caller in the pot → **0** `LATE_3BET`. A short stack folds (the 3-bet is not a jam). **CO does not 3-bet an HJ open.**

## AD hard-block — PASS

| Check | Result |
| --- | --- |
| HJ medium vs UTG min-open | **54/54** raise to 660 |
| BTN / SB / BB medium vs HJ min-open | **54/54** raise to 660 |
| UTG folds of the dropped hands (77–TT, AJs, KQs) | **32/32** |
| Caller in the pot (`LATE_3BET`) | **0 / 253,800** |
| Illegal | **0** |
| Smoke | **51 PASS / 0 FAIL** |
| Source | **17,947** bytes |

## Cite — `docs/poker/REPORT.md` on `f8cb1d2`

The 2026-10-15 H1-v7 entry in `docs/poker/REPORT.md` on `f8cb1d2` (“H1-v7 HJ 3-bet and tighter UTG”, dev, PR #31, prep) is the local evidence this re-smoke signs off. That entry records smoke **51 PASS / 0 FAIL**, medium-band `LATE_3BET` with a caller **0 / 253,800**, HJ and BTN/SB/BB **54/54** to 660 versus the single min-open, UTG folds **32/32** of 77–TT/AJs/KQs unopened and facing an open, illegal **0** on the replays, and source **17,947** bytes (H1-v6 was 17,404). It left tip v6 live until Expert re-smoke PASS and Jacky go. The re-smoke is now **PASS**. Tip v6 stays. H1-v7 becomes the tip only on Jacky go. This is not a `main` ship.
