# Round 6180 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.870e-04. entropy 0.0044.

Partition: 5 3 1 0 / 7 6 4 2

PPO: 0:-0.064 1:-0.043 2:-0.079 3:-0.010 4:0.174 5:-0.463 6:-0.046 7:0.100

Reward terms, mean per network seat: dense +2.00, taken_out -8.22, place -12.50, idle -3.00, star_denied -0.66, total -22.37, idle windows 6.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 284265960  ended tick 1200

5/shield P1 13 (k1 s2 L3 d0) | 3/cloak P2 11 (k1 s2 L2 d1) | 1/boost P4 6 (k0 s0 L3 d0) | 0/shield P3 6 (k0 s1 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 3 | True | 1 | 55.75 |
| 1 | 3 net 3 locked | cloak | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 3 | True | 1 | -19.93 |
| 2 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -69.25 |
| 3 | 0 net 0 locked | shield | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 1 | -59.61 |

Highlights:
- t272 star bot 3 (seat 1)
- t390 star bot 0 (seat 3)
- t875 died bot 3 (seat 1) lives left 2
- t875 kill bot 5 (seat 0) → bot 3 (seat 1)
- t883 star bot 5 (seat 0)
- t967 died bot 0 (seat 3) lives left 2
- t967 kill bot 3 (seat 1) → bot 0 (seat 3)
- t970 star bot 3 (seat 1)
- t1121 star bot 5 (seat 0)

## Match 2  seed 945590205  ended tick 1200

7/shield P1 9 (k1 s0 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0) | 2/pierce P2 8 (k0 s2 L2 d1)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 12 | 45.50 |
| 1 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 13 | -57.00 |
| 2 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 2 | -52.00 |
| 3 | 2 net 2 locked | pierce | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 3 | -22.43 |

Highlights:
- t836 star bot 2 (seat 3)
- t847 star bot 2 (seat 3)
- t897 died bot 2 (seat 3) lives left 2
- t897 kill bot 7 (seat 0) → bot 2 (seat 3)
