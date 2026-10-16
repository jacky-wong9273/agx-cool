# Round 5260 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.134e-04. entropy 0.0053.

Partition: 7 6 4 1 / 0 5 2 3

PPO: 0:-0.019 1:-0.036 2:-0.009 3:0.015 4:-0.473 5:0.710 6:-0.019 7:-0.108

Reward terms, mean per network seat: dense +4.12, taken_out -21.18, place -12.50, idle -3.62, star_denied -1.22, total -34.40, idle windows 7.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 519168806  ended tick 1200

7/shield P3 6 (k0 s0 L3 d0) | 6/shield P2 7 (k1 s0 L2 d1) | 4/shield P1 9 (k1 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 19 | -49.50 |
| 1 | 6 net 6 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 10 | -20.46 |
| 2 | 4 net 4 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 5 | 50.00 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 3 | -90.99 |

Highlights:
- t813 died bot 1 (seat 3) lives left 2
- t813 kill bot 6 (seat 1) → bot 1 (seat 3)
- t999 died bot 6 (seat 1) lives left 2
- t999 kill bot 4 (seat 2) → bot 6 (seat 1)

## Match 2  seed 689402548  ended tick 1200

0/shield P1 31 (k3 s8 L3 d0) | 5/shield P4 5 (k1 s0 L1 d2) | 2/pierce P2 11 (k1 s2 L2 d1) | 3/cloak P3 8 (k0 s3 L1 d2)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 31 | 3 | 8 | 3 | 0 | 0 | 1 | True | 4 | 70.75 |
| 1 | 5 net 5 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 10 | -117.69 |
| 2 | 2 net 2 locked | pierce | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 2 | True | 4 | -38.07 |
| 3 | 3 net 3 locked | cloak | P3 | 8 | 0 | 3 | 1 | 2 | 0 | 2 | True | 3 | -79.22 |

Highlights:
- t308 star bot 0 (seat 0)
- t351 star bot 0 (seat 0)
- t483 died bot 5 (seat 1) lives left 2
- t483 kill bot 0 (seat 0) → bot 5 (seat 1)
- t485 star bot 0 (seat 0)
- t491 star bot 2 (seat 2)
- t534 star bot 3 (seat 3)
- t548 died bot 2 (seat 2) lives left 2
- t548 kill bot 0 (seat 0) → bot 2 (seat 2)
- t556 star bot 0 (seat 0)
- t632 star bot 0 (seat 0)
- t671 star bot 3 (seat 3)
- t910 died bot 3 (seat 3) lives left 2
- t910 kill bot 5 (seat 1) → bot 3 (seat 3)
- t1012 died bot 3 (seat 3) lives left 1
- t1012 kill bot 2 (seat 2) → bot 3 (seat 3)
- t1097 died bot 5 (seat 1) lives left 1
- t1097 kill bot 0 (seat 0) → bot 5 (seat 1)
- later star pickups omitted (kept the first 8)
