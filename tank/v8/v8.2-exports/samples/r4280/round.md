# Round 4280 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.510e-04. entropy 0.0061.

Partition: 5 6 2 1 / 4 3 7 0

PPO: 0:0.006 1:-0.047 2:-0.042 3:0.020 4:0.504 5:-0.145 6:0.002 7:1.232

Reward terms, mean per network seat: dense +2.38, taken_out -33.69, place -12.50, idle -4.44, star_denied -0.75, total -49.00, idle windows 8.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 900523611  ended tick 1200

5/shield P1 10 (k2 s0 L2 d1) | 6/boost P2 6 (k0 s0 L3 d0) | 2/pierce P4 5 (k1 s0 L1 d2) | 1/boost P3 6 (k0 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 14 | 10.45 |
| 1 | 6 net 6 free | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 4 | -23.00 |
| 2 | 2 net 2 locked | pierce | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 0 | False | 7 | -85.01 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 19 | -29.50 |

Highlights:
- t600 died bot 5 (seat 0) lives left 2
- t600 kill bot 2 (seat 2) → bot 5 (seat 0)
- t944 died bot 2 (seat 2) lives left 2
- t944 kill bot 5 (seat 0) → bot 2 (seat 2)
- t1185 died bot 2 (seat 2) lives left 1
- t1185 kill bot 5 (seat 0) → bot 2 (seat 2)

## Match 2  seed 629650816  ended tick 1200

4/shield P4 5 (k1 s0 L1 d2) | 3/cloak P1 19 (k1 s5 L3 d0) | 7/shield P2 9 (k1 s2 L1 d2) | 0/shield P3 7 (k1 s1 L1 d2)

m2 tally  kills=4 deaths=6 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 2 | 2 | True | 13 | -137.19 |
| 1 | 3 net 3 locked | cloak | P1 | 19 | 1 | 5 | 3 | 0 | 0 | 1 | True | 4 | 59.25 |
| 2 | 7 net 7 free | shield | P2 | 9 | 1 | 2 | 1 | 2 | 0 | 2 | True | 4 | -67.00 |
| 3 | 0 net 0 locked | shield | P3 | 7 | 1 | 1 | 1 | 2 | 0 | 1 | True | 6 | -119.99 |

Highlights:
- t160 star bot 0 (seat 3)
- t266 star bot 3 (seat 1)
- t309 star bot 7 (seat 2)
- t351 died bot 7 (seat 2) lives left 2
- t351 kill bot 3 (seat 1) → bot 7 (seat 2)
- t444 died bot 0 (seat 3) lives left 2
- t444 kill bot 4 (seat 0) → bot 0 (seat 3)
- t448 died bot 4 (seat 0) lives left 2 (own_bomb)
- t515 star bot 7 (seat 2)
- t564 star bot 3 (seat 1)
- t647 died bot 0 (seat 3) lives left 1
- t647 kill bot 7 (seat 2) → bot 0 (seat 3)
- t727 star bot 3 (seat 1)
- t825 died bot 4 (seat 0) lives left 1 (own_bomb)
- t892 died bot 7 (seat 2) lives left 1
- t892 kill bot 0 (seat 3) → bot 7 (seat 2)
- t1170 star bot 3 (seat 1)
- t1200 star bot 3 (seat 1)
