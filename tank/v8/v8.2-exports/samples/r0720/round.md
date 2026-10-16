# Round 720 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.886e-04. entropy 0.0094.

Partition: 7 1 2 6 / 5 3 4 0

PPO: 0:-0.037 1:-0.040 2:-0.011 3:-0.046 4:0.369 5:-0.021 6:-0.312 7:2.290

Reward terms, mean per network seat: dense +1.69, taken_out -42.29, place -12.50, idle -4.44, star_denied -0.56, total -58.11, idle windows 8.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 747721049  ended tick 1200

7/shield P4 7 (k1 s2 L0 d3) | 1/boost P1 14 (k2 s2 L2 d1) | 2/pierce P2 10 (k0 s3 L2 d1) | 6/shield P3 9 (k1 s0 L3 d0)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 7 | 1 | 2 | 0 | 3 | 1 | 0 | False | 2 | -153.18 |
| 1 | 1 net 1 locked | boost | P1 | 14 | 2 | 2 | 2 | 1 | 0 | 1 | True | 5 | 17.77 |
| 2 | 2 net 2 locked | pierce | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 1 | True | 7 | -38.96 |
| 3 | 6 net 6 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 8 | -43.75 |

Highlights:
- t156 star bot 1 (seat 1)
- t277 star bot 1 (seat 1)
- t405 died bot 7 (seat 0) lives left 2
- t405 kill bot 1 (seat 1) → bot 7 (seat 0)
- t559 died bot 2 (seat 2) lives left 2
- t559 kill bot 1 (seat 1) → bot 2 (seat 2)
- t616 died bot 1 (seat 1) lives left 2
- t616 kill bot 7 (seat 0) → bot 1 (seat 1)
- t626 died bot 7 (seat 0) lives left 1 (own_bomb)
- t741 star bot 7 (seat 0)
- t751 star bot 7 (seat 0)
- t1004 died bot 7 (seat 0) lives left 0
- t1004 kill bot 6 (seat 3) → bot 7 (seat 0)
- t1131 star bot 2 (seat 2)
- t1199 star bot 2 (seat 2)
- t1200 star bot 2 (seat 2)

## Match 2  seed 319567069  ended tick 1200

5/shield P1 8 (k2 s0 L1 d2) | 3/cloak P3 4 (k0 s0 L2 d1) | 4/shield P4 4 (k0 s0 L2 d1) | 0/shield P2 7 (k1 s0 L2 d1)

m2 tally  kills=3 deaths=5 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 8 | 2 | 0 | 1 | 2 | 1 | 1 | True | 7 | -24.12 |
| 1 | 3 net 3 locked | cloak | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 22 | -101.06 |
| 2 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 9 | -88.17 |
| 3 | 0 net 0 locked | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 11 | -33.38 |

Highlights:
- t482 died bot 5 (seat 0) lives left 2
- t482 kill bot 0 (seat 3) → bot 5 (seat 0)
- t571 died bot 3 (seat 1) lives left 2
- t571 kill bot 5 (seat 0) → bot 3 (seat 1)
- t710 died bot 5 (seat 0) lives left 1 (own_bomb)
- t724 died bot 4 (seat 2) lives left 2 (own_bomb)
- t795 died bot 0 (seat 3) lives left 2
- t795 kill bot 5 (seat 0) → bot 0 (seat 3)
