# Round 8540 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.465e-04. entropy 0.0023.

Partition: 3 6 0 1 / 7 4 2 5

PPO: 0:-0.030 1:-0.007 2:-0.007 3:-0.174 4:1.114 5:-0.042 6:-0.007 7:-0.081

Reward terms, mean per network seat: dense +2.50, taken_out -17.29, place -12.50, idle -5.62, star_denied -0.56, total -33.47, idle windows 11.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 808407122  ended tick 1200

3/cloak P2 10 (k0 s4 L1 d2) | 6/shield P3 7 (k1 s0 L2 d1) | 0/shield P1 16 (k2 s2 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 10 | 0 | 4 | 1 | 2 | 0 | 3 | True | 7 | -26.63 |
| 1 | 6 net 6 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 8 | -72.74 |
| 2 | 0 net 0 locked | shield | P1 | 16 | 2 | 2 | 3 | 0 | 0 | 2 | True | 0 | 58.50 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -73.00 |

Highlights:
- t798 died bot 6 (seat 1) lives left 2
- t798 kill bot 0 (seat 2) → bot 6 (seat 1)
- t864 star bot 3 (seat 0)
- t867 died bot 3 (seat 0) lives left 2
- t867 kill bot 6 (seat 1) → bot 3 (seat 0)
- t960 star bot 3 (seat 0)
- t970 star bot 3 (seat 0)
- t1017 star bot 3 (seat 0)
- t1097 star bot 0 (seat 2)
- t1100 star bot 0 (seat 2)
- t1168 died bot 3 (seat 0) lives left 1
- t1168 kill bot 0 (seat 2) → bot 3 (seat 0)

## Match 2  seed 365287483  ended tick 1200

7/shield P2 6 (k0 s0 L3 d0) | 4/shield P4 0 (k0 s0 L0 d3) | 2/pierce P1 15 (k3 s0 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 17 | -28.50 |
| 1 | 4 net 4 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 15 | -154.41 |
| 2 | 2 net 2 locked | pierce | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 3 | True | 17 | 50.50 |
| 3 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 3 | -21.50 |

Highlights:
- t643 died bot 4 (seat 1) lives left 2
- t643 kill bot 2 (seat 2) → bot 4 (seat 1)
- t818 died bot 4 (seat 1) lives left 1
- t818 kill bot 2 (seat 2) → bot 4 (seat 1)
- t942 died bot 4 (seat 1) lives left 0
- t942 kill bot 2 (seat 2) → bot 4 (seat 1)
