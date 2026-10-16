# Round 8400 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.557e-04. entropy 0.0024.

Partition: 4 7 6 5 / 1 2 3 0

PPO: 0:-0.089 1:0.022 2:-0.020 3:-0.049 4:-0.045 5:-0.051 6:0.059 7:-0.023

Reward terms, mean per network seat: dense +1.31, taken_out -22.67, place -12.50, idle -6.44, star_denied -0.28, total -40.58, idle windows 12.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 966194628  ended tick 1200

4/shield P2 8 (k2 s0 L1 d2) | 7/shield P3 6 (k0 s2 L1 d2) | 6/shield P4 6 (k0 s0 L3 d0) | 5/shield P1 13 (k3 s0 L2 d1)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 1 | True | 6 | -74.19 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 2 | 1 | 2 | 0 | 2 | True | 5 | -96.18 |
| 2 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 12 | -67.50 |
| 3 | 5 net 5 free | shield | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 2 | True | 3 | 17.11 |

Highlights:
- t217 star bot 7 (seat 1)
- t241 died bot 4 (seat 0) lives left 2
- t241 kill bot 5 (seat 3) → bot 4 (seat 0)
- t561 died bot 5 (seat 3) lives left 2
- t561 kill bot 4 (seat 0) → bot 5 (seat 3)
- t609 died bot 7 (seat 1) lives left 2
- t609 kill bot 5 (seat 3) → bot 7 (seat 1)
- t721 star bot 7 (seat 1)
- t831 died bot 4 (seat 0) lives left 1
- t831 kill bot 5 (seat 3) → bot 4 (seat 0)
- t977 died bot 7 (seat 1) lives left 1
- t977 kill bot 4 (seat 0) → bot 7 (seat 1)

## Match 2  seed 197914290  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 2/pierce P1 9 (k1 s0 L3 d0) | 3/cloak P2 6 (k0 s1 L2 d1) | 0/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | -63.25 |
| 1 | 2 net 2 locked | pierce | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 16 | 44.25 |
| 2 | 3 net 3 locked | cloak | P2 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 16 | -24.10 |
| 3 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -60.75 |

Highlights:
- t65 star bot 3 (seat 2)
- t997 died bot 3 (seat 2) lives left 2
- t997 kill bot 2 (seat 1) → bot 3 (seat 2)
