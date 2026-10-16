# Round 660 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.904e-04. entropy 0.0094.

Partition: 5 7 1 4 / 6 0 3 2

PPO: 0:0.103 1:0.029 2:-0.078 3:-0.181 4:-0.049 5:0.043 6:-0.095 7:0.689

Reward terms, mean per network seat: dense +1.62, taken_out -27.49, place -12.50, idle -4.75, star_denied -0.19, total -43.31, idle windows 9.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 852315770  ended tick 1200

5/shield P3 6 (k0 s0 L3 d0) | 7/shield P4 4 (k0 s0 L2 d1) | 1/boost P2 6 (k0 s2 L1 d2) | 4/shield P1 15 (k3 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 2 | -42.00 |
| 1 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 2 | -94.67 |
| 2 | 1 net 1 locked | boost | P2 | 6 | 0 | 2 | 1 | 2 | 0 | 3 | True | 11 | -53.56 |
| 3 | 4 net 4 free | shield | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 1 | True | 7 | 54.00 |

Highlights:
- t206 star bot 1 (seat 2)
- t313 star bot 1 (seat 2)
- t412 died bot 1 (seat 2) lives left 2
- t412 kill bot 4 (seat 3) → bot 1 (seat 2)
- t724 died bot 7 (seat 1) lives left 2
- t724 kill bot 4 (seat 3) → bot 7 (seat 1)
- t1131 died bot 1 (seat 2) lives left 1
- t1131 kill bot 4 (seat 3) → bot 1 (seat 2)

## Match 2  seed 208883802  ended tick 1200

6/shield P3 4 (k0 s0 L2 d1) | 0/shield P1 15 (k3 s0 L3 d0) | 3/cloak P2 7 (k1 s0 L2 d1) | 2/pierce P4 3 (k1 s0 L0 d3)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 22 | -88.76 |
| 1 | 0 net 0 locked | shield | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 2 | 57.50 |
| 2 | 3 net 3 locked | cloak | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 22 | -45.37 |
| 3 | 2 net 2 locked | pierce | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 0 | False | 8 | -133.60 |

Highlights:
- t562 died bot 2 (seat 3) lives left 2
- t562 kill bot 0 (seat 1) → bot 2 (seat 3)
- t619 died bot 3 (seat 2) lives left 2
- t619 kill bot 2 (seat 3) → bot 3 (seat 2)
- t622 died bot 6 (seat 0) lives left 2
- t622 kill bot 3 (seat 2) → bot 6 (seat 0)
- t885 died bot 2 (seat 3) lives left 1
- t885 kill bot 0 (seat 1) → bot 2 (seat 3)
- t1127 died bot 2 (seat 3) lives left 0
- t1127 kill bot 0 (seat 1) → bot 2 (seat 3)
