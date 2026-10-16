# Round 2520 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.663e-04. entropy 0.0077.

Partition: 4 6 5 3 / 0 7 2 1

PPO: 0:0.024 1:-0.045 2:-0.070 3:0.017 4:0.006 5:-0.324 6:-0.626 7:0.005

Reward terms, mean per network seat: dense +3.00, taken_out -18.17, place -12.50, idle -4.69, star_denied -1.12, total -33.49, idle windows 9.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 553725900  ended tick 1200

4/shield P4 6 (k0 s0 L3 d0) | 6/shield P1 19 (k1 s5 L3 d0) | 5/shield P3 6 (k0 s1 L2 d1) | 3/cloak P2 10 (k0 s2 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 11 | -68.50 |
| 1 | 6 net 6 free | shield | P1 | 19 | 1 | 5 | 3 | 0 | 0 | 2 | True | 10 | 56.75 |
| 2 | 5 net 5 free | shield | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 2 | True | 3 | -56.93 |
| 3 | 3 net 3 locked | cloak | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 20 | -8.00 |

Highlights:
- t213 star bot 5 (seat 2)
- t703 star bot 6 (seat 1)
- t753 star bot 6 (seat 1)
- t852 star bot 6 (seat 1)
- t939 star bot 6 (seat 1)
- t1038 died bot 5 (seat 2) lives left 2
- t1038 kill bot 6 (seat 1) → bot 5 (seat 2)
- t1064 star bot 6 (seat 1)
- t1138 star bot 3 (seat 3)
- t1150 star bot 3 (seat 3)

## Match 2  seed 546316463  ended tick 1200

0/shield P1 13 (k1 s3 L2 d1) | 7/shield P4 3 (k1 s0 L0 d3) | 2/pierce P3 8 (k0 s1 L3 d0) | 1/boost P2 8 (k2 s0 L1 d2)

m2 tally  kills=4 deaths=6 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 13 | 1 | 3 | 2 | 1 | 0 | 1 | True | 3 | 27.26 |
| 1 | 7 net 7 free | shield | P4 | 3 | 1 | 0 | 0 | 3 | 1 | 0 | False | 5 | -118.48 |
| 2 | 2 net 2 locked | pierce | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 16 | -47.25 |
| 3 | 1 net 1 locked | boost | P2 | 8 | 2 | 0 | 1 | 2 | 1 | 3 | True | 7 | -52.73 |

Highlights:
- t156 star bot 2 (seat 2)
- t507 star bot 0 (seat 0)
- t611 died bot 7 (seat 1) lives left 2
- t611 kill bot 1 (seat 3) → bot 7 (seat 1)
- t740 died bot 1 (seat 3) lives left 2
- t740 kill bot 7 (seat 1) → bot 1 (seat 3)
- t813 died bot 0 (seat 0) lives left 2
- t813 kill bot 1 (seat 3) → bot 0 (seat 0)
- t911 star bot 0 (seat 0)
- t923 star bot 0 (seat 0)
- t949 died bot 1 (seat 3) lives left 1 (own_bomb)
- t992 died bot 7 (seat 1) lives left 1 (own_bomb)
- t1196 died bot 7 (seat 1) lives left 0
- t1196 kill bot 0 (seat 0) → bot 7 (seat 1)
