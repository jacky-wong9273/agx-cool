# 2026-11-11 16:00 HKT — first MAIN sc45 version 9 window

Collection closed for the bootstrap at 2026-11-11T08:00:09.424070Z (16:00 HKT). The board was frozen at 2026-11-11T08:37:27.216391Z (16:37 HKT). Later succeeded jobs were hashed through 2026-11-11T09:05:07.186687Z (17:05 HKT) and left outside the bootstrap. Training bodies stayed out of git.

Places and stars below are the export seat in `2026-11-11_16hkt_sc45_matches.jsonl`. That file matches the rate mean place of 170/76. A seat flag on two jobs disagrees with the export seat, so place totals taken from that flag are not used here.

## Fresh window

76 jobs, `ce497e76-c342-44f6-bb82-b3a3fc6e3b4c` (2026-11-11T01:45:03.704816Z) through `3fc982a4-b991-4b38-9bdb-fa2a0bd15ae8` (2026-11-11T08:00:09.424070Z). Source `15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9`, speech `sc45`, version id `03231d23-ffa2-44e5-bf8b-d2dca5f4105e`. Decision faults 0. Our outcome faults 0. One opponent-only fault array, job `d12d6906` place 3 seat 1 faults `[0, 0, 0, 12]`, is not our outcome fault.

Places 26 / 19 / 18 / 13. Mean place 2.236842105263158.

| Place | n | Stars | Stars / match | Mean first-death tick | Early-naked first deaths | Mean opponent rating |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 26 | 217 | 8.346 | 409.4 on 25 | 3 | 2391.54 |
| 2 | 19 | 126 | 6.632 | 331.5 on 18 | 2 | 2401.25 |
| 3 | 18 | 84 | 4.667 | 261.8 on 18 | 2 | 2429.68 |
| 4 | 13 | 29 | 2.231 | 219.5 on 13 | 7 | 2448.09 |

`c6a6c5fa` (place 2, 7 stars) and `1fd67771` (place 1, 4 stars) never died. Place 4 faces a field about 56 rating points stronger than place 1. That gap does not account for a 6.1 star gap. Endings are `time_limit` 46 and `last_standing` 30. The longest succeeded gap is 309 seconds, `1ccea965` to `9f78f9ee`. No gap is over 360 seconds.

Pickups, counted from events and agreeing with the final star totals:

| Place | Star | Repair | Ammo | Rejected fire | n |
| --- | --- | --- | --- | --- | --- |
| 1 | 217 | 39 | 24 | 327 | 26 |
| 2 | 126 | 40 | 18 | 232 | 19 |
| 3 | 84 | 40 | 13 | 236 | 18 |
| 4 | 29 | 17 | 10 | 128 | 13 |

Place 4 takes 17 repair kits on 13 matches (1.31 per match). Place 1 takes 39 on 26 (1.50). Place 4 does not take more kits. Rejected fire commands scale with how long the seat lasts.

## Strict early-naked first deaths

Definition, unchanged: tick < 400, hp 1, shield down, stars 0, Chebyshev distance to floored center (10, 10) at most 4.

14 of 76 (the 08hkt sc1 window was 25/97; the 08hkt TEST sc45 window was 10/97). `skillCd` on these 14 is 20, 34, 42, 43, 50, 54, 55, 55, 64, 84, 90, 91, 103, 104. Sum 889. Mean 63.5. None is 0. Commands: `turn go` 5, `fire` 4, `aim fire` 3, `aim` 1, `turn turn go` 1. Incoming true on 10 and false on 4. A rival lined at Chebyshev 1 on 6, and none on 8. Nearest rival 1 on six deaths, 2 on six, 4 on one, 5 on one. Place 4 holds 7 of the 14.

| Job | Place | Tick | skillCd | Commands | Incoming | Lined ≤ 1 | Nearest |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `f1b7396e` | 3 | 81 | 104 | turn go | false | 1 | 1 |
| `4665bc15` | 1 | 145 | 43 | fire | true | 0 | 2 |
| `c44dca50` | 4 | 155 | 42 | fire | true | 0 | 2 |
| `87ba8c73` | 4 | 103 | 55 | turn go | false | 1 | 1 |
| `5b168d90` | 3 | 276 | 64 | fire | true | 0 | 2 |
| `4d4ecd02` | 2 | 182 | 50 | aim | false | 0 | 4 |
| `c0f4deb8` | 1 | 265 | 90 | turn turn go | true | 1 | 1 |
| `91f54055` | 4 | 86 | 103 | aim fire | true | 0 | 2 |
| `7911c48a` | 4 | 257 | 54 | aim fire | true | 1 | 1 |
| `149b5b90` | 1 | 177 | 55 | turn go | true | 1 | 1 |
| `9f78f9ee` | 4 | 98 | 91 | aim fire | true | 0 | 2 |
| `6e6f959d` | 4 | 290 | 84 | turn go | true | 0 | 5 |
| `fd9b49f1` | 4 | 222 | 20 | turn go | false | 1 | 1 |
| `f9832762` | 2 | 191 | 34 | fire | true | 0 | 2 |

`fd9b49f1` is also on the TEST page. Same bytes, different seat.

The same geometry, counted on every decision and not only the first death: 250 visits. 218 have `skillCd` > 0, and 15 of those die on the next decision (the 14 first deaths plus a later visit on `c44dca50` at tick 321, `skillCd` 67, stars 0, command `aim fire`). 32 visits have `skillCd` 0. None of those 32 die on the next decision. A skill command is issued on 7 of them. Ready cast is not where these MAIN deaths happen.

On the 218 visits with `skillCd` > 0, every command that appears on a death also appears on more survivals:

| Command | Live | Die next |
| --- | --- | --- |
| wait wait | 59 | 0 |
| go | 32 | 0 |
| aim | 31 | 1 |
| aim fire | 26 | 4 |
| turn go | 25 | 5 |
| fire | 18 | 4 |
| turn turn go | 12 | 1 |

Lined at 1: 6 deaths and 29 survivals. Not lined at 1: 9 deaths and 174 survivals. Incoming: 11 deaths and 4 survivals. No incoming shell: 4 deaths and 199 survivals. Both sides of incoming are populated. Nearest rival 1 is 6 deaths and 29 survivals; nearest 2 is 7 and 35; nearest 3 is 0 and 62. No visit with `skillCd` > 0 issues a skill command (203 live, 15 die, all in the no-skill cell). No command, lined-at-1, nearest-rival, or incoming predicate puts the deaths on one side and the survivals on the other.

Starred-center cooldown first deaths, the same cell with stars already above 0 and `skillCd` > 0, are 30 of 76. That is the same family. It is not a new contrast.

## Residual sc1, not sc45 evidence

19 jobs, `5feb0e04-916d-4bfe-91e6-88866650e5db` (2026-11-11T00:10:07.561242Z) through `c3a35b49-ad86-48e4-82ed-7134da97931c` (2026-11-11T01:40:06.761458Z). Source `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`, speech `sc1`, version id `d7d4a927-d205-4c3b-a7f6-eb753309e16d`. `c3a35b49` stayed version 8. Places 4 / 5 / 3 / 7. Mean place 2.6842105263157894. Strict early-naked first deaths 4 of 19. `skillCd` 7, 15, 56, 61. None is 0. Commands `turn go` twice and `turn turn go` twice. Incoming true on 3 and false on 1. Place 4 holds 3 of the 4.

The same geometry on those 19 jobs: 64 visits with `skillCd` > 0, 5 die next; 8 visits with `skillCd` 0, 0 die next, a skill command on 3. Incoming on the `skillCd` > 0 visits: true is 4 deaths and 1 survival; false is 1 death and 58 survivals. The tilt matches this v9 window and is the other way from the 08hkt sc1 window (incoming there was 5 deaths and 9 survivals). The split stays mixed on a small count.

## After the freeze

Thirteen succeeded MAIN jobs through `129a6f8a` at 2026-11-11T09:05:07.186687Z hash to `15409f8c…`, speech `sc45`, faults 0, our outcome faults 0. They are outside the bootstrap. Three of them are strict early-naked deaths, all with `skillCd` above 0: `e9581452` tick 210 `skillCd` 29 command `turn turn go` incoming true; `7c0d78b2` tick 158 `skillCd` 22 command `go` incoming false; `ba8698c4` tick 168 `skillCd` 22 command `turn go` incoming false. `63c27204` dies at tick 169 with `skillCd` 0, command `aim fire`, 2 stars, shield down, Chebyshev 3. Stars are already 2, so it is outside the strict cell. It is one match, after the freeze.

## Shared matches

Five post-tip job ids are on both the MAIN and TEST pages. Both accounts are the same bytes. `f9bb292e`: MAIN seat is place 1 with 10 stars and is outside the strict cell; the TEST seat dies in the strict cell at tick 212 with `skillCd` 0 and command `go`. That is a seat difference inside one match. `fd9b49f1`: MAIN place 4, the `skillCd` 20 death in the table above; TEST place 3 is also an early-naked death. `842e2634` MAIN place 4 / TEST place 1. `6c55a312` MAIN place 2 / TEST place 3. `898a1afd` MAIN place 3 / TEST place 4. None of these is a code contrast.

## Next path

sc51 stays parked. This window does not isolate one clean contrast.

Expert/AD ask, for a later cycle, and not a dig in this PR: among the 218 MAIN sc45 version 9 visits with `skillCd` > 0 inside the early-naked geometry (15 die next, 203 live), is there a predicate other than command class, lined-at-1, nearest rival, or incoming — and other than `bankedCdLeave`, `earlyCdHold`, `nakedCdNoFire`, `earlyCdLineAvoid`, `oneCast`, and `turnAware` — that separates those 15 deaths from those 203 survivals? `dodge` 0 is already live on MAIN and on TEST. Aimed-line sc39–sc42, `repairSteps` 8→4, and `retreatR` alone stay unisolable on this window.

What changed relative to the 08hkt sc1/TEST study: the strict early-naked first-death count on this MAIN window is 14/76, against 25/97 on the last sc1 window and 10/97 on the last TEST sc45 window. `skillCd` is still never 0 on the MAIN deaths in the cell. Incoming is tilted here (11 of 15 deaths have an incoming shell, and 4 of 8 incoming visits survive). The residual 19 sc1 jobs show the same tilt. The 08hkt sc1 window tilted the other way. The tilt is unstable across windows and is present on sc1 as well as on sc45. The split inside the geometry stays mixed.

`repairSteps` 8, which passed offline versus sc1 on stream `78_000_000` and was former TEST version 5, is not the next measurement against current MAIN sc45. Place 4 did not take more repair kits than place 1. This PR does not open that composition.

If the split stays mixed, sc51 stays parked and no confirmatory stream is opened. No DESIGN is opened here. `SEED_REGISTRY.json` was not edited. Stream `86_000_000` was not reserved. Stream `85_000_000` was not reopened. Weight-space editing is out of scope.
