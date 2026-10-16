# Round 2940 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.214e-04. entropy 0.0074.

Partition: 6 4 1 3 / 0 2 7 5

PPO: 0:-0.054 1:-0.119 2:0.000 3:-0.024 4:-0.015 5:-0.015 6:-0.409 7:1.180

Reward terms, mean per network seat: dense +1.75, taken_out -43.11, place -12.50, idle -3.81, star_denied -0.47, total -58.15, idle windows 7.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 467811329  ended tick 1200

6/shield P1 11 (k1 s2 L2 d1) | 4/shield P4 4 (k0 s0 L2 d1) | 1/boost P2 10 (k2 s0 L2 d1) | 3/cloak P3 9 (k1 s2 L1 d2)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 11 | 1 | 2 | 2 | 1 | 1 | 1 | True | 7 | 18.31 |
| 1 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 15 | -89.82 |
| 2 | 1 net 1 locked | boost | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 5 | -41.98 |
| 3 | 3 net 3 locked | cloak | P3 | 9 | 1 | 2 | 1 | 2 | 0 | 2 | True | 4 | -94.51 |

Highlights:
- t286 star bot 6 (seat 0)
- t317 died bot 3 (seat 3) lives left 2
- t317 kill bot 6 (seat 0) → bot 3 (seat 3)
- t404 died bot 1 (seat 2) lives left 2
- t404 kill bot 3 (seat 3) → bot 1 (seat 2)
- t712 died bot 6 (seat 0) lives left 2 (own_bomb)
- t850 star bot 6 (seat 0)
- t956 died bot 4 (seat 1) lives left 2
- t956 kill bot 1 (seat 2) → bot 4 (seat 1)
- t978 star bot 3 (seat 3)
- t1028 star bot 3 (seat 3)
- t1074 died bot 3 (seat 3) lives left 1
- t1074 kill bot 1 (seat 2) → bot 3 (seat 3)

## Match 2  seed 657495655  ended tick 1200

0/shield P2 4 (k0 s0 L2 d1) | 2/pierce P3 4 (k0 s0 L2 d1) | 7/shield P4 2 (k0 s0 L1 d2) | 5/shield P1 16 (k4 s1 L1 d2)

m2 tally  kills=4 deaths=6 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 13 | -72.32 |
| 1 | 2 net 2 locked | pierce | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 5 | -67.88 |
| 2 | 7 net 7 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 11 | -125.07 |
| 3 | 5 net 5 free | shield | P1 | 16 | 4 | 1 | 1 | 2 | 2 | 3 | True | 1 | 8.10 |

Highlights:
- t360 died bot 0 (seat 0) lives left 2
- t360 kill bot 5 (seat 3) → bot 0 (seat 0)
- t378 died bot 2 (seat 1) lives left 2
- t378 kill bot 5 (seat 3) → bot 2 (seat 1)
- t487 died bot 7 (seat 2) lives left 2
- t487 kill bot 5 (seat 3) → bot 7 (seat 2)
- t531 died bot 5 (seat 3) lives left 2 (own_bomb)
- t1004 died bot 7 (seat 2) lives left 1
- t1004 kill bot 5 (seat 3) → bot 7 (seat 2)
- t1040 died bot 5 (seat 3) lives left 1 (own_bomb)
- t1152 star bot 5 (seat 3)
