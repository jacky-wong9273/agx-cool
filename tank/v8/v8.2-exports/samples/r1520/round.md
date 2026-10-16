# Round 1520 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.497e-04. entropy 0.0086.

Partition: 5 2 0 3 / 4 6 1 7

PPO: 0:-0.048 1:-0.163 2:0.021 3:-0.070 4:0.629 5:-0.241 6:-0.215 7:-0.044

Reward terms, mean per network seat: dense +2.31, taken_out -18.64, place -12.50, idle -5.31, star_denied -0.56, total -34.70, idle windows 10.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 55830818  ended tick 1200

5/shield P2 10 (k2 s0 L2 d1) | 2/pierce P3 7 (k1 s0 L2 d1) | 0/shield P1 16 (k2 s3 L2 d1) | 3/cloak P4 2 (k0 s0 L1 d2)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 0 | False | 3 | 0.13 |
| 1 | 2 net 2 locked | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 9 | -72.67 |
| 2 | 0 net 0 locked | shield | P1 | 16 | 2 | 3 | 2 | 1 | 0 | 2 | True | 7 | 32.15 |
| 3 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 15 | -114.66 |

Highlights:
- t488 star bot 0 (seat 2)
- t500 star bot 0 (seat 2)
- t514 star bot 0 (seat 2)
- t644 died bot 3 (seat 3) lives left 2
- t644 kill bot 5 (seat 0) → bot 3 (seat 3)
- t784 died bot 2 (seat 1) lives left 2
- t784 kill bot 0 (seat 2) → bot 2 (seat 1)
- t872 died bot 0 (seat 2) lives left 2
- t872 kill bot 5 (seat 0) → bot 0 (seat 2)
- t1111 died bot 3 (seat 3) lives left 1
- t1111 kill bot 2 (seat 1) → bot 3 (seat 3)
- t1183 died bot 5 (seat 0) lives left 2
- t1183 kill bot 0 (seat 2) → bot 5 (seat 0)

## Match 2  seed 245325250  ended tick 1200

4/shield P3 7 (k1 s0 L2 d1) | 6/shield P2 9 (k1 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 7/shield P1 12 (k0 s3 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 20 | -54.23 |
| 1 | 6 net 6 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 13 | -5.25 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 15 | -117.11 |
| 3 | 7 net 7 free | shield | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 2 | True | 3 | 54.00 |

Highlights:
- t229 died bot 1 (seat 2) lives left 2
- t229 kill bot 4 (seat 0) → bot 1 (seat 2)
- t877 star bot 7 (seat 3)
- t939 star bot 7 (seat 3)
- t973 star bot 7 (seat 3)
- t1146 died bot 4 (seat 0) lives left 2
- t1146 kill bot 6 (seat 1) → bot 4 (seat 0)
