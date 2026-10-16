# Round 5160 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.275e-04. entropy 0.0054.

Partition: 5 3 6 7 / 2 4 1 0

PPO: 0:-0.024 1:-0.060 2:-0.103 3:0.001 4:0.459 5:-0.078 6:0.130 7:-0.063

Reward terms, mean per network seat: dense +0.50, taken_out -9.89, place -12.50, idle -6.19, star_denied -0.09, total -28.17, idle windows 12.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 323100506  ended tick 1200

5/shield P2 7 (k1 s0 L2 d1) | 3/cloak P1 8 (k0 s1 L3 d0) | 6/shield P3 7 (k1 s0 L2 d1) | 7/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 8 | -35.91 |
| 1 | 3 net 3 locked | cloak | P1 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 2 | 51.00 |
| 2 | 6 net 6 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 2 | -55.18 |
| 3 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 18 | -70.25 |

Highlights:
- t162 star bot 3 (seat 1)
- t657 died bot 6 (seat 2) lives left 2
- t657 kill bot 5 (seat 0) → bot 6 (seat 2)
- t1045 died bot 5 (seat 0) lives left 2
- t1045 kill bot 6 (seat 2) → bot 5 (seat 0)

## Match 2  seed 295830441  ended tick 1200

2/pierce P1 9 (k1 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1) | 1/boost P2 6 (k0 s0 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 7 | 49.00 |
| 1 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 14 | -100.04 |
| 2 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -32.00 |
| 3 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -32.00 |

Highlights:
- t727 died bot 4 (seat 1) lives left 2
- t727 kill bot 2 (seat 0) → bot 4 (seat 1)
