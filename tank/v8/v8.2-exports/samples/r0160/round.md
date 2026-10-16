# Round 160 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.994e-04. entropy 0.0099.

Partition: 5 6 1 2 / 0 7 4 3

PPO: 0:-0.146 1:-0.072 2:0.002 3:-0.108 4:0.045 5:-1.043 6:-0.335 7:-0.689

Reward terms, mean per network seat: dense +1.31, taken_out -21.97, place -12.50, idle -5.44, star_denied -0.47, total -39.07, idle windows 10.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 918817513  ended tick 1200

5/boost P2 7 (k1 s0 L2 d1) | 6/shield P3 7 (k1 s0 L2 d1) | 1/boost P4 4 (k0 s1 L1 d2) | 2/pierce P1 10 (k2 s0 L2 d1)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | boost | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 16 | -38.94 |
| 1 | 6 net 6 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 1 | 3 | True | 10 | -36.77 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 1 | 1 | 2 | 0 | 0 | False | 5 | -96.85 |
| 3 | 2 net 2 locked | pierce | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 16 | 16.66 |

Highlights:
- t734 died bot 1 (seat 2) lives left 2
- t734 kill bot 2 (seat 3) → bot 1 (seat 2)
- t770 died bot 2 (seat 3) lives left 2
- t770 kill bot 5 (seat 0) → bot 2 (seat 3)
- t1000 star bot 1 (seat 2)
- t1047 died bot 6 (seat 1) lives left 2 (own_bomb)
- t1058 died bot 5 (seat 0) lives left 2
- t1058 kill bot 2 (seat 3) → bot 5 (seat 0)
- t1183 died bot 1 (seat 2) lives left 1
- t1183 kill bot 6 (seat 1) → bot 1 (seat 2)

## Match 2  seed 896119866  ended tick 1200

0/shield P2 8 (k0 s1 L3 d0) | 7/shield P1 11 (k1 s2 L2 d1) | 4/shield P4 4 (k0 s0 L2 d1) | 3/cloak P3 6 (k0 s1 L2 d1)

m2 tally  kills=1 deaths=3 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 7 | -2.25 |
| 1 | 7 net 7 free | shield | P1 | 11 | 1 | 2 | 2 | 1 | 1 | 1 | True | 4 | 11.16 |
| 2 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 22 | -93.39 |
| 3 | 3 net 3 locked | cloak | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 2 | True | 7 | -72.19 |

Highlights:
- t333 star bot 7 (seat 1)
- t406 star bot 7 (seat 1)
- t465 died bot 7 (seat 1) lives left 2 (own_bomb)
- t621 star bot 0 (seat 0)
- t804 died bot 3 (seat 3) lives left 2
- t804 kill bot 7 (seat 1) → bot 3 (seat 3)
- t955 died bot 4 (seat 2) lives left 2 (own_bomb)
- t1167 star bot 3 (seat 3)
