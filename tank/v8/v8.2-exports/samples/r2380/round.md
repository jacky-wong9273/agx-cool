# Round 2380 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.800e-04. entropy 0.0079.

Partition: 2 1 5 4 / 3 7 6 0

PPO: 0:0.036 1:-0.035 2:-0.132 3:-0.009 4:-0.138 5:-0.006 6:-0.061 7:-0.439

Reward terms, mean per network seat: dense +0.50, taken_out -10.62, place -12.50, idle -6.00, star_denied -0.19, total -28.81, idle windows 12.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 441865846  ended tick 1200

2/pierce P1 7 (k1 s0 L2 d1) | 1/boost P2 7 (k1 s0 L2 d1) | 5/pierce P3 7 (k1 s0 L2 d1) | 4/pierce P4 6 (k0 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 18 | -25.06 |
| 1 | 1 net 1 locked | boost | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 2 | -24.45 |
| 2 | 5 net 5 free | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 4 | -33.46 |
| 3 | 4 net 4 free | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | -73.00 |

Highlights:
- t621 died bot 5 (seat 2) lives left 2
- t621 kill bot 2 (seat 0) → bot 5 (seat 2)
- t797 died bot 1 (seat 1) lives left 2
- t797 kill bot 5 (seat 2) → bot 1 (seat 1)
- t931 died bot 2 (seat 0) lives left 2
- t931 kill bot 1 (seat 1) → bot 2 (seat 0)

## Match 2  seed 470072846  ended tick 1200

3/cloak P1 10 (k0 s2 L3 d0) | 7/shield P2 6 (k0 s0 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 0/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 1 | True | 8 | 49.00 |
| 1 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 2 | -36.33 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -44.83 |
| 3 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 16 | -42.33 |

Highlights:
- t1064 star bot 3 (seat 0)
- t1100 star bot 3 (seat 0)
