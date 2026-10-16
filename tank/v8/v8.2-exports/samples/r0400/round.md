# Round 400 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.965e-04. entropy 0.0096.

Partition: 7 5 3 1 / 2 0 4 6

PPO: 0:-0.122 1:-0.107 2:-0.022 3:-0.066 4:-0.012 5:0.152 6:3.074 7:0.407

Reward terms, mean per network seat: dense +1.31, taken_out -36.31, place -12.50, idle -6.50, star_denied -0.81, total -54.81, idle windows 13.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 572824090  ended tick 1200

7/shield P1 12 (k0 s5 L1 d2) | 5/shield P2 6 (k0 s0 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=2 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 12 | 0 | 5 | 1 | 2 | 2 | 3 | True | 5 | -10.20 |
| 1 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -47.08 |
| 2 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 11 | -41.08 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -46.58 |

Highlights:
- t201 died bot 7 (seat 0) lives left 2 (own_bomb)
- t525 star bot 7 (seat 0)
- t550 star bot 7 (seat 0)
- t626 star bot 7 (seat 0)
- t650 star bot 7 (seat 0)
- t979 died bot 7 (seat 0) lives left 1 (own_bomb)
- t1174 star bot 7 (seat 0)

## Match 2  seed 613602101  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 0/shield P2 7 (k1 s1 L1 d2) | 4/shield P1 10 (k2 s1 L1 d2) | 6/shield P4 4 (k0 s2 L0 d3)

m2 tally  kills=3 deaths=7 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 21 | -52.00 |
| 1 | 0 net 0 locked | shield | P2 | 7 | 1 | 1 | 1 | 2 | 0 | 3 | True | 4 | -52.70 |
| 2 | 4 net 4 free | shield | P1 | 10 | 2 | 1 | 1 | 2 | 1 | 2 | True | 12 | -10.03 |
| 3 | 6 net 6 free | shield | P4 | 4 | 0 | 2 | 0 | 3 | 3 | 0 | False | 4 | -178.77 |

Highlights:
- t224 died bot 6 (seat 3) lives left 2 (own_bomb)
- t407 star bot 6 (seat 3)
- t415 star bot 4 (seat 2)
- t458 died bot 6 (seat 3) lives left 1 (own_bomb)
- t502 died bot 4 (seat 2) lives left 2 (own_bomb)
- t563 died bot 0 (seat 1) lives left 2
- t563 kill bot 4 (seat 2) → bot 0 (seat 1)
- t605 star bot 6 (seat 3)
- t792 died bot 6 (seat 3) lives left 0 (own_bomb)
- t900 star bot 0 (seat 1)
- t976 died bot 4 (seat 2) lives left 1
- t976 kill bot 0 (seat 1) → bot 4 (seat 2)
- t1032 died bot 0 (seat 1) lives left 1
- t1032 kill bot 4 (seat 2) → bot 0 (seat 1)
