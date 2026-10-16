# Round 5240 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.162e-04. entropy 0.0053.

Partition: 1 2 7 0 / 3 6 4 5

PPO: 0:-0.008 1:0.020 2:0.055 3:-0.041 4:0.020 5:-0.404 6:-0.031 7:-0.093

Reward terms, mean per network seat: dense +2.50, taken_out -21.01, place -12.50, idle -3.06, star_denied -0.66, total -34.73, idle windows 6.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 619607409  ended tick 1200

1/boost P1 13 (k1 s4 L1 d2) | 2/pierce P3 9 (k1 s0 L3 d0) | 7/shield P4 7 (k1 s0 L2 d1) | 0/shield P2 11 (k1 s2 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 13 | 1 | 4 | 1 | 2 | 0 | 3 | True | 7 | -4.60 |
| 1 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 8 | -43.50 |
| 2 | 7 net 7 free | shield | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 0 | False | 4 | -64.08 |
| 3 | 0 net 0 locked | shield | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 1 | True | 1 | -33.59 |

Highlights:
- t311 star bot 1 (seat 0)
- t330 died bot 1 (seat 0) lives left 2
- t330 kill bot 0 (seat 3) → bot 1 (seat 0)
- t492 star bot 1 (seat 0)
- t501 star bot 1 (seat 0)
- t523 star bot 0 (seat 3)
- t550 star bot 1 (seat 0)
- t599 died bot 0 (seat 3) lives left 2
- t599 kill bot 7 (seat 2) → bot 0 (seat 3)
- t814 star bot 0 (seat 3)
- t1029 died bot 1 (seat 0) lives left 1
- t1029 kill bot 2 (seat 1) → bot 1 (seat 0)
- t1178 died bot 7 (seat 2) lives left 2
- t1178 kill bot 1 (seat 0) → bot 7 (seat 2)

## Match 2  seed 194761249  ended tick 1200

3/cloak P2 8 (k0 s1 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 4/shield P4 0 (k0 s0 L0 d3) | 5/shield P1 15 (k3 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 5 | -1.00 |
| 1 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 15 | -48.75 |
| 2 | 4 net 4 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 5 | -138.06 |
| 3 | 5 net 5 free | shield | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 1 | True | 4 | 55.75 |

Highlights:
- t313 died bot 4 (seat 2) lives left 2
- t313 kill bot 5 (seat 3) → bot 4 (seat 2)
- t733 star bot 3 (seat 0)
- t988 died bot 4 (seat 2) lives left 1
- t988 kill bot 5 (seat 3) → bot 4 (seat 2)
- t1099 died bot 4 (seat 2) lives left 0
- t1099 kill bot 5 (seat 3) → bot 4 (seat 2)
