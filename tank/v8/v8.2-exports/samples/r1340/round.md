# Round 1340 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.608e-04. entropy 0.0088.

Partition: 1 6 2 3 / 0 4 7 5

PPO: 0:-0.096 1:-0.037 2:-0.060 3:0.021 4:1.410 5:-0.049 6:-0.420 7:-0.180

Reward terms, mean per network seat: dense +4.31, taken_out -16.58, place -12.50, idle -6.00, star_denied -1.78, total -32.55, idle windows 12.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 558639346  ended tick 1200

1/boost P2 14 (k0 s5 L2 d1) | 6/pierce P3 12 (k0 s4 L2 d1) | 2/pierce P1 27 (k3 s6 L3 d0) | 3/cloak P4 2 (k0 s0 L1 d2)

m1 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 14 | 0 | 5 | 2 | 1 | 0 | 1 | True | 3 | -25.71 |
| 1 | 6 net 6 free | pierce | P3 | 12 | 0 | 4 | 2 | 1 | 0 | 1 | True | 13 | -68.05 |
| 2 | 2 net 2 locked | pierce | P1 | 27 | 3 | 6 | 3 | 0 | 0 | 1 | True | 2 | 66.75 |
| 3 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 2 | True | 17 | -154.88 |

Highlights:
- t153 died bot 3 (seat 3) lives left 2
- t153 kill bot 2 (seat 2) → bot 3 (seat 3)
- t215 star bot 6 (seat 1)
- t250 star bot 6 (seat 1)
- t362 star bot 1 (seat 0)
- t398 star bot 1 (seat 0)
- t421 star bot 1 (seat 0)
- t445 star bot 2 (seat 2)
- t450 star bot 2 (seat 2)
- t500 star bot 1 (seat 0)
- t730 died bot 3 (seat 3) lives left 1 (own_bomb)
- t778 died bot 1 (seat 0) lives left 2
- t778 kill bot 2 (seat 2) → bot 1 (seat 0)
- t873 died bot 6 (seat 1) lives left 2
- t873 kill bot 2 (seat 2) → bot 6 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 167664613  ended tick 1200

0/shield P2 6 (k0 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 7/shield P4 6 (k0 s0 L3 d0) | 5/shield P1 14 (k0 s4 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 23 | -46.83 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 8 | -38.83 |
| 2 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 21 | -45.83 |
| 3 | 5 net 5 free | shield | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 2 | True | 9 | 53.00 |

Highlights:
- t424 star bot 5 (seat 3)
- t452 star bot 5 (seat 3)
- t474 star bot 5 (seat 3)
- t585 star bot 5 (seat 3)
