# Round 7820 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.015e-04. entropy 0.0030.

Partition: 5 2 4 6 / 7 1 3 0

PPO: 0:-0.025 1:0.062 2:-0.070 3:-0.119 4:-0.387 5:0.874 6:0.681 7:-0.090

Reward terms, mean per network seat: dense +5.44, taken_out -14.64, place -12.50, idle -3.25, star_denied -1.69, total -26.64, idle windows 6.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1007765149  ended tick 1200

5/shield P4 6 (k0 s3 L0 d3) | 2/pierce P2 18 (k4 s0 L3 d0) | 4/shield P1 23 (k1 s8 L2 d1) | 6/shield P3 7 (k1 s1 L1 d2)

m1 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 6 | 0 | 3 | 0 | 3 | 0 | 0 | False | 11 | -125.86 |
| 1 | 2 net 2 locked | pierce | P2 | 18 | 4 | 0 | 3 | 0 | 0 | 3 | True | 9 | 4.00 |
| 2 | 4 net 4 free | shield | P1 | 23 | 1 | 8 | 2 | 1 | 0 | 0 | False | 3 | 62.83 |
| 3 | 6 net 6 free | shield | P3 | 7 | 1 | 1 | 1 | 2 | 0 | 2 | True | 3 | -93.89 |

Highlights:
- t327 star bot 5 (seat 0)
- t443 star bot 5 (seat 0)
- t530 star bot 5 (seat 0)
- t585 star bot 4 (seat 2)
- t638 star bot 4 (seat 2)
- t650 star bot 4 (seat 2)
- t679 died bot 6 (seat 3) lives left 2
- t679 kill bot 2 (seat 1) → bot 6 (seat 3)
- t726 died bot 5 (seat 0) lives left 2
- t726 kill bot 6 (seat 3) → bot 5 (seat 0)
- t768 star bot 6 (seat 3)
- t853 died bot 5 (seat 0) lives left 1
- t853 kill bot 2 (seat 1) → bot 5 (seat 0)
- t879 star bot 4 (seat 2)
- t990 died bot 6 (seat 3) lives left 1
- t990 kill bot 4 (seat 2) → bot 6 (seat 3)
- t1172 died bot 5 (seat 0) lives left 0
- t1172 kill bot 2 (seat 1) → bot 5 (seat 0)
- t1177 died bot 4 (seat 2) lives left 2
- t1177 kill bot 2 (seat 1) → bot 4 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 161676206  ended tick 1200

7/shield P1 13 (k1 s2 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 3/cloak P4 6 (k0 s0 L3 d0) | 0/shield P2 12 (k0 s4 L2 d1)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 3 | True | 5 | 53.00 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 11 | -57.00 |
| 2 | 3 net 3 locked | cloak | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 7 | -56.00 |
| 3 | 0 net 0 locked | shield | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 3 | -0.21 |

Highlights:
- t298 star bot 0 (seat 3)
- t300 star bot 0 (seat 3)
- t328 star bot 0 (seat 3)
- t550 star bot 7 (seat 0)
- t603 star bot 7 (seat 0)
- t630 star bot 0 (seat 3)
- t1149 died bot 0 (seat 3) lives left 2
- t1149 kill bot 7 (seat 0) → bot 0 (seat 3)
