# Round 2700 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.477e-04. entropy 0.0076.

Partition: 5 4 7 0 / 1 2 6 3

PPO: 0:-0.087 1:-0.004 2:-0.125 3:-0.017 4:-0.163 5:-0.413 6:0.960 7:-0.511

Reward terms, mean per network seat: dense +5.31, taken_out -28.79, place -12.50, idle -2.62, star_denied -1.69, total -40.29, idle windows 5.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 950016096  ended tick 1200

5/shield P2 9 (k1 s0 L3 d0) | 4/shield P3 4 (k0 s0 L2 d1) | 7/shield P1 11 (k1 s1 L3 d0) | 0/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 7 | -1.75 |
| 1 | 4 net 4 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 7 | -63.22 |
| 2 | 7 net 7 free | shield | P1 | 11 | 1 | 1 | 3 | 0 | 0 | 3 | True | 5 | 52.00 |
| 3 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 7 | -76.14 |

Highlights:
- t931 died bot 0 (seat 3) lives left 2
- t931 kill bot 7 (seat 2) → bot 0 (seat 3)
- t1111 died bot 4 (seat 1) lives left 2
- t1111 kill bot 5 (seat 0) → bot 4 (seat 1)
- t1140 star bot 7 (seat 2)

## Match 2  seed 539248643  ended tick 1200

1/boost P4 13 (k1 s3 L2 d1) | 2/pierce P3 13 (k1 s4 L1 d2) | 6/shield P2 14 (k2 s3 L1 d2) | 3/cloak P1 23 (k1 s7 L3 d0)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 13 | 1 | 3 | 2 | 1 | 0 | 3 | True | 10 | -100.82 |
| 1 | 2 net 2 locked | pierce | P3 | 13 | 1 | 4 | 1 | 2 | 0 | 1 | True | 0 | -120.27 |
| 2 | 6 net 6 free | shield | P2 | 14 | 2 | 3 | 1 | 2 | 0 | 2 | True | 2 | -73.60 |
| 3 | 3 net 3 locked | cloak | P1 | 23 | 1 | 7 | 3 | 0 | 0 | 1 | True | 4 | 61.50 |

Highlights:
- t200 died bot 6 (seat 2) lives left 2
- t200 kill bot 2 (seat 1) → bot 6 (seat 2)
- t248 star bot 1 (seat 0)
- t261 died bot 2 (seat 1) lives left 2
- t261 kill bot 6 (seat 2) → bot 2 (seat 1)
- t373 star bot 3 (seat 3)
- t400 star bot 3 (seat 3)
- t460 star bot 2 (seat 1)
- t500 died bot 1 (seat 0) lives left 2
- t500 kill bot 6 (seat 2) → bot 1 (seat 0)
- t506 star bot 2 (seat 1)
- t549 died bot 2 (seat 1) lives left 1
- t549 kill bot 3 (seat 3) → bot 2 (seat 1)
- t580 star bot 6 (seat 2)
- t589 star bot 1 (seat 0)
- t603 star bot 1 (seat 0)
- t746 died bot 6 (seat 2) lives left 1
- t746 kill bot 1 (seat 0) → bot 6 (seat 2)
- later star pickups omitted (kept the first 8)
