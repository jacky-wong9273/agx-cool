# Round 280 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.983e-04. entropy 0.0097.

Partition: 0 3 5 2 / 6 1 7 4

PPO: 0:-0.072 1:-0.100 2:-0.196 3:-0.086 4:-0.254 5:-0.261 6:-0.819 7:0.039

Reward terms, mean per network seat: dense +1.06, taken_out -25.21, place -12.50, idle -6.50, star_denied -0.47, total -43.61, idle windows 13.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 833566671  ended tick 1200

0/shield P2 6 (k0 s0 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 5/cloak P4 4 (k0 s0 L2 d1) | 2/pierce P1 12 (k0 s3 L3 d0)

m1 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -32.75 |
| 1 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 15 | -28.75 |
| 2 | 5 net 5 free | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 13 | -99.08 |
| 3 | 2 net 2 locked | pierce | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 1 | True | 15 | 47.50 |

Highlights:
- t754 died bot 5 (seat 2) lives left 2 (own_bomb)
- t960 star bot 2 (seat 3)
- t1000 star bot 2 (seat 3)
- t1060 star bot 2 (seat 3)

## Match 2  seed 849159922  ended tick 1200

6/shield P1 14 (k2 s2 L2 d1) | 1/boost P2 7 (k1 s0 L2 d1) | 7/shield P4 2 (k0 s0 L1 d2) | 4/shield P3 5 (k1 s0 L1 d2)

m2 tally  kills=4 deaths=6 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 14 | 2 | 2 | 2 | 1 | 0 | 3 | True | 5 | 21.96 |
| 1 | 1 net 1 locked | boost | P2 | 7 | 1 | 0 | 2 | 1 | 1 | 2 | True | 11 | -49.53 |
| 2 | 7 net 7 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 6 | -117.08 |
| 3 | 4 net 4 free | shield | P3 | 5 | 1 | 0 | 1 | 2 | 1 | 3 | True | 15 | -91.17 |

Highlights:
- t318 died bot 1 (seat 1) lives left 2 (own_bomb)
- t583 died bot 4 (seat 3) lives left 2
- t583 kill bot 6 (seat 0) → bot 4 (seat 3)
- t589 died bot 7 (seat 2) lives left 2
- t589 kill bot 6 (seat 0) → bot 7 (seat 2)
- t667 died bot 6 (seat 0) lives left 2
- t667 kill bot 4 (seat 3) → bot 6 (seat 0)
- t786 star bot 6 (seat 0)
- t936 star bot 6 (seat 0)
- t1052 died bot 7 (seat 2) lives left 1
- t1052 kill bot 1 (seat 1) → bot 7 (seat 2)
- t1134 died bot 4 (seat 3) lives left 1 (own_bomb)
