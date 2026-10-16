# Round 4140 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.702e-04. entropy 0.0063.

Partition: 4 6 0 1 / 2 7 3 5

PPO: 0:0.001 1:-0.054 2:-0.047 3:0.082 4:-0.096 5:-0.206 6:-0.546 7:-0.068

Reward terms, mean per network seat: dense -0.12, taken_out -17.79, place -12.50, idle -4.25, star_denied -0.47, total -35.13, idle windows 8.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 565319643  ended tick 1200

4/shield P2 6 (k0 s0 L3 d0) | 6/cloak P1 8 (k0 s1 L3 d0) | 0/shield P4 2 (k0 s0 L1 d2) | 1/boost P3 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=2 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | -33.75 |
| 1 | 6 net 6 free | cloak | P1 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 4 | 48.50 |
| 2 | 0 net 0 locked | shield | P4 | 2 | 0 | 0 | 1 | 2 | 2 | 1 | True | 3 | -150.70 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 8 | -25.25 |

Highlights:
- t161 star bot 6 (seat 1)
- t230 died bot 0 (seat 2) lives left 2 (own_bomb)
- t539 died bot 0 (seat 2) lives left 1 (own_bomb)

## Match 2  seed 946622787  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 7/shield P4 6 (k0 s0 L3 d0) | 3/cloak P2 7 (k1 s0 L2 d1) | 5/shield P1 12 (k0 s4 L2 d1)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 12 | -58.00 |
| 1 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 10 | -57.00 |
| 2 | 3 net 3 locked | cloak | P2 | 7 | 1 | 0 | 2 | 1 | 1 | 1 | True | 3 | -44.73 |
| 3 | 5 net 5 free | shield | P1 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 4 | 39.87 |

Highlights:
- t183 star bot 5 (seat 3)
- t394 died bot 3 (seat 2) lives left 2 (own_bomb)
- t866 star bot 5 (seat 3)
- t1025 died bot 5 (seat 3) lives left 2
- t1025 kill bot 3 (seat 2) → bot 5 (seat 3)
- t1141 star bot 5 (seat 3)
- t1153 star bot 5 (seat 3)
