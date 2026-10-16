# Round 9400 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.080e-04. entropy 0.0015.

Partition: 4 1 6 5 / 3 7 0 2

PPO: 0:0.029 1:0.074 2:0.116 3:0.026 4:0.134 5:-0.243 6:-0.365 7:-0.148

Reward terms, mean per network seat: dense +6.25, taken_out -25.47, place -12.50, idle -4.19, star_denied -1.97, total -37.88, idle windows 8.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 797804791  ended tick 1200

4/shield P3 4 (k0 s0 L2 d1) | 1/boost P4 4 (k0 s0 L2 d1) | 6/shield P1 22 (k2 s5 L3 d0) | 5/shield P2 13 (k1 s3 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 16 | -86.02 |
| 1 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 16 | -90.24 |
| 2 | 6 net 6 free | shield | P1 | 22 | 2 | 5 | 3 | 0 | 0 | 2 | True | 2 | 63.75 |
| 3 | 5 net 5 free | shield | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 3 | True | 3 | -13.53 |

Highlights:
- t320 star bot 6 (seat 2)
- t373 star bot 6 (seat 2)
- t520 star bot 6 (seat 2)
- t798 died bot 1 (seat 1) lives left 2
- t798 kill bot 5 (seat 3) → bot 1 (seat 1)
- t867 star bot 6 (seat 2)
- t869 died bot 4 (seat 0) lives left 2
- t869 kill bot 6 (seat 2) → bot 4 (seat 0)
- t907 star bot 6 (seat 2)
- t972 died bot 5 (seat 3) lives left 2
- t972 kill bot 6 (seat 2) → bot 5 (seat 3)
- t1094 star bot 5 (seat 3)
- t1102 star bot 5 (seat 3)
- t1128 star bot 5 (seat 3)

## Match 2  seed 644776147  ended tick 1200

3/cloak P1 23 (k3 s5 L2 d1) | 7/shield P2 19 (k1 s6 L2 d1) | 0/shield P3 8 (k0 s2 L2 d1) | 2/pierce P4 4 (k0 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 23 | 3 | 5 | 2 | 1 | 0 | 3 | True | 2 | 37.68 |
| 1 | 7 net 7 free | shield | P2 | 19 | 1 | 6 | 2 | 1 | 0 | 2 | True | 2 | -34.43 |
| 2 | 0 net 0 locked | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 9 | -79.95 |
| 3 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 17 | -100.28 |

Highlights:
- t201 star bot 7 (seat 1)
- t249 star bot 3 (seat 0)
- t311 died bot 7 (seat 1) lives left 2
- t311 kill bot 3 (seat 0) → bot 7 (seat 1)
- t454 star bot 7 (seat 1)
- t522 star bot 7 (seat 1)
- t547 star bot 0 (seat 2)
- t554 star bot 7 (seat 1)
- t600 star bot 7 (seat 1)
- t654 star bot 7 (seat 1)
- t663 died bot 0 (seat 2) lives left 2
- t663 kill bot 3 (seat 0) → bot 0 (seat 2)
- t822 died bot 2 (seat 3) lives left 2
- t822 kill bot 3 (seat 0) → bot 2 (seat 3)
- t826 died bot 3 (seat 0) lives left 2
- t826 kill bot 7 (seat 1) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)
