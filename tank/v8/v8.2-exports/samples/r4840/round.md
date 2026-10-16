# Round 4840 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.727e-04. entropy 0.0056.

Partition: 5 0 4 3 / 1 6 7 2

PPO: 0:0.011 1:0.003 2:-0.047 3:-0.012 4:-0.118 5:0.102 6:-0.044 7:0.130

Reward terms, mean per network seat: dense +7.56, taken_out -23.80, place -12.50, idle -2.69, star_denied -2.62, total -34.05, idle windows 5.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 266538311  ended tick 1200

5/shield P2 12 (k2 s1 L2 d1) | 0/shield P3 11 (k1 s2 L2 d1) | 4/shield P4 4 (k0 s0 L2 d1) | 3/cloak P1 38 (k0 s16 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 12 | 2 | 1 | 2 | 1 | 0 | 1 | True | 1 | -35.73 |
| 1 | 0 net 0 locked | shield | P3 | 11 | 1 | 2 | 2 | 1 | 0 | 3 | True | 1 | -45.36 |
| 2 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 10 | -106.45 |
| 3 | 3 net 3 locked | cloak | P1 | 38 | 0 | 16 | 3 | 0 | 0 | 1 | True | 2 | 79.25 |

Highlights:
- t130 star bot 3 (seat 3)
- t203 star bot 3 (seat 3)
- t306 star bot 0 (seat 1)
- t416 star bot 3 (seat 3)
- t428 star bot 3 (seat 3)
- t489 star bot 0 (seat 1)
- t501 star bot 3 (seat 3)
- t504 star bot 5 (seat 0)
- t609 died bot 5 (seat 0) lives left 2
- t609 kill bot 0 (seat 1) → bot 5 (seat 0)
- t650 died bot 4 (seat 2) lives left 2
- t650 kill bot 5 (seat 0) → bot 4 (seat 2)
- t1133 died bot 0 (seat 1) lives left 2
- t1133 kill bot 5 (seat 0) → bot 0 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 685931329  ended tick 1200

1/boost P4 7 (k1 s0 L2 d1) | 6/shield P1 21 (k1 s7 L2 d1) | 7/shield P3 8 (k0 s2 L2 d1) | 2/pierce P2 10 (k2 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 10 | -83.33 |
| 1 | 6 net 6 free | shield | P1 | 21 | 1 | 7 | 2 | 1 | 0 | 1 | True | 0 | 26.58 |
| 2 | 7 net 7 free | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 11 | -68.06 |
| 3 | 2 net 2 locked | pierce | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 1 | True | 8 | -39.30 |

Highlights:
- t97 star bot 6 (seat 1)
- t436 star bot 6 (seat 1)
- t539 star bot 6 (seat 1)
- t575 died bot 6 (seat 1) lives left 2
- t575 kill bot 2 (seat 3) → bot 6 (seat 1)
- t614 died bot 2 (seat 3) lives left 2
- t614 kill bot 1 (seat 0) → bot 2 (seat 3)
- t687 star bot 6 (seat 1)
- t700 star bot 6 (seat 1)
- t719 star bot 6 (seat 1)
- t732 star bot 6 (seat 1)
- t899 died bot 7 (seat 2) lives left 2
- t899 kill bot 2 (seat 3) → bot 7 (seat 2)
- t990 died bot 1 (seat 0) lives left 2
- t990 kill bot 6 (seat 1) → bot 1 (seat 0)
- t1024 star bot 7 (seat 2)
- later star pickups omitted (kept the first 8)
