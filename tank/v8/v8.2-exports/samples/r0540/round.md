# Round 540 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.936e-04. entropy 0.0095.

Partition: 1 0 4 6 / 7 3 2 5

PPO: 0:-0.200 1:-0.092 2:-0.043 3:-0.036 4:-0.312 5:-0.063 6:0.872 7:-0.401

Reward terms, mean per network seat: dense +0.56, taken_out -19.73, place -12.50, idle -6.06, star_denied +0.00, total -37.73, idle windows 12.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 459165512  ended tick 1200

1/boost P2 9 (k1 s0 L3 d0) | 0/shield P1 12 (k2 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 6/shield P4 0 (k0 s0 L0 d3)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 15 | -5.00 |
| 1 | 0 net 0 locked | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 8 | 51.00 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 17 | -49.00 |
| 3 | 6 net 6 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 7 | -151.21 |

Highlights:
- t479 died bot 6 (seat 3) lives left 2
- t479 kill bot 1 (seat 0) → bot 6 (seat 3)
- t739 died bot 6 (seat 3) lives left 1
- t739 kill bot 0 (seat 1) → bot 6 (seat 3)
- t1070 died bot 6 (seat 3) lives left 0
- t1070 kill bot 0 (seat 1) → bot 6 (seat 3)

## Match 2  seed 715291810  ended tick 1200

7/shield P1 10 (k2 s0 L2 d1) | 3/cloak P4 4 (k0 s0 L2 d1) | 2/pierce P2 7 (k1 s0 L2 d1) | 5/shield P3 6 (k0 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 9 | 30.87 |
| 1 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 18 | -86.34 |
| 2 | 2 net 2 locked | pierce | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 5 | -42.20 |
| 3 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 18 | -50.00 |

Highlights:
- t487 died bot 2 (seat 2) lives left 2
- t487 kill bot 7 (seat 0) → bot 2 (seat 2)
- t959 died bot 7 (seat 0) lives left 2
- t959 kill bot 2 (seat 2) → bot 7 (seat 0)
- t1008 died bot 3 (seat 1) lives left 2
- t1008 kill bot 7 (seat 0) → bot 3 (seat 1)
