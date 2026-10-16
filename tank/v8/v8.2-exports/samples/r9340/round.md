# Round 9340 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.096e-04. entropy 0.0016.

Partition: 1 7 5 6 / 4 0 3 2

PPO: 0:0.026 1:-0.035 2:-0.133 3:0.026 4:0.169 5:-0.441 6:0.003 7:-0.022

Reward terms, mean per network seat: dense +4.69, taken_out -21.13, place -12.50, idle -6.12, star_denied -1.25, total -36.32, idle windows 12.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 545277116  ended tick 1200

1/boost P4 0 (k0 s0 L0 d3) | 7/shield P3 8 (k0 s2 L2 d1) | 5/shield P1 21 (k1 s6 L3 d0) | 6/shield P2 15 (k3 s0 L3 d0)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 1 | -205.44 |
| 1 | 7 net 7 free | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 3 | -54.40 |
| 2 | 5 net 5 free | shield | P1 | 21 | 1 | 6 | 3 | 0 | 0 | 3 | True | 2 | 63.00 |
| 3 | 6 net 6 free | shield | P2 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 19 | -3.00 |

Highlights:
- t96 died bot 1 (seat 0) lives left 2
- t96 kill bot 6 (seat 3) → bot 1 (seat 0)
- t192 died bot 1 (seat 0) lives left 1
- t192 kill bot 6 (seat 3) → bot 1 (seat 0)
- t308 died bot 1 (seat 0) lives left 0
- t308 kill bot 6 (seat 3) → bot 1 (seat 0)
- t426 star bot 5 (seat 2)
- t495 star bot 5 (seat 2)
- t500 star bot 5 (seat 2)
- t554 star bot 5 (seat 2)
- t1033 star bot 5 (seat 2)
- t1035 died bot 7 (seat 1) lives left 2
- t1035 kill bot 5 (seat 2) → bot 7 (seat 1)
- t1050 star bot 5 (seat 2)
- t1129 star bot 7 (seat 1)
- t1156 star bot 7 (seat 1)

## Match 2  seed 578144166  ended tick 1200

4/shield P4 4 (k0 s0 L2 d1) | 0/shield P2 6 (k0 s0 L3 d0) | 3/cloak P1 25 (k1 s8 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 21 | -89.20 |
| 1 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -34.00 |
| 2 | 3 net 3 locked | cloak | P1 | 25 | 1 | 8 | 3 | 0 | 0 | 2 | True | 4 | 66.50 |
| 3 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -34.00 |

Highlights:
- t568 star bot 3 (seat 2)
- t623 star bot 3 (seat 2)
- t637 star bot 3 (seat 2)
- t775 star bot 3 (seat 2)
- t843 star bot 3 (seat 2)
- t885 star bot 3 (seat 2)
- t1024 died bot 4 (seat 0) lives left 2
- t1024 kill bot 3 (seat 2) → bot 4 (seat 0)
- t1037 star bot 3 (seat 2)
- t1105 star bot 3 (seat 2)
