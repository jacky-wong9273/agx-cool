# Round 2560 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.622e-04. entropy 0.0077.

Partition: 3 4 5 6 / 2 0 7 1

PPO: 0:-0.099 1:0.007 2:0.035 3:-0.086 4:0.018 5:-0.335 6:1.149 7:0.049

Reward terms, mean per network seat: dense +3.25, taken_out -25.22, place -12.50, idle -4.38, star_denied -0.75, total -39.60, idle windows 8.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 944724376  ended tick 1200

3/cloak P2 10 (k2 s1 L1 d2) | 4/shield P3 7 (k1 s0 L2 d1) | 5/shield P4 4 (k0 s0 L2 d1) | 6/shield P1 19 (k3 s4 L1 d2)

m1 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 10 | 2 | 1 | 1 | 2 | 0 | 3 | True | 13 | -62.66 |
| 1 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 4 | -47.77 |
| 2 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 4 | -64.75 |
| 3 | 6 net 6 free | shield | P1 | 19 | 3 | 4 | 1 | 2 | 0 | 1 | True | 8 | -31.02 |

Highlights:
- t104 died bot 6 (seat 3) lives left 2
- t104 kill bot 3 (seat 0) → bot 6 (seat 3)
- t468 died bot 6 (seat 3) lives left 1
- t468 kill bot 3 (seat 0) → bot 6 (seat 3)
- t556 died bot 3 (seat 0) lives left 2
- t556 kill bot 4 (seat 1) → bot 3 (seat 0)
- t819 star bot 6 (seat 3)
- t854 star bot 6 (seat 3)
- t885 star bot 3 (seat 0)
- t911 died bot 3 (seat 0) lives left 1
- t911 kill bot 6 (seat 3) → bot 3 (seat 0)
- t951 star bot 6 (seat 3)
- t963 star bot 6 (seat 3)
- t1134 died bot 4 (seat 1) lives left 2
- t1134 kill bot 6 (seat 3) → bot 4 (seat 1)
- t1200 died bot 5 (seat 2) lives left 2
- t1200 kill bot 6 (seat 3) → bot 5 (seat 2)

## Match 2  seed 452579920  ended tick 1200

2/pierce P3 9 (k1 s0 L3 d0) | 0/shield P4 4 (k0 s0 L2 d1) | 7/shield P1 11 (k1 s2 L2 d1) | 1/boost P2 9 (k1 s1 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 16 | -45.75 |
| 1 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 7 | -101.49 |
| 2 | 7 net 7 free | shield | P1 | 11 | 1 | 2 | 2 | 1 | 0 | 3 | True | 2 | 51.16 |
| 3 | 1 net 1 locked | boost | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 2 | True | 16 | -14.47 |

Highlights:
- t357 star bot 7 (seat 2)
- t509 star bot 7 (seat 2)
- t649 died bot 0 (seat 1) lives left 2
- t649 kill bot 2 (seat 0) → bot 0 (seat 1)
- t1105 died bot 1 (seat 3) lives left 2
- t1105 kill bot 7 (seat 2) → bot 1 (seat 3)
- t1167 died bot 7 (seat 2) lives left 2
- t1167 kill bot 1 (seat 3) → bot 7 (seat 2)
- t1178 star bot 1 (seat 3)
