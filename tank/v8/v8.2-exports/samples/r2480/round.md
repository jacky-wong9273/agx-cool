# Round 2480 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.703e-04. entropy 0.0078.

Partition: 1 3 6 0 / 2 5 4 7

PPO: 0:0.012 1:-0.081 2:-0.054 3:-0.023 4:-0.023 5:0.767 6:0.262 7:0.043

Reward terms, mean per network seat: dense +1.94, taken_out -23.34, place -12.50, idle -3.62, star_denied -0.47, total -37.99, idle windows 7.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 510450656  ended tick 1200

1/boost P2 9 (k1 s0 L3 d0) | 3/cloak P1 12 (k0 s3 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 0/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 2 | 0.25 |
| 1 | 3 net 3 locked | cloak | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 2 | 55.00 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 13 | -47.75 |
| 3 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 3 | -67.39 |

Highlights:
- t853 star bot 3 (seat 1)
- t967 star bot 3 (seat 1)
- t1081 star bot 3 (seat 1)
- t1161 died bot 0 (seat 3) lives left 2
- t1161 kill bot 1 (seat 0) → bot 0 (seat 3)

## Match 2  seed 642107820  ended tick 1200

2/pierce P2 9 (k1 s0 L3 d0) | 5/shield P4 0 (k0 s0 L0 d3) | 4/shield P3 7 (k1 s0 L2 d1) | 7/shield P1 15 (k3 s2 L1 d2)

m2 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 19 | -7.00 |
| 1 | 5 net 5 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 3 | -158.38 |
| 2 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 14 | -77.60 |
| 3 | 7 net 7 free | shield | P1 | 15 | 3 | 2 | 1 | 2 | 1 | 3 | True | 2 | -1.09 |

Highlights:
- t257 star bot 7 (seat 3)
- t301 star bot 7 (seat 3)
- t369 died bot 7 (seat 3) lives left 2
- t369 kill bot 4 (seat 2) → bot 7 (seat 3)
- t502 died bot 5 (seat 1) lives left 2
- t502 kill bot 2 (seat 0) → bot 5 (seat 1)
- t727 died bot 5 (seat 1) lives left 1
- t727 kill bot 7 (seat 3) → bot 5 (seat 1)
- t737 died bot 4 (seat 2) lives left 2
- t737 kill bot 7 (seat 3) → bot 4 (seat 2)
- t936 died bot 5 (seat 1) lives left 0
- t936 kill bot 7 (seat 3) → bot 5 (seat 1)
- t995 died bot 7 (seat 3) lives left 1 (own_bomb)
