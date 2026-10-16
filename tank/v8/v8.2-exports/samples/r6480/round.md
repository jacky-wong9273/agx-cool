# Round 6480 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.483e-04. entropy 0.0042.

Partition: 0 2 1 5 / 7 3 6 4

PPO: 0:0.067 1:-0.112 2:0.002 3:-0.015 4:0.021 5:-0.035 6:0.420 7:0.070

Reward terms, mean per network seat: dense +8.56, taken_out -29.00, place -12.50, idle -2.44, star_denied -2.81, total -38.19, idle windows 4.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 120486699  ended tick 1200

0/shield P1 36 (k0 s16 L2 d1) | 2/pierce P4 4 (k0 s0 L2 d1) | 1/boost P3 7 (k1 s0 L2 d1) | 5/shield P2 15 (k3 s1 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 36 | 0 | 16 | 2 | 1 | 0 | 3 | True | 3 | 69.87 |
| 1 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 10 | -109.21 |
| 2 | 1 net 1 locked | boost | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 10 | -92.82 |
| 3 | 5 net 5 free | shield | P2 | 15 | 3 | 1 | 2 | 1 | 0 | 3 | True | 3 | -32.76 |

Highlights:
- t202 star bot 5 (seat 3)
- t293 died bot 1 (seat 2) lives left 2
- t293 kill bot 5 (seat 3) → bot 1 (seat 2)
- t313 star bot 0 (seat 0)
- t337 star bot 0 (seat 0)
- t400 star bot 0 (seat 0)
- t457 star bot 0 (seat 0)
- t500 star bot 0 (seat 0)
- t552 star bot 0 (seat 0)
- t574 died bot 2 (seat 1) lives left 2
- t574 kill bot 5 (seat 3) → bot 2 (seat 1)
- t594 died bot 5 (seat 3) lives left 2
- t594 kill bot 1 (seat 2) → bot 5 (seat 3)
- t602 star bot 0 (seat 0)
- t1100 died bot 0 (seat 0) lives left 2
- t1100 kill bot 5 (seat 3) → bot 0 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 814583739  ended tick 1200

7/shield P4 10 (k2 s0 L2 d1) | 3/cloak P3 12 (k0 s4 L2 d1) | 6/boost P1 17 (k1 s6 L1 d2) | 4/shield P2 15 (k1 s3 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 8 | -85.56 |
| 1 | 3 net 3 locked | cloak | P3 | 12 | 0 | 4 | 2 | 1 | 0 | 1 | True | 2 | -68.53 |
| 2 | 6 net 6 free | boost | P1 | 17 | 1 | 6 | 1 | 2 | 0 | 2 | True | 1 | 8.98 |
| 3 | 4 net 4 free | shield | P2 | 15 | 1 | 3 | 3 | 0 | 0 | 1 | True | 2 | 4.50 |

Highlights:
- t253 star bot 6 (seat 2)
- t328 star bot 4 (seat 3)
- t388 died bot 6 (seat 2) lives left 2
- t388 kill bot 4 (seat 3) → bot 6 (seat 2)
- t466 star bot 3 (seat 1)
- t538 star bot 6 (seat 2)
- t559 star bot 6 (seat 2)
- t574 star bot 3 (seat 1)
- t600 star bot 3 (seat 1)
- t650 star bot 6 (seat 2)
- t744 died bot 3 (seat 1) lives left 2
- t744 kill bot 7 (seat 0) → bot 3 (seat 1)
- t899 died bot 7 (seat 0) lives left 2
- t899 kill bot 6 (seat 2) → bot 7 (seat 0)
- t1118 died bot 6 (seat 2) lives left 1
- t1118 kill bot 7 (seat 0) → bot 6 (seat 2)
- later star pickups omitted (kept the first 8)
