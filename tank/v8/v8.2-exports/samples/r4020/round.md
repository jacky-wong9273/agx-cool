# Round 4020 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.864e-04. entropy 0.0064.

Partition: 2 6 4 3 / 7 0 5 1

PPO: 0:0.065 1:-0.025 2:-0.046 3:-0.012 4:0.009 5:-0.008 6:0.061 7:-0.019

Reward terms, mean per network seat: dense +1.50, taken_out -21.76, place -12.50, idle -4.25, star_denied -0.56, total -37.57, idle windows 8.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 672308390  ended tick 1200

2/pierce P3 5 (k1 s0 L1 d2) | 6/shield P2 6 (k0 s0 L3 d0) | 4/shield P1 13 (k3 s0 L2 d1) | 3/cloak P4 4 (k0 s0 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 1 | True | 3 | -84.89 |
| 1 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 14 | -8.50 |
| 2 | 4 net 4 free | shield | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 3 | True | 4 | 34.67 |
| 3 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 9 | -103.99 |

Highlights:
- t558 died bot 3 (seat 3) lives left 2
- t558 kill bot 4 (seat 2) → bot 3 (seat 3)
- t738 died bot 2 (seat 0) lives left 2
- t738 kill bot 4 (seat 2) → bot 2 (seat 0)
- t932 died bot 4 (seat 2) lives left 2
- t932 kill bot 2 (seat 0) → bot 4 (seat 2)
- t1069 died bot 2 (seat 0) lives left 1
- t1069 kill bot 4 (seat 2) → bot 2 (seat 0)

## Match 2  seed 704548782  ended tick 1200

7/shield P1 17 (k1 s4 L3 d0) | 0/shield P4 2 (k0 s0 L1 d2) | 5/shield P2 8 (k0 s2 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=3 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 2 | True | 2 | 59.00 |
| 1 | 0 net 0 locked | shield | P4 | 2 | 0 | 0 | 1 | 2 | 2 | 3 | True | 7 | -102.67 |
| 2 | 5 net 5 free | shield | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 6 | -40.16 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 23 | -54.00 |

Highlights:
- t451 star bot 7 (seat 0)
- t553 died bot 5 (seat 2) lives left 2
- t553 kill bot 7 (seat 0) → bot 5 (seat 2)
- t790 star bot 7 (seat 0)
- t803 star bot 7 (seat 0)
- t808 star bot 5 (seat 2)
- t812 died bot 0 (seat 1) lives left 2 (own_bomb)
- t870 star bot 5 (seat 2)
- t976 star bot 7 (seat 0)
- t1121 died bot 0 (seat 1) lives left 1 (own_bomb)
