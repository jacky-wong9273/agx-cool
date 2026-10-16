# Round 2540 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.642e-04. entropy 0.0077.

Partition: 6 7 5 4 / 3 0 2 1

PPO: 0:-0.122 1:-0.038 2:-0.087 3:-0.006 4:0.009 5:-0.133 6:-0.211 7:-0.024

Reward terms, mean per network seat: dense +1.12, taken_out -42.98, place -12.50, idle -1.94, star_denied -0.47, total -56.76, idle windows 3.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 13964276  ended tick 1200

6/shield P2 6 (k0 s0 L3 d0) | 7/shield P4 0 (k0 s0 L0 d3) | 5/shield P3 5 (k1 s0 L1 d2) | 4/shield P1 7 (k1 s0 L2 d1)

m1 tally  kills=2 deaths=6 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 3 | -2.00 |
| 1 | 7 net 7 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 3 | 0 | False | 2 | -155.72 |
| 2 | 5 net 5 free | shield | P3 | 5 | 1 | 0 | 1 | 2 | 1 | 3 | True | 2 | -124.48 |
| 3 | 4 net 4 free | shield | P1 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 3 | 15.10 |

Highlights:
- t356 died bot 5 (seat 2) lives left 2 (own_bomb)
- t365 died bot 7 (seat 1) lives left 2 (own_bomb)
- t500 died bot 5 (seat 2) lives left 1
- t500 kill bot 4 (seat 3) → bot 5 (seat 2)
- t614 died bot 7 (seat 1) lives left 1 (own_bomb)
- t683 died bot 4 (seat 3) lives left 2
- t683 kill bot 5 (seat 2) → bot 4 (seat 3)
- t1077 died bot 7 (seat 1) lives left 0 (own_bomb)

## Match 2  seed 913835134  ended tick 1200

3/cloak P2 13 (k1 s2 L3 d0) | 0/shield P4 2 (k0 s0 L1 d2) | 2/pierce P3 9 (k1 s1 L2 d1) | 1/boost P1 14 (k2 s2 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 13 | 1 | 2 | 3 | 0 | 0 | 2 | True | 10 | 0.25 |
| 1 | 0 net 0 locked | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 5 | -147.47 |
| 2 | 2 net 2 locked | pierce | P3 | 9 | 1 | 1 | 2 | 1 | 0 | 2 | True | 4 | -83.64 |
| 3 | 1 net 1 locked | boost | P1 | 14 | 2 | 2 | 2 | 1 | 0 | 2 | True | 2 | 43.84 |

Highlights:
- t213 star bot 1 (seat 3)
- t311 star bot 2 (seat 2)
- t351 died bot 0 (seat 1) lives left 2
- t351 kill bot 1 (seat 3) → bot 0 (seat 1)
- t357 died bot 2 (seat 2) lives left 2
- t357 kill bot 3 (seat 0) → bot 2 (seat 2)
- t589 died bot 0 (seat 1) lives left 1
- t589 kill bot 1 (seat 3) → bot 0 (seat 1)
- t1055 died bot 1 (seat 3) lives left 2
- t1055 kill bot 2 (seat 2) → bot 1 (seat 3)
- t1117 star bot 3 (seat 0)
- t1140 star bot 1 (seat 3)
- t1154 star bot 3 (seat 0)
