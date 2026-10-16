# Round 7220 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.610e-04. entropy 0.0035.

Partition: 2 1 5 0 / 3 7 6 4

PPO: 0:0.041 1:-0.008 2:0.014 3:-0.034 4:0.590 5:0.306 6:-0.481 7:0.074

Reward terms, mean per network seat: dense +6.69, taken_out -26.58, place -12.50, idle -4.06, star_denied -1.97, total -38.43, idle windows 8.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 629515147  ended tick 1200

2/pierce P1 21 (k1 s8 L1 d2) | 1/boost P3 9 (k1 s0 L3 d0) | 5/shield P4 5 (k1 s0 L1 d2) | 0/shield P2 18 (k2 s4 L2 d1)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 21 | 1 | 8 | 1 | 2 | 0 | 3 | True | 1 | 10.22 |
| 1 | 1 net 1 locked | boost | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 14 | -48.00 |
| 2 | 5 net 5 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 0 | False | 2 | -94.01 |
| 3 | 0 net 0 locked | shield | P2 | 18 | 2 | 4 | 2 | 1 | 0 | 1 | True | 4 | -23.91 |

Highlights:
- t273 star bot 2 (seat 0)
- t418 star bot 2 (seat 0)
- t439 died bot 2 (seat 0) lives left 2
- t439 kill bot 0 (seat 3) → bot 2 (seat 0)
- t497 star bot 0 (seat 3)
- t500 star bot 0 (seat 3)
- t564 star bot 2 (seat 0)
- t602 star bot 2 (seat 0)
- t643 star bot 0 (seat 3)
- t730 died bot 0 (seat 3) lives left 2
- t730 kill bot 5 (seat 2) → bot 0 (seat 3)
- t767 died bot 5 (seat 2) lives left 2
- t767 kill bot 1 (seat 1) → bot 5 (seat 2)
- t805 star bot 2 (seat 0)
- t1051 died bot 2 (seat 0) lives left 1
- t1051 kill bot 0 (seat 3) → bot 2 (seat 0)
- t1197 died bot 5 (seat 2) lives left 1
- t1197 kill bot 2 (seat 0) → bot 5 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 892829590  ended tick 1200

3/cloak P4 4 (k0 s0 L2 d1) | 7/shield P3 7 (k1 s0 L2 d1) | 6/shield P1 21 (k1 s6 L3 d0) | 4/shield P2 14 (k2 s3 L1 d2)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 23 | -87.44 |
| 1 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 14 | -66.10 |
| 2 | 6 net 6 free | shield | P1 | 21 | 1 | 6 | 3 | 0 | 0 | 3 | True | 5 | 61.75 |
| 3 | 4 net 4 free | shield | P2 | 14 | 2 | 3 | 1 | 2 | 0 | 3 | True | 2 | -59.94 |

Highlights:
- t217 star bot 4 (seat 3)
- t324 died bot 4 (seat 3) lives left 2
- t324 kill bot 6 (seat 2) → bot 4 (seat 3)
- t481 star bot 6 (seat 2)
- t494 star bot 6 (seat 2)
- t617 star bot 6 (seat 2)
- t777 star bot 6 (seat 2)
- t818 star bot 6 (seat 2)
- t852 star bot 6 (seat 2)
- t912 died bot 4 (seat 3) lives left 1
- t912 kill bot 7 (seat 1) → bot 4 (seat 3)
- t971 died bot 7 (seat 1) lives left 2
- t971 kill bot 4 (seat 3) → bot 7 (seat 1)
- t1025 star bot 4 (seat 3)
- t1058 died bot 3 (seat 0) lives left 2
- t1058 kill bot 4 (seat 3) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)
