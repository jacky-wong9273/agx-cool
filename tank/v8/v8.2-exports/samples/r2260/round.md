# Round 2260 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.913e-04. entropy 0.0080.

Partition: 2 0 6 5 / 3 4 1 7

PPO: 0:-0.002 1:-0.115 2:0.089 3:-0.147 4:-0.656 5:-0.068 6:-0.015 7:-0.138

Reward terms, mean per network seat: dense +0.88, taken_out -9.84, place -12.50, idle -6.56, star_denied -0.56, total -28.59, idle windows 13.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 691757242  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 0/shield P4 6 (k0 s0 L3 d0) | 6/shield P1 9 (k1 s0 L3 d0) | 5/boost P2 8 (k0 s2 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 22 | -62.00 |
| 1 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 13 | -58.00 |
| 2 | 6 net 6 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 21 | 41.50 |
| 3 | 5 net 5 free | boost | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 5 | -10.03 |

Highlights:
- t1092 died bot 5 (seat 3) lives left 2
- t1092 kill bot 6 (seat 2) → bot 5 (seat 3)
- t1199 star bot 5 (seat 3)
- t1200 star bot 5 (seat 3)

## Match 2  seed 247295339  ended tick 1200

3/cloak P2 6 (k0 s0 L3 d0) | 4/shield P1 17 (k1 s4 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 7/cloak P4 0 (k0 s0 L0 d3)

m2 tally  kills=1 deaths=3 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 10 | -27.00 |
| 1 | 4 net 4 free | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 2 | True | 4 | 58.50 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 11 | -27.50 |
| 3 | 7 net 7 free | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 2 | 0 | False | 19 | -144.20 |

Highlights:
- t217 star bot 4 (seat 1)
- t266 star bot 4 (seat 1)
- t329 star bot 4 (seat 1)
- t546 died bot 7 (seat 3) lives left 2 (own_bomb)
- t730 star bot 4 (seat 1)
- t833 died bot 7 (seat 3) lives left 1
- t833 kill bot 4 (seat 1) → bot 7 (seat 3)
- t1153 died bot 7 (seat 3) lives left 0 (own_bomb)
