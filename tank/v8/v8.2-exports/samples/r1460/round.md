# Round 1460 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.535e-04. entropy 0.0087.

Partition: 4 0 5 2 / 3 7 1 6

PPO: 0:0.023 1:-0.200 2:-0.007 3:0.027 4:2.143 5:-0.099 6:-0.043 7:0.104

Reward terms, mean per network seat: dense +2.81, taken_out -25.14, place -12.50, idle -3.06, star_denied -0.91, total -38.79, idle windows 6.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 813942724  ended tick 1200

4/shield P4 6 (k2 s0 L0 d3) | 0/shield P1 15 (k3 s2 L1 d2) | 5/shield P3 12 (k0 s3 L3 d0) | 2/pierce P2 14 (k0 s5 L2 d1)

m1 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 6 | 2 | 0 | 0 | 3 | 0 | 0 | False | 9 | -147.39 |
| 1 | 0 net 0 locked | shield | P1 | 15 | 3 | 2 | 1 | 2 | 1 | 3 | True | 3 | 11.60 |
| 2 | 5 net 5 free | shield | P3 | 12 | 0 | 3 | 3 | 0 | 0 | 2 | True | 7 | -40.75 |
| 3 | 2 net 2 locked | pierce | P2 | 14 | 0 | 5 | 2 | 1 | 0 | 3 | True | 1 | -12.70 |

Highlights:
- t92 star bot 2 (seat 3)
- t152 star bot 2 (seat 3)
- t287 died bot 4 (seat 0) lives left 2
- t287 kill bot 0 (seat 1) → bot 4 (seat 0)
- t303 star bot 2 (seat 3)
- t426 star bot 0 (seat 1)
- t549 died bot 0 (seat 1) lives left 2
- t549 kill bot 4 (seat 0) → bot 0 (seat 1)
- t743 died bot 4 (seat 0) lives left 1
- t743 kill bot 0 (seat 1) → bot 4 (seat 0)
- t954 died bot 2 (seat 3) lives left 2
- t954 kill bot 4 (seat 0) → bot 2 (seat 3)
- t1012 star bot 5 (seat 2)
- t1050 star bot 0 (seat 1)
- t1050 star bot 5 (seat 2)
- t1100 star bot 2 (seat 3)
- t1133 died bot 4 (seat 0) lives left 0
- t1133 kill bot 0 (seat 1) → bot 4 (seat 0)
- t1133 died bot 0 (seat 1) lives left 1 (own_bomb)
- later star pickups omitted (kept the first 8)

## Match 2  seed 260858315  ended tick 1200

3/cloak P2 6 (k0 s0 L3 d0) | 7/shield P3 4 (k0 s0 L2 d1) | 1/boost P1 9 (k1 s0 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -10.00 |
| 1 | 7 net 7 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 2 | -71.30 |
| 2 | 1 net 1 locked | boost | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 3 | 50.00 |
| 3 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 4 | -89.80 |

Highlights:
- t607 died bot 6 (seat 3) lives left 2
- t607 kill bot 1 (seat 2) → bot 6 (seat 3)
- t964 died bot 7 (seat 1) lives left 2 (own_bomb)
