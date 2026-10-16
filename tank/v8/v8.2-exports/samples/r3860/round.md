# Round 3860 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.078e-04. entropy 0.0065.

Partition: 7 3 1 6 / 5 2 4 0

PPO: 0:-0.067 1:-0.119 2:0.004 3:-0.040 4:-0.027 5:0.023 6:0.072 7:0.053

Reward terms, mean per network seat: dense +1.38, taken_out -4.44, place -12.50, idle -6.38, star_denied -0.66, total -22.60, idle windows 12.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 403924268  ended tick 1200

7/pierce P2 6 (k0 s0 L3 d0) | 3/cloak P1 12 (k0 s3 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | -47.08 |
| 1 | 3 net 3 locked | cloak | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 1 | True | 4 | 53.00 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 20 | -45.08 |
| 3 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 13 | -41.58 |

Highlights:
- t400 star bot 3 (seat 1)
- t476 star bot 3 (seat 1)
- t523 star bot 3 (seat 1)

## Match 2  seed 122643180  ended tick 1200

5/shield P1 14 (k0 s4 L3 d0) | 2/pierce P2 7 (k1 s0 L2 d1) | 4/shield P3 7 (k1 s0 L2 d1) | 0/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 3 | True | 2 | 57.00 |
| 1 | 2 net 2 locked | pierce | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 10 | -52.13 |
| 2 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 10 | -33.39 |
| 3 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 19 | -71.50 |

Highlights:
- t288 star bot 5 (seat 0)
- t300 star bot 5 (seat 0)
- t365 star bot 5 (seat 0)
- t479 star bot 5 (seat 0)
- t820 died bot 2 (seat 1) lives left 2
- t820 kill bot 4 (seat 2) → bot 2 (seat 1)
- t1106 died bot 4 (seat 2) lives left 2
- t1106 kill bot 2 (seat 1) → bot 4 (seat 2)
