# Round 4120 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.729e-04. entropy 0.0063.

Partition: 2 4 6 3 / 1 5 7 0

PPO: 0:-0.130 1:-0.008 2:0.017 3:-0.166 4:0.389 5:-0.091 6:-0.085 7:-0.013

Reward terms, mean per network seat: dense +2.88, taken_out -29.31, place -12.50, idle -6.19, star_denied -0.75, total -45.87, idle windows 12.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 43006999  ended tick 1200

2/pierce P3 2 (k0 s0 L1 d2) | 4/pierce P4 2 (k0 s0 L1 d2) | 6/shield P2 9 (k1 s0 L3 d0) | 3/cloak P1 23 (k3 s5 L2 d1)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 21 | -140.66 |
| 1 | 4 net 4 free | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 20 | -114.82 |
| 2 | 6 net 6 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 20 | -8.25 |
| 3 | 3 net 3 locked | cloak | P1 | 23 | 3 | 5 | 2 | 1 | 1 | 1 | True | 7 | 15.46 |

Highlights:
- t157 star bot 3 (seat 3)
- t164 died bot 3 (seat 3) lives left 2 (own_bomb)
- t471 died bot 2 (seat 0) lives left 2
- t471 kill bot 3 (seat 3) → bot 2 (seat 0)
- t636 died bot 2 (seat 0) lives left 1
- t636 kill bot 3 (seat 3) → bot 2 (seat 0)
- t696 died bot 4 (seat 1) lives left 2
- t696 kill bot 6 (seat 2) → bot 4 (seat 1)
- t734 star bot 3 (seat 3)
- t750 star bot 3 (seat 3)
- t811 star bot 3 (seat 3)
- t900 star bot 3 (seat 3)
- t988 died bot 4 (seat 1) lives left 1
- t988 kill bot 3 (seat 3) → bot 4 (seat 1)

## Match 2  seed 453585961  ended tick 1200

1/boost P2 7 (k1 s0 L2 d1) | 5/shield P1 18 (k2 s3 L3 d0) | 7/shield P4 4 (k0 s0 L2 d1) | 0/shield P3 5 (k1 s0 L1 d2)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 13 | -13.47 |
| 1 | 5 net 5 free | shield | P1 | 18 | 2 | 3 | 3 | 0 | 0 | 1 | True | 2 | 59.50 |
| 2 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 10 | -68.96 |
| 3 | 0 net 0 locked | shield | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 6 | -95.77 |

Highlights:
- t167 star bot 5 (seat 1)
- t547 died bot 0 (seat 3) lives left 2
- t547 kill bot 5 (seat 1) → bot 0 (seat 3)
- t871 star bot 5 (seat 1)
- t902 star bot 5 (seat 1)
- t1045 died bot 0 (seat 3) lives left 1
- t1045 kill bot 5 (seat 1) → bot 0 (seat 3)
- t1114 died bot 1 (seat 0) lives left 2
- t1114 kill bot 0 (seat 3) → bot 1 (seat 0)
- t1182 died bot 7 (seat 2) lives left 2
- t1182 kill bot 1 (seat 0) → bot 7 (seat 2)
