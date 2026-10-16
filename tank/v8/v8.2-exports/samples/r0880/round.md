# Round 880 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.829e-04. entropy 0.0092.

Partition: 6 7 4 5 / 1 0 2 3

PPO: 0:0.011 1:-0.059 2:-0.041 3:-0.023 4:-0.131 5:0.230 6:0.691 7:0.225

Reward terms, mean per network seat: dense +0.25, taken_out -31.76, place -12.50, idle -5.81, star_denied +0.00, total -49.83, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 249571271  ended tick 1200

6/shield P4 4 (k0 s0 L2 d1) | 7/shield P2 5 (k1 s0 L1 d2) | 4/shield P1 7 (k1 s0 L2 d1) | 5/shield P3 5 (k1 s0 L1 d2)

m1 tally  kills=3 deaths=6 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 1 | True | 10 | -109.90 |
| 1 | 7 net 7 free | shield | P2 | 5 | 1 | 0 | 1 | 2 | 0 | 0 | False | 2 | -49.58 |
| 2 | 4 net 4 free | shield | P1 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 14 | 4.95 |
| 3 | 5 net 5 free | shield | P3 | 5 | 1 | 0 | 1 | 2 | 2 | 0 | False | 5 | -51.61 |

Highlights:
- t407 died bot 6 (seat 0) lives left 2 (own_bomb)
- t541 died bot 4 (seat 2) lives left 2
- t541 kill bot 7 (seat 1) → bot 4 (seat 2)
- t792 died bot 5 (seat 3) lives left 2 (own_bomb)
- t825 died bot 7 (seat 1) lives left 2
- t825 kill bot 4 (seat 2) → bot 7 (seat 1)
- t1182 died bot 7 (seat 1) lives left 1
- t1182 kill bot 5 (seat 3) → bot 7 (seat 1)
- t1194 died bot 5 (seat 3) lives left 1 (own_bomb)

## Match 2  seed 747355332  ended tick 1200

1/boost P3 4 (k0 s0 L2 d1) | 0/shield P4 4 (k0 s0 L2 d1) | 2/pierce P2 5 (k1 s0 L1 d2) | 3/cloak P1 15 (k3 s0 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 22 | -106.26 |
| 1 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 13 | -65.22 |
| 2 | 2 net 2 locked | pierce | P2 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 16 | -73.49 |
| 3 | 3 net 3 locked | cloak | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 1 | True | 11 | 52.50 |

Highlights:
- t393 died bot 1 (seat 0) lives left 2
- t393 kill bot 2 (seat 2) → bot 1 (seat 0)
- t442 died bot 2 (seat 2) lives left 2
- t442 kill bot 3 (seat 3) → bot 2 (seat 2)
- t878 died bot 2 (seat 2) lives left 1
- t878 kill bot 3 (seat 3) → bot 2 (seat 2)
- t1120 died bot 0 (seat 1) lives left 2
- t1120 kill bot 3 (seat 3) → bot 0 (seat 1)
