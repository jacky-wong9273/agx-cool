# Round 3940 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.972e-04. entropy 0.0065.

Partition: 7 2 5 3 / 6 1 4 0

PPO: 0:-0.119 1:-0.019 2:0.076 3:0.110 4:-0.039 5:0.055 6:-0.213 7:0.326

Reward terms, mean per network seat: dense +0.75, taken_out -27.87, place -12.50, idle -5.19, star_denied -0.19, total -44.99, idle windows 10.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 674593333  ended tick 1200

7/shield P3 5 (k1 s0 L1 d2) | 2/pierce P1 10 (k2 s0 L2 d1) | 5/shield P4 5 (k1 s0 L1 d2) | 3/cloak P2 7 (k1 s0 L2 d1)

m1 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 5 | 1 | 0 | 1 | 2 | 1 | 3 | True | 9 | -97.99 |
| 1 | 2 net 2 locked | pierce | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 11 | 21.06 |
| 2 | 5 net 5 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 5 | -106.68 |
| 3 | 3 net 3 locked | cloak | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 8 | -36.19 |

Highlights:
- t609 died bot 5 (seat 2) lives left 2
- t609 kill bot 2 (seat 1) → bot 5 (seat 2)
- t615 died bot 7 (seat 0) lives left 2 (own_bomb)
- t700 died bot 3 (seat 3) lives left 2
- t700 kill bot 7 (seat 0) → bot 3 (seat 3)
- t804 died bot 2 (seat 1) lives left 2
- t804 kill bot 5 (seat 2) → bot 2 (seat 1)
- t977 died bot 5 (seat 2) lives left 1
- t977 kill bot 2 (seat 1) → bot 5 (seat 2)
- t1117 died bot 7 (seat 0) lives left 1
- t1117 kill bot 3 (seat 3) → bot 7 (seat 0)

## Match 2  seed 448112242  ended tick 1200

6/shield P1 11 (k1 s2 L2 d1) | 1/boost P2 6 (k0 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1) | 0/shield P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 11 | 1 | 2 | 2 | 1 | 1 | 1 | True | 4 | 12.86 |
| 1 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 13 | -27.50 |
| 2 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 13 | -94.48 |
| 3 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -31.00 |

Highlights:
- t280 star bot 6 (seat 0)
- t538 died bot 6 (seat 0) lives left 2 (own_bomb)
- t739 star bot 6 (seat 0)
- t842 died bot 4 (seat 2) lives left 2
- t842 kill bot 6 (seat 0) → bot 4 (seat 2)
