# Round 3660 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.340e-04. entropy 0.0067.

Partition: 5 2 7 3 / 0 1 6 4

PPO: 0:-0.033 1:0.052 2:-0.022 3:0.024 4:-0.054 5:0.504 6:-0.043 7:-0.201

Reward terms, mean per network seat: dense +2.31, taken_out -22.42, place -12.50, idle -5.94, star_denied -0.75, total -39.30, idle windows 11.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 590176010  ended tick 1200

5/shield P4 2 (k0 s0 L1 d2) | 2/pierce P1 10 (k2 s0 L2 d1) | 7/shield P2 9 (k1 s0 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 8 | -122.91 |
| 1 | 2 net 2 locked | pierce | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 6 | 26.76 |
| 2 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 23 | -9.50 |
| 3 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -52.50 |

Highlights:
- t524 died bot 5 (seat 0) lives left 2
- t524 kill bot 2 (seat 1) → bot 5 (seat 0)
- t865 died bot 2 (seat 1) lives left 2
- t865 kill bot 7 (seat 2) → bot 2 (seat 1)
- t1001 died bot 5 (seat 0) lives left 1
- t1001 kill bot 2 (seat 1) → bot 5 (seat 0)

## Match 2  seed 905969744  ended tick 1200

0/shield P2 8 (k0 s3 L1 d2) | 1/boost P4 6 (k0 s0 L3 d0) | 6/shield P3 7 (k1 s0 L2 d1) | 4/shield P1 20 (k2 s5 L2 d1)

m2 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 8 | 0 | 3 | 1 | 2 | 0 | 3 | True | 3 | -42.06 |
| 1 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 21 | -73.00 |
| 2 | 6 net 6 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 6 | -80.41 |
| 3 | 4 net 4 free | shield | P1 | 20 | 2 | 5 | 2 | 1 | 1 | 1 | True | 4 | 39.23 |

Highlights:
- t349 star bot 4 (seat 3)
- t350 star bot 4 (seat 3)
- t419 star bot 4 (seat 3)
- t567 died bot 0 (seat 0) lives left 2
- t567 kill bot 4 (seat 3) → bot 0 (seat 0)
- t618 died bot 6 (seat 2) lives left 2
- t618 kill bot 4 (seat 3) → bot 6 (seat 2)
- t649 star bot 0 (seat 0)
- t650 star bot 0 (seat 0)
- t750 star bot 0 (seat 0)
- t929 died bot 4 (seat 3) lives left 2 (own_bomb)
- t1050 star bot 4 (seat 3)
- t1077 star bot 4 (seat 3)
- t1150 died bot 0 (seat 0) lives left 1
- t1150 kill bot 6 (seat 2) → bot 0 (seat 0)
