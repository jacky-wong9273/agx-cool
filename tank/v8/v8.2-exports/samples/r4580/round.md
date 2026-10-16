# Round 4580 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.093e-04. entropy 0.0059.

Partition: 6 4 5 0 / 3 7 2 1

PPO: 0:0.048 1:-0.069 2:-0.029 3:-0.053 4:-0.144 5:0.054 6:0.011 7:-0.025

Reward terms, mean per network seat: dense +2.25, taken_out -15.65, place -12.50, idle -5.06, star_denied -0.66, total -31.62, idle windows 10.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 668317555  ended tick 1200

6/boost P4 4 (k0 s0 L2 d1) | 4/shield P2 6 (k0 s0 L3 d0) | 5/shield P1 9 (k1 s0 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 4 | -104.65 |
| 1 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -32.00 |
| 2 | 5 net 5 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 9 | 48.50 |
| 3 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -28.00 |

Highlights:
- t489 died bot 6 (seat 0) lives left 2
- t489 kill bot 5 (seat 2) → bot 6 (seat 0)

## Match 2  seed 591958290  ended tick 1200

3/cloak P1 16 (k0 s7 L1 d2) | 7/shield P2 10 (k2 s0 L2 d1) | 2/pierce P3 9 (k1 s0 L3 d0) | 1/boost P4 7 (k1 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 16 | 0 | 7 | 1 | 2 | 0 | 3 | True | 1 | 11.74 |
| 1 | 7 net 7 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 0 | False | 1 | 1.01 |
| 2 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 12 | -45.25 |
| 3 | 1 net 1 locked | boost | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 16 | -104.34 |

Highlights:
- t311 star bot 3 (seat 0)
- t431 star bot 3 (seat 0)
- t463 star bot 3 (seat 0)
- t640 died bot 1 (seat 3) lives left 2
- t640 kill bot 7 (seat 1) → bot 1 (seat 3)
- t733 died bot 3 (seat 0) lives left 2
- t733 kill bot 7 (seat 1) → bot 3 (seat 0)
- t905 star bot 3 (seat 0)
- t938 star bot 3 (seat 0)
- t984 died bot 3 (seat 0) lives left 1
- t984 kill bot 2 (seat 2) → bot 3 (seat 0)
- t1100 star bot 3 (seat 0)
- t1146 star bot 3 (seat 0)
- t1187 died bot 7 (seat 1) lives left 2
- t1187 kill bot 1 (seat 3) → bot 7 (seat 1)
