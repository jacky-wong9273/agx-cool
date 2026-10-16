# Round 7120 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.720e-04. entropy 0.0036.

Partition: 6 7 0 4 / 3 5 1 2

PPO: 0:-0.022 1:0.078 2:-0.042 3:-0.075 4:0.962 5:-0.096 6:-0.474 7:-0.001

Reward terms, mean per network seat: dense +7.38, taken_out -20.50, place -12.50, idle -3.38, star_denied -2.72, total -31.72, idle windows 6.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 212475430  ended tick 1200

6/shield P1 36 (k0 s15 L3 d0) | 7/shield P2 12 (k2 s0 L3 d0) | 0/shield P4 6 (k0 s2 L1 d2) | 4/shield P3 7 (k1 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 36 | 0 | 15 | 3 | 0 | 0 | 1 | True | 1 | 78.00 |
| 1 | 7 net 7 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 8 | -3.25 |
| 2 | 0 net 0 locked | shield | P4 | 6 | 0 | 2 | 1 | 2 | 0 | 2 | True | 1 | -132.24 |
| 3 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 6 | -92.80 |

Highlights:
- t112 star bot 6 (seat 0)
- t219 died bot 4 (seat 3) lives left 2
- t219 kill bot 7 (seat 1) → bot 4 (seat 3)
- t307 star bot 6 (seat 0)
- t359 star bot 6 (seat 0)
- t360 star bot 0 (seat 2)
- t540 died bot 0 (seat 2) lives left 2
- t540 kill bot 4 (seat 3) → bot 0 (seat 2)
- t551 star bot 6 (seat 0)
- t662 star bot 6 (seat 0)
- t702 star bot 6 (seat 0)
- t745 star bot 6 (seat 0)
- t763 died bot 0 (seat 2) lives left 1
- t763 kill bot 7 (seat 1) → bot 0 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 535378450  ended tick 1200

3/cloak P3 12 (k2 s0 L3 d0) | 5/shield P1 20 (k0 s7 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 2/pierce P2 14 (k0 s5 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 20 | -48.00 |
| 1 | 5 net 5 free | shield | P1 | 20 | 0 | 7 | 3 | 0 | 0 | 1 | True | 3 | 60.25 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 13 | -93.80 |
| 3 | 2 net 2 locked | pierce | P2 | 14 | 0 | 5 | 2 | 1 | 0 | 3 | True | 2 | -21.88 |

Highlights:
- t265 star bot 2 (seat 3)
- t337 star bot 2 (seat 3)
- t350 star bot 2 (seat 3)
- t408 star bot 5 (seat 1)
- t452 star bot 5 (seat 1)
- t500 star bot 5 (seat 1)
- t573 star bot 2 (seat 3)
- t820 died bot 2 (seat 3) lives left 2
- t820 kill bot 3 (seat 0) → bot 2 (seat 3)
- t827 star bot 5 (seat 1)
- t916 died bot 1 (seat 2) lives left 2
- t916 kill bot 3 (seat 0) → bot 1 (seat 2)
- later star pickups omitted (kept the first 8)
