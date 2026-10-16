# Round 7660 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.162e-04. entropy 0.0031.

Partition: 0 1 2 6 / 7 3 4 5

PPO: 0:-0.046 1:0.023 2:0.019 3:-0.037 4:-0.005 5:0.040 6:0.095 7:1.804

Reward terms, mean per network seat: dense +2.62, taken_out -17.64, place -12.50, idle -6.25, star_denied -0.75, total -34.52, idle windows 12.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 237714679  ended tick 1200

0/shield P2 10 (k0 s3 L2 d1) | 1/boost P4 6 (k0 s0 L3 d0) | 2/pierce P1 17 (k1 s4 L3 d0) | 6/shield P3 8 (k0 s1 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 2 | True | 6 | -44.31 |
| 1 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -73.00 |
| 2 | 2 net 2 locked | pierce | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 2 | True | 9 | 55.00 |
| 3 | 6 net 6 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 11 | -45.75 |

Highlights:
- t339 died bot 0 (seat 0) lives left 2
- t339 kill bot 2 (seat 2) → bot 0 (seat 0)
- t422 star bot 6 (seat 3)
- t431 star bot 2 (seat 2)
- t525 star bot 2 (seat 2)
- t548 star bot 0 (seat 0)
- t554 star bot 2 (seat 2)
- t1136 star bot 2 (seat 2)
- t1199 star bot 0 (seat 0)
- t1200 star bot 0 (seat 0)

## Match 2  seed 884965369  ended tick 1200

7/shield P4 0 (k0 s0 L0 d3) | 3/cloak P2 9 (k1 s0 L3 d0) | 4/shield P1 10 (k2 s0 L2 d1) | 5/shield P3 9 (k1 s0 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 7 | -153.83 |
| 1 | 3 net 3 locked | cloak | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 20 | -27.50 |
| 2 | 4 net 4 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 11 | 37.74 |
| 3 | 5 net 5 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 14 | -24.50 |

Highlights:
- t337 died bot 7 (seat 0) lives left 2
- t337 kill bot 4 (seat 2) → bot 7 (seat 0)
- t721 died bot 7 (seat 0) lives left 1
- t721 kill bot 4 (seat 2) → bot 7 (seat 0)
- t1070 died bot 4 (seat 2) lives left 2
- t1070 kill bot 3 (seat 1) → bot 4 (seat 2)
- t1087 died bot 7 (seat 0) lives left 0
- t1087 kill bot 5 (seat 3) → bot 7 (seat 0)
