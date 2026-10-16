# Round 1000 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.780e-04. entropy 0.0091.

Partition: 1 7 6 0 / 5 2 4 3

PPO: 0:-0.156 1:-0.104 2:-0.152 3:-0.159 4:-0.070 5:-0.169 6:-0.127 7:-0.085

Reward terms, mean per network seat: dense +1.44, taken_out -25.74, place -12.50, idle -6.94, star_denied -0.38, total -44.11, idle windows 13.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 19734189  ended tick 1200

1/boost P1 15 (k3 s1 L2 d1) | 7/shield P4 4 (k0 s1 L1 d2) | 6/shield P3 6 (k2 s0 L0 d3) | 0/shield P2 10 (k0 s2 L3 d0)

m1 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 15 | 3 | 1 | 2 | 1 | 0 | 1 | True | 5 | 14.90 |
| 1 | 7 net 7 free | shield | P4 | 4 | 0 | 1 | 1 | 2 | 0 | 3 | True | 6 | -133.83 |
| 2 | 6 net 6 free | shield | P3 | 6 | 2 | 0 | 0 | 3 | 1 | 0 | False | 5 | -113.71 |
| 3 | 0 net 0 locked | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 1 | True | 15 | -5.00 |

Highlights:
- t293 died bot 6 (seat 2) lives left 2 (own_bomb)
- t297 star bot 0 (seat 3)
- t300 star bot 0 (seat 3)
- t304 died bot 7 (seat 1) lives left 2
- t304 kill bot 1 (seat 0) → bot 7 (seat 1)
- t482 died bot 1 (seat 0) lives left 2
- t482 kill bot 6 (seat 2) → bot 1 (seat 0)
- t631 star bot 1 (seat 0)
- t673 star bot 7 (seat 1)
- t874 died bot 7 (seat 1) lives left 1
- t874 kill bot 6 (seat 2) → bot 7 (seat 1)
- t927 died bot 6 (seat 2) lives left 1
- t927 kill bot 1 (seat 0) → bot 6 (seat 2)
- t1140 died bot 6 (seat 2) lives left 0
- t1140 kill bot 1 (seat 0) → bot 6 (seat 2)

## Match 2  seed 400357801  ended tick 1200

5/shield P2 6 (k0 s0 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 3/cloak P1 9 (k1 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 20 | -31.00 |
| 1 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 23 | -97.74 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 19 | -30.50 |
| 3 | 3 net 3 locked | cloak | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 18 | 44.00 |

Highlights:
- t865 died bot 2 (seat 1) lives left 2
- t865 kill bot 3 (seat 3) → bot 2 (seat 1)
