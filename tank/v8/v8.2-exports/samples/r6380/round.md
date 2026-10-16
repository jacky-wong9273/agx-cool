# Round 6380 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.610e-04. entropy 0.0043.

Partition: 7 3 0 5 / 4 1 6 2

PPO: 0:-0.074 1:0.116 2:-0.105 3:-0.045 4:-0.238 5:-0.428 6:0.093 7:-0.044

Reward terms, mean per network seat: dense +2.19, taken_out -23.07, place -12.50, idle -4.31, star_denied -0.75, total -38.44, idle windows 8.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 713022225  ended tick 1200

7/shield P3 7 (k1 s0 L2 d1) | 3/cloak P4 4 (k0 s0 L2 d1) | 0/shield P2 10 (k0 s4 L1 d2) | 5/shield P1 19 (k3 s2 L3 d0)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 13 | -91.21 |
| 1 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 1 | -105.78 |
| 2 | 0 net 0 locked | shield | P2 | 10 | 0 | 4 | 1 | 2 | 0 | 1 | True | 3 | -58.61 |
| 3 | 5 net 5 free | shield | P1 | 19 | 3 | 2 | 3 | 0 | 0 | 1 | True | 11 | 55.50 |

Highlights:
- t270 star bot 5 (seat 3)
- t310 died bot 7 (seat 0) lives left 2
- t310 kill bot 5 (seat 3) → bot 7 (seat 0)
- t337 star bot 5 (seat 3)
- t412 died bot 3 (seat 1) lives left 2
- t412 kill bot 7 (seat 0) → bot 3 (seat 1)
- t493 died bot 0 (seat 2) lives left 2
- t493 kill bot 5 (seat 3) → bot 0 (seat 2)
- t602 star bot 0 (seat 2)
- t669 star bot 0 (seat 2)
- t936 died bot 0 (seat 2) lives left 1
- t936 kill bot 5 (seat 3) → bot 0 (seat 2)
- t1051 star bot 0 (seat 2)
- t1142 star bot 0 (seat 2)

## Match 2  seed 429814614  ended tick 1200

4/shield P2 9 (k1 s0 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1) | 2/pierce P1 10 (k0 s2 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 7 | -2.50 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | -53.50 |
| 2 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 2 | -100.94 |
| 3 | 2 net 2 locked | pierce | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 8 | 49.50 |

Highlights:
- t589 died bot 6 (seat 2) lives left 2
- t589 kill bot 4 (seat 0) → bot 6 (seat 2)
- t997 star bot 2 (seat 3)
- t1000 star bot 2 (seat 3)
