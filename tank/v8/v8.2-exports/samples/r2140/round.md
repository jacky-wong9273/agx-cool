# Round 2140 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.021e-04. entropy 0.0081.

Partition: 6 2 4 5 / 7 1 0 3

PPO: 0:-0.042 1:0.056 2:0.022 3:-0.082 4:-0.042 5:0.442 6:-0.020 7:-0.048

Reward terms, mean per network seat: dense +3.19, taken_out -29.46, place -12.50, idle -3.19, star_denied -1.03, total -42.99, idle windows 6.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1028947337  ended tick 1200

6/shield P1 23 (k1 s8 L2 d1) | 2/pierce P4 4 (k0 s0 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 5/shield P2 7 (k1 s0 L2 d1)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 23 | 1 | 8 | 2 | 1 | 0 | 3 | True | 4 | 55.65 |
| 1 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 10 | -82.40 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 11 | -48.00 |
| 3 | 5 net 5 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 1 | 1 | True | 4 | -48.55 |

Highlights:
- t294 died bot 5 (seat 3) lives left 2 (own_bomb)
- t306 star bot 6 (seat 0)
- t350 star bot 6 (seat 0)
- t424 star bot 6 (seat 0)
- t451 star bot 6 (seat 0)
- t644 star bot 6 (seat 0)
- t698 star bot 6 (seat 0)
- t700 star bot 6 (seat 0)
- t736 star bot 6 (seat 0)
- t1035 died bot 2 (seat 1) lives left 2
- t1035 kill bot 6 (seat 0) → bot 2 (seat 1)
- t1088 died bot 6 (seat 0) lives left 2
- t1088 kill bot 5 (seat 3) → bot 6 (seat 0)

## Match 2  seed 19354588  ended tick 1200

7/shield P4 5 (k1 s0 L1 d2) | 1/boost P3 7 (k1 s0 L2 d1) | 0/shield P2 10 (k2 s0 L2 d1) | 3/cloak P1 11 (k1 s3 L1 d2)

m2 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 1 | 3 | True | 10 | -112.57 |
| 1 | 1 net 1 locked | boost | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 0 | -75.45 |
| 2 | 0 net 0 locked | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 6 | -36.65 |
| 3 | 3 net 3 locked | cloak | P1 | 11 | 1 | 3 | 1 | 2 | 0 | 2 | True | 6 | 4.07 |

Highlights:
- t571 died bot 3 (seat 3) lives left 2
- t571 kill bot 0 (seat 2) → bot 3 (seat 3)
- t590 died bot 0 (seat 2) lives left 2
- t590 kill bot 1 (seat 1) → bot 0 (seat 2)
- t609 died bot 7 (seat 0) lives left 2
- t609 kill bot 3 (seat 3) → bot 7 (seat 0)
- t637 died bot 1 (seat 1) lives left 2
- t637 kill bot 0 (seat 2) → bot 1 (seat 1)
- t760 star bot 3 (seat 3)
- t829 star bot 3 (seat 3)
- t853 star bot 3 (seat 3)
- t1075 died bot 3 (seat 3) lives left 1
- t1075 kill bot 7 (seat 0) → bot 3 (seat 3)
- t1085 died bot 7 (seat 0) lives left 1 (own_bomb)
