# Round 3320 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.767e-04. entropy 0.0070.

Partition: 7 4 3 1 / 5 0 6 2

PPO: 0:-0.073 1:0.040 2:-0.110 3:0.032 4:-0.530 5:0.003 6:-0.031 7:-0.426

Reward terms, mean per network seat: dense +2.31, taken_out -17.85, place -12.50, idle -6.38, star_denied -0.56, total -34.97, idle windows 12.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 396931743  ended tick 1200

7/cloak P1 17 (k1 s4 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 3/cloak P2 8 (k0 s2 L2 d1) | 1/boost P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | cloak | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 3 | True | 4 | 58.50 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -61.50 |
| 2 | 3 net 3 locked | cloak | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 1 | -35.42 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -63.50 |

Highlights:
- t267 star bot 7 (seat 0)
- t314 star bot 7 (seat 0)
- t388 star bot 7 (seat 0)
- t431 star bot 7 (seat 0)
- t631 died bot 3 (seat 2) lives left 2
- t631 kill bot 7 (seat 0) → bot 3 (seat 2)
- t955 star bot 3 (seat 2)
- t1001 star bot 3 (seat 2)

## Match 2  seed 505953812  ended tick 1200

5/shield P4 5 (k1 s0 L1 d2) | 0/shield P1 10 (k2 s0 L2 d1) | 6/shield P3 6 (k0 s0 L3 d0) | 2/pierce P2 7 (k1 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 6 | -112.68 |
| 1 | 0 net 0 locked | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 19 | 10.30 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -52.00 |
| 3 | 2 net 2 locked | pierce | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 4 | -23.49 |

Highlights:
- t586 died bot 5 (seat 0) lives left 2
- t586 kill bot 0 (seat 1) → bot 5 (seat 0)
- t650 died bot 0 (seat 1) lives left 2
- t650 kill bot 2 (seat 3) → bot 0 (seat 1)
- t896 died bot 2 (seat 3) lives left 2
- t896 kill bot 5 (seat 0) → bot 2 (seat 3)
- t1052 died bot 5 (seat 0) lives left 1
- t1052 kill bot 0 (seat 1) → bot 5 (seat 0)
