# Round 4820 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.755e-04. entropy 0.0057.

Partition: 4 3 5 2 / 0 7 1 6

PPO: 0:0.101 1:-0.077 2:-0.054 3:0.008 4:-0.030 5:-0.235 6:-0.023 7:0.015

Reward terms, mean per network seat: dense +4.31, taken_out -33.90, place -12.50, idle -5.25, star_denied -1.41, total -48.75, idle windows 10.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 827365959  ended tick 1200

4/shield P4 2 (k0 s0 L1 d2) | 3/cloak P1 18 (k2 s4 L2 d1) | 5/shield P2 16 (k2 s2 L3 d0) | 2/pierce P3 14 (k0 s6 L1 d2)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 21 | -134.21 |
| 1 | 3 net 3 locked | cloak | P1 | 18 | 2 | 4 | 2 | 1 | 0 | 3 | True | 4 | 41.15 |
| 2 | 5 net 5 free | shield | P2 | 16 | 2 | 2 | 3 | 0 | 0 | 2 | True | 11 | 1.50 |
| 3 | 2 net 2 locked | pierce | P3 | 14 | 0 | 6 | 1 | 2 | 1 | 1 | True | 6 | -115.77 |

Highlights:
- t174 star bot 5 (seat 2)
- t216 star bot 5 (seat 2)
- t222 died bot 2 (seat 3) lives left 2
- t222 kill bot 5 (seat 2) → bot 2 (seat 3)
- t375 star bot 2 (seat 3)
- t420 star bot 2 (seat 3)
- t451 star bot 3 (seat 1)
- t513 died bot 4 (seat 0) lives left 2
- t513 kill bot 3 (seat 1) → bot 4 (seat 0)
- t520 star bot 2 (seat 3)
- t698 died bot 2 (seat 3) lives left 1 (own_bomb)
- t846 star bot 2 (seat 3)
- t850 star bot 2 (seat 3)
- t972 died bot 4 (seat 0) lives left 1
- t972 kill bot 3 (seat 1) → bot 4 (seat 0)
- t986 died bot 3 (seat 1) lives left 2
- t986 kill bot 5 (seat 2) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 764935375  ended tick 1200

0/shield P1 16 (k2 s3 L2 d1) | 7/shield P3 4 (k0 s0 L2 d1) | 1/boost P2 9 (k1 s0 L3 d0) | 6/boost P4 4 (k0 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 16 | 2 | 3 | 2 | 1 | 0 | 2 | True | 6 | 16.18 |
| 1 | 7 net 7 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 9 | -103.67 |
| 2 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 16 | -6.25 |
| 3 | 6 net 6 free | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 11 | -88.89 |

Highlights:
- t226 died bot 7 (seat 1) lives left 2
- t226 kill bot 0 (seat 0) → bot 7 (seat 1)
- t483 died bot 0 (seat 0) lives left 2
- t483 kill bot 1 (seat 2) → bot 0 (seat 0)
- t643 star bot 0 (seat 0)
- t655 star bot 0 (seat 0)
- t667 star bot 0 (seat 0)
- t758 died bot 6 (seat 3) lives left 2
- t758 kill bot 0 (seat 0) → bot 6 (seat 3)
