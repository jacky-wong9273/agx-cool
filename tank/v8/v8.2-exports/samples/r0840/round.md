# Round 840 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.845e-04. entropy 0.0092.

Partition: 4 0 2 1 / 6 3 7 5

PPO: 0:-0.064 1:-0.089 2:-0.120 3:0.040 4:-0.038 5:-0.043 6:-0.159 7:-0.626

Reward terms, mean per network seat: dense +2.50, taken_out -33.01, place -12.50, idle -3.88, star_denied -0.75, total -47.64, idle windows 7.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 304810247  ended tick 1200

4/cloak P4 5 (k1 s0 L1 d2) | 0/shield P1 14 (k2 s2 L2 d1) | 2/pierce P2 11 (k1 s3 L1 d2) | 1/boost P3 6 (k0 s0 L3 d0)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | cloak | P4 | 5 | 1 | 0 | 1 | 2 | 1 | 3 | True | 6 | -139.74 |
| 1 | 0 net 0 locked | shield | P1 | 14 | 2 | 2 | 2 | 1 | 0 | 3 | True | 5 | 32.35 |
| 2 | 2 net 2 locked | pierce | P2 | 11 | 1 | 3 | 1 | 2 | 0 | 3 | True | 3 | -46.29 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 16 | -50.25 |

Highlights:
- t258 star bot 2 (seat 2)
- t293 died bot 4 (seat 0) lives left 2 (own_bomb)
- t327 star bot 2 (seat 2)
- t361 star bot 2 (seat 2)
- t538 died bot 2 (seat 2) lives left 2
- t538 kill bot 0 (seat 1) → bot 2 (seat 2)
- t752 died bot 4 (seat 0) lives left 1
- t752 kill bot 0 (seat 1) → bot 4 (seat 0)
- t906 died bot 0 (seat 1) lives left 2
- t906 kill bot 2 (seat 2) → bot 0 (seat 1)
- t1045 star bot 0 (seat 1)
- t1055 star bot 0 (seat 1)
- t1065 died bot 2 (seat 2) lives left 1
- t1065 kill bot 4 (seat 0) → bot 2 (seat 2)

## Match 2  seed 563226280  ended tick 1200

6/shield P4 0 (k0 s0 L0 d3) | 3/cloak P3 6 (k0 s0 L3 d0) | 7/shield P1 19 (k3 s2 L3 d0) | 5/shield P2 6 (k0 s1 L2 d1)

m2 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 5 | -158.09 |
| 1 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -51.75 |
| 2 | 7 net 7 free | shield | P1 | 19 | 3 | 2 | 3 | 0 | 0 | 1 | True | 1 | 61.25 |
| 3 | 5 net 5 free | shield | P2 | 6 | 0 | 1 | 2 | 1 | 1 | 2 | True | 5 | -28.56 |

Highlights:
- t393 star bot 7 (seat 2)
- t405 star bot 7 (seat 2)
- t471 died bot 6 (seat 0) lives left 2
- t471 kill bot 7 (seat 2) → bot 6 (seat 0)
- t644 star bot 5 (seat 3)
- t816 died bot 6 (seat 0) lives left 1
- t816 kill bot 7 (seat 2) → bot 6 (seat 0)
- t850 died bot 5 (seat 3) lives left 2 (own_bomb)
- t907 died bot 6 (seat 0) lives left 0
- t907 kill bot 7 (seat 2) → bot 6 (seat 0)
