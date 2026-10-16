# Round 340 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.974e-04. entropy 0.0097.

Partition: 0 2 1 7 / 6 3 4 5

PPO: 0:-0.149 1:-0.098 2:-0.069 3:-0.075 4:-0.033 5:0.504 6:-0.039 7:-0.050

Reward terms, mean per network seat: dense -0.19, taken_out -23.01, place -12.50, idle -7.19, star_denied +0.00, total -42.88, idle windows 14.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 684369463  ended tick 1200

0/shield P1 9 (k1 s0 L3 d0) | 2/pierce P3 4 (k0 s0 L2 d1) | 1/boost P4 0 (k0 s0 L0 d3) | 7/shield P2 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=4 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 16 | 44.00 |
| 1 | 2 net 2 locked | pierce | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 16 | -64.48 |
| 2 | 1 net 1 locked | boost | P4 | 0 | 0 | 0 | 0 | 3 | 3 | 0 | False | 7 | -156.62 |
| 3 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 21 | -11.00 |

Highlights:
- t228 died bot 1 (seat 2) lives left 2 (own_bomb)
- t785 died bot 1 (seat 2) lives left 1 (own_bomb)
- t1027 died bot 2 (seat 1) lives left 2
- t1027 kill bot 0 (seat 0) → bot 2 (seat 1)
- t1049 died bot 1 (seat 2) lives left 0 (own_bomb)

## Match 2  seed 867338579  ended tick 1200

6/shield P1 10 (k2 s0 L2 d1) | 3/cloak P3 5 (k1 s0 L1 d2) | 4/shield P2 9 (k1 s0 L3 d0) | 5/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 3 | 32.54 |
| 1 | 3 net 3 locked | cloak | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 14 | -107.79 |
| 2 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 20 | -8.50 |
| 3 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 18 | -71.19 |

Highlights:
- t454 died bot 3 (seat 1) lives left 2
- t454 kill bot 6 (seat 0) → bot 3 (seat 1)
- t938 died bot 6 (seat 0) lives left 2
- t938 kill bot 3 (seat 1) → bot 6 (seat 0)
- t951 died bot 3 (seat 1) lives left 1
- t951 kill bot 6 (seat 0) → bot 3 (seat 1)
- t1198 died bot 5 (seat 3) lives left 2
- t1198 kill bot 4 (seat 2) → bot 5 (seat 3)
