# Round 5400 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.937e-04. entropy 0.0051.

Partition: 7 2 4 0 / 6 1 5 3

PPO: 0:-0.005 1:0.011 2:-0.085 3:0.046 4:-0.039 5:-0.086 6:-0.081 7:-0.421

Reward terms, mean per network seat: dense +3.62, taken_out -15.05, place -12.50, idle -4.38, star_denied -1.22, total -29.52, idle windows 8.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 226102774  ended tick 1200

7/shield P2 9 (k1 s0 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1) | 4/shield P1 16 (k0 s5 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 18 | -7.75 |
| 1 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 17 | -85.66 |
| 2 | 4 net 4 free | shield | P1 | 16 | 0 | 5 | 3 | 0 | 0 | 1 | True | 9 | 54.00 |
| 3 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 3 | -43.75 |

Highlights:
- t856 star bot 4 (seat 2)
- t997 star bot 4 (seat 2)
- t1000 star bot 4 (seat 2)
- t1028 died bot 2 (seat 1) lives left 2
- t1028 kill bot 7 (seat 0) → bot 2 (seat 1)
- t1081 star bot 4 (seat 2)
- t1162 star bot 4 (seat 2)

## Match 2  seed 786319261  ended tick 1200

6/shield P4 4 (k0 s0 L2 d1) | 1/boost P3 8 (k2 s0 L1 d2) | 5/shield P2 13 (k3 s0 L2 d1) | 3/cloak P1 20 (k0 s8 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 12 | -101.82 |
| 1 | 1 net 1 locked | boost | P3 | 8 | 2 | 0 | 1 | 2 | 0 | 2 | True | 2 | -100.54 |
| 2 | 5 net 5 free | shield | P2 | 13 | 3 | 0 | 2 | 1 | 0 | 0 | False | 5 | 1.01 |
| 3 | 3 net 3 locked | cloak | P1 | 20 | 0 | 8 | 2 | 1 | 0 | 3 | True | 4 | 48.34 |

Highlights:
- t455 star bot 3 (seat 3)
- t467 star bot 3 (seat 3)
- t528 died bot 1 (seat 1) lives left 2
- t528 kill bot 5 (seat 2) → bot 1 (seat 1)
- t557 star bot 3 (seat 3)
- t732 died bot 6 (seat 0) lives left 2
- t732 kill bot 5 (seat 2) → bot 6 (seat 0)
- t798 star bot 3 (seat 3)
- t800 star bot 3 (seat 3)
- t811 star bot 3 (seat 3)
- t936 died bot 1 (seat 1) lives left 1
- t936 kill bot 5 (seat 2) → bot 1 (seat 1)
- t988 star bot 3 (seat 3)
- t1000 star bot 3 (seat 3)
- t1045 died bot 3 (seat 3) lives left 2
- t1045 kill bot 1 (seat 1) → bot 3 (seat 3)
- t1179 died bot 5 (seat 2) lives left 2
- t1179 kill bot 1 (seat 1) → bot 5 (seat 2)
