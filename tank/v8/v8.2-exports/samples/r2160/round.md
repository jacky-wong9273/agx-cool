# Round 2160 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.004e-04. entropy 0.0081.

Partition: 7 3 0 4 / 2 1 5 6

PPO: 0:-0.076 1:0.007 2:-0.070 3:-0.066 4:-0.005 5:1.448 6:-0.052 7:-0.763

Reward terms, mean per network seat: dense +3.50, taken_out -26.23, place -12.50, idle -3.62, star_denied -1.31, total -40.17, idle windows 7.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1025938215  ended tick 1200

7/shield P1 13 (k1 s4 L1 d2) | 3/cloak P4 4 (k0 s1 L1 d2) | 0/shield P2 12 (k2 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 13 | 1 | 4 | 1 | 2 | 1 | 2 | True | 6 | 9.94 |
| 1 | 3 net 3 locked | cloak | P4 | 4 | 0 | 1 | 1 | 2 | 0 | 2 | True | 4 | -124.73 |
| 2 | 0 net 0 locked | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 7 | 0.75 |
| 3 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 7 | -45.75 |

Highlights:
- t151 star bot 7 (seat 0)
- t601 died bot 3 (seat 1) lives left 2
- t601 kill bot 0 (seat 2) → bot 3 (seat 1)
- t725 died bot 7 (seat 0) lives left 2 (own_bomb)
- t826 star bot 7 (seat 0)
- t838 star bot 7 (seat 0)
- t850 star bot 7 (seat 0)
- t892 died bot 3 (seat 1) lives left 1
- t892 kill bot 7 (seat 0) → bot 3 (seat 1)
- t1058 died bot 7 (seat 0) lives left 1
- t1058 kill bot 0 (seat 2) → bot 7 (seat 0)
- t1173 star bot 3 (seat 1)

## Match 2  seed 867168924  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 1/boost P1 20 (k2 s5 L2 d1) | 5/cloak P4 0 (k0 s0 L0 d3) | 6/pierce P2 17 (k1 s4 L3 d0)

m2 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 15 | -50.75 |
| 1 | 1 net 1 locked | boost | P1 | 20 | 2 | 5 | 2 | 1 | 0 | 2 | True | 7 | 34.76 |
| 2 | 5 net 5 free | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | False | 10 | -153.82 |
| 3 | 6 net 6 free | pierce | P2 | 17 | 1 | 4 | 3 | 0 | 0 | 3 | True | 2 | 8.25 |

Highlights:
- t336 star bot 1 (seat 1)
- t350 star bot 1 (seat 1)
- t359 died bot 5 (seat 2) lives left 2 (own_bomb)
- t480 star bot 6 (seat 3)
- t493 star bot 1 (seat 1)
- t505 star bot 1 (seat 1)
- t613 died bot 5 (seat 2) lives left 1
- t613 kill bot 1 (seat 1) → bot 5 (seat 2)
- t749 star bot 6 (seat 3)
- t750 star bot 6 (seat 3)
- t814 star bot 1 (seat 1)
- t865 died bot 1 (seat 1) lives left 2
- t865 kill bot 6 (seat 3) → bot 1 (seat 1)
- t1180 died bot 5 (seat 2) lives left 0
- t1180 kill bot 1 (seat 1) → bot 5 (seat 2)
- later star pickups omitted (kept the first 8)
