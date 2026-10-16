# Round 5800 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.381e-04. entropy 0.0048.

Partition: 6 7 4 2 / 0 1 3 5

PPO: 0:-0.031 1:-0.004 2:-0.051 3:-0.027 4:-0.328 5:0.007 6:1.523 7:0.570

Reward terms, mean per network seat: dense +5.50, taken_out -25.57, place -12.50, idle -5.06, star_denied -1.78, total -39.42, idle windows 10.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 322243145  ended tick 1200

6/shield P3 11 (k1 s3 L1 d2) | 7/shield P4 4 (k0 s0 L2 d1) | 4/shield P2 12 (k0 s3 L3 d0) | 2/pierce P1 12 (k2 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P3 | 11 | 1 | 3 | 1 | 2 | 0 | 3 | True | 9 | -111.55 |
| 1 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 7 | -99.65 |
| 2 | 4 net 4 free | shield | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 12 | -0.75 |
| 3 | 2 net 2 locked | pierce | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 14 | 47.00 |

Highlights:
- t254 star bot 4 (seat 2)
- t275 star bot 4 (seat 2)
- t286 star bot 4 (seat 2)
- t404 died bot 6 (seat 0) lives left 2
- t404 kill bot 2 (seat 3) → bot 6 (seat 0)
- t701 died bot 7 (seat 1) lives left 2
- t701 kill bot 6 (seat 0) → bot 7 (seat 1)
- t765 died bot 6 (seat 0) lives left 1
- t765 kill bot 2 (seat 3) → bot 6 (seat 0)
- t861 star bot 6 (seat 0)
- t898 star bot 6 (seat 0)
- t900 star bot 6 (seat 0)

## Match 2  seed 396736430  ended tick 1200

0/shield P2 15 (k1 s4 L2 d1) | 1/boost P4 4 (k0 s0 L2 d1) | 3/cloak P3 11 (k1 s2 L2 d1) | 5/shield P1 23 (k1 s7 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 15 | 1 | 4 | 2 | 1 | 0 | 1 | True | 10 | -39.81 |
| 1 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 22 | -88.62 |
| 2 | 3 net 3 locked | cloak | P3 | 11 | 1 | 2 | 2 | 1 | 0 | 1 | True | 2 | -84.94 |
| 3 | 5 net 5 free | shield | P1 | 23 | 1 | 7 | 3 | 0 | 0 | 3 | True | 5 | 63.00 |

Highlights:
- t238 star bot 3 (seat 2)
- t263 died bot 3 (seat 2) lives left 2
- t263 kill bot 0 (seat 0) → bot 3 (seat 2)
- t275 star bot 0 (seat 0)
- t313 star bot 0 (seat 0)
- t349 star bot 5 (seat 3)
- t442 star bot 5 (seat 3)
- t454 star bot 0 (seat 0)
- t457 died bot 0 (seat 0) lives left 2
- t457 kill bot 3 (seat 2) → bot 0 (seat 0)
- t480 star bot 5 (seat 3)
- t599 star bot 5 (seat 3)
- t1049 died bot 1 (seat 1) lives left 2
- t1049 kill bot 5 (seat 3) → bot 1 (seat 1)
- later star pickups omitted (kept the first 8)
