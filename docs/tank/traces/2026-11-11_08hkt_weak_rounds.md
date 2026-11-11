# 2026-11-11 08:00 HKT weak rounds

Decision **KEEP**. Fresh n=97 rates 2230 against refit v7 2090 (s=950). The one-sided 90% lower bound of (v7 − fresh) is −480 on seed 7 and −530 on seed 11. Rule B does not fire. TESTv6 is PASS and MAIN-eligible. The reverse bounds are −30 and +10, so this is not a live improvement. No tip. No new design.

The count below is the strict cell: first death, tick under 400, hp 1, shieldHp 0, stars 0, Chebyshev distance to the floored center at most 4. Training bodies are not stored. The match rows carry the death snapshot.

## Place

MAIN places are 21 / 27 / 22 / 27. Mean place 2.567 (249/97).

| Place | n | Mean stars | First-death tick | Early-naked | Mean opponent rating |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 21 | 193/21 = 9.190 | 423.250 on 20 | 2 | 2299.91 |
| 2 | 27 | 176/27 = 6.519 | 295.840 on 25 | 6 | 2316.34 |
| 3 | 22 | 92/22 = 4.182 | 274.545 on 22 | 6 | 2307.48 |
| 4 | 27 | 68/27 = 2.519 | 245.593 on 27 | 11 | 2325.16 |

Three MAIN matches never died: `80f1b3fa` (place 2, 7 stars), `93ce6cd9` (place 2, 6 stars), `501495f9` (place 1, 5 stars). The place-1 tick mean is the other 20.

TEST places are 22 / 28 / 28 / 19. Mean place 2.454 (238/97). Place 4 mean stars 2.263 on 19, place 1 7.955 on 22. Place 4 first-death tick 268.368 on 19, place 1 352.864 on 22. One TEST match never died: `f1549bb8` (place 2, 7 stars).

Place-4 opponents are not a different field. MAIN place 4 averages 2325.16 against place 1 at 2299.91. TEST place 4 averages 2411.83 against place 1 at 2397.02. The star gap is about 6.7 on MAIN and 5.7 on TEST. A 25-point opponent gap does not account for it.

## Strict early-naked deaths

MAIN 25/97. `skillCd` runs from 14 to 91 (sum 1331, mean 53.24) and is never 0. `shieldHp` is 0. Commands: turn go 9, fire 6, go 5, turn turn go 4, aim 1. Nearest rival is 1 on 13, 2 on 4, 3 on 5, and absent on 3. Lined at Chebyshev 1 is 0 on 12, 1 on 12, and 2 on 1. Incoming shells are false on 20 and true on 5. Place 4 holds 11 of the 25. Place 1 holds 2.

TEST 10/97. `skillCd` runs from 21 to 108 (sum 590, mean 59) and is never 0. Commands: aim fire 3, turn turn go 2, fire 2, go 1, aim 1, turn go 1. Nearest rival is 1 on 5, 2 on 4, and 4 on 1. Lined at Chebyshev 1 is 5 and not lined at 1 is 5. Incoming is true on 4. Place 4 holds 6 of the 10.

The same geometry on a decision, not only at the first death: MAIN has 396 visits and 28 are followed by a death increment. TEST has 226 visits and 14 are followed by a death increment. Three MAIN matches and four TEST matches die twice from that geometry. The later MAIN deaths are `skillCd` 32 (`950a141c`, tick 398), 82 (`5e765959`, tick 273), and 102 (`7904b3ab`, tick 365). The later TEST deaths are `skillCd` 20, 81, 1, and 67. The `skillCd` 1 death is `2817c1fa` at tick 391, after an earlier death at `skillCd` 23. Every one of those later values is still above 0. None of them is a ready cast, and none of them is the first death.

`skillCd` 0 visits inside the geometry: MAIN 23, TEST 21, and none of them die on the next decision. MAIN issues a skill command on 8 of the 23. TEST issues a skill command on 6 of the 21. The other ready visits aim, turn, go, or fire, and the next decision is still alive. A ready cast is not where these deaths happen. Failing to cast while ready also does not die on the next decision.

Inside `skillCd` > 0 the deaths are mixed, and the same cells mostly survive. On MAIN, lined-at-1 visits that live are 51 and lined-at-1 visits that die are 14. Incoming visits that live are 9 and incoming visits that die are 5. There is no command, line, or incoming cell in which the deaths sit on one side and the survivals sit on the other.

Starred center cooldown deaths, same tick and shield conditions after at least one star, are 36/97 on MAIN and 38/97 on TEST. None of those have `skillCd` 0. Commands are turn, go, aim, and fire, plus one MAIN `wait wait`. That is the same cooldown family with a star already banked. It is not a separate contrast.

Four shared matches are not a paired result. `b6a62121` is the only one with a TEST early-naked death (place 4, 0 stars). MAIN in that match is place 2, 8 stars, not early-naked. The other three shared matches are not early-naked on either side.

## Opponent faults that are not ours

Decision-fault rows are 0 on every export. Our outcome-fault count is 0 on every export. These arrays are nonzero because an opponent's seat is nonzero:

- MAIN `09b34089` place 4, seat 1, faults `[0, 0, 6, 0]`. Seat 2 is the opponent. This job was already noted at 00hkt and is inside this window.
- MAIN `cd6fc43e` place 1, seat 2, faults `[0, 50, 0, 0]`.
- MAIN `0e846c70` place 2, seat 3, faults `[36, 0, 0, 0]`.
- MAIN `243c0ecd` place 4, seat 0, faults `[0, 39, 59, 0]`.
- TEST `dc2db655` place 4, seat 2, faults `[0, 23, 0, 0]`.
- TEST `881f638b` place 4, seat 3, faults `[12, 0, 0, 0]`.
- TEST `37849b57` place 4, seat 0, faults `[0, 0, 16, 0]`.
- TEST `8be4414d` place 2, seat 2, faults `[0, 13, 0, 0]`.

## After the freeze, not in the 25 or the 10

Nine later MAIN jobs and nine later TEST jobs hash to the live files, speech matches, decision faults are 0, and our outcome faults are 0. They are not in the bootstrap. One of them is a strict early-naked death and is not in the 25: MAIN `af2e726c` place 3, tick of the first death with `skillCd` 56. The other 17 are not strict early-naked deaths.

## What stays closed

`bankedCdLeave` (sc47, PR #192, place H, lower bound +0.37685), `earlyCdHold` (sc48, PR #195, place H, lower bound +0.09862), `nakedCdNoFire` (sc49, PR #196, place H, delta +0.04370, lower bound +0.03512), and `earlyCdLineAvoid` (sc50, PR #198, place H, delta +0.01451, lower bound +0.00386, reroute 50367, leave 0, hold 0, fire skips 0) stay closed. Do not restack them. `oneCast` 0 is I (sc46, #191). `turnAware` 0 is H (sc44). The earlier cast, terrain, and sc6–sc36 stops stay as already recorded. `dodge` 0 is already the live TEST candidate (sc45, #188, tipped by #190). Aimed-line sc39–sc42, `repairSteps` 8→4, and `retreatR` alone stay unisolable.

The platform move is a real signal and it is not a rollback. From the 00hkt close (rank 139, rating 2344.79, gap 1381.09) to this close (rank 148, rating 2287.96, fifth `時來運到` at 3691.54, gap 1403.58), rank moved 9 places further from fifth and the rating fell 56.83. The gap widened by 22.49. Rule B is the rollback test. It did not fire. The Bradley-Terry point 2230 is not the platform rating 2287.96.

## Expert ask

Measured here: 25/97 MAIN and 10/97 TEST strict early-naked first deaths, all with `skillCd` above 0. Ready-cast visits in the same geometry, 23 and 21, do not die on the next decision, and most of them do not cast. Death commands, lined-at-1, and incoming each have a larger survival count in the same state. Place 4 still finishes short of stars against nearly the same opponents. Official traces plus the sc50 H did not isolate one clean contrast, and this window does not either.

Question for Tank Expert: among the `skillCd` > 0 early-naked visits, is there one predicate — one command class, one line condition, or one incoming condition — that separates those deaths from the larger set of visits that do not die, on both MAIN sc1 and TEST sc45, without restacking hold, no-fire, line-avoid, or leave? If that split stays mixed, sc51 stays parked. No DESIGN is opened here, and no new confirmatory stream is reserved.
