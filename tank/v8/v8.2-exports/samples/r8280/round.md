# Round 8280 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.641e-04. entropy 0.0025.

Partition: 5 2 6 1 / 7 0 3 4

PPO: 0:0.036 1:-0.091 2:-0.133 3:-0.128 4:-0.015 5:-0.003 6:-0.067 7:0.025

Reward terms, mean per network seat: dense +3.19, taken_out -22.62, place -12.50, idle -5.81, star_denied -1.03, total -38.78, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 741629168  ended tick 1200

5/shield P1 14 (k0 s5 L2 d1) | 2/pierce P2 9 (k1 s0 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1) | 1/boost P3 9 (k1 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 14 | 0 | 5 | 2 | 1 | 0 | 3 | True | 1 | 43.95 |
| 1 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 18 | -28.25 |
| 2 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 18 | -90.81 |
| 3 | 1 net 1 locked | boost | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 17 | -27.75 |

Highlights:
- t431 star bot 5 (seat 0)
- t503 star bot 5 (seat 0)
- t517 star bot 5 (seat 0)
- t553 star bot 5 (seat 0)
- t785 star bot 5 (seat 0)
- t960 died bot 6 (seat 2) lives left 2
- t960 kill bot 2 (seat 1) → bot 6 (seat 2)
- t1033 died bot 5 (seat 0) lives left 2
- t1033 kill bot 1 (seat 3) → bot 5 (seat 0)

## Match 2  seed 598083665  ended tick 1200

7/shield P2 12 (k2 s0 L3 d0) | 0/shield P1 17 (k1 s6 L1 d2) | 3/cloak P4 4 (k0 s0 L2 d1) | 4/shield P3 7 (k1 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 13 | -2.50 |
| 1 | 0 net 0 locked | shield | P1 | 17 | 1 | 6 | 1 | 2 | 0 | 1 | True | 0 | -24.79 |
| 2 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 12 | -92.87 |
| 3 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 14 | -87.21 |

Highlights:
- t146 star bot 0 (seat 1)
- t220 star bot 0 (seat 1)
- t243 star bot 0 (seat 1)
- t288 died bot 0 (seat 1) lives left 2
- t288 kill bot 4 (seat 3) → bot 0 (seat 1)
- t435 star bot 0 (seat 1)
- t446 star bot 0 (seat 1)
- t473 died bot 0 (seat 1) lives left 1
- t473 kill bot 7 (seat 0) → bot 0 (seat 1)
- t520 died bot 4 (seat 3) lives left 2
- t520 kill bot 0 (seat 1) → bot 4 (seat 3)
- t553 star bot 0 (seat 1)
- t898 died bot 3 (seat 2) lives left 2
- t898 kill bot 7 (seat 0) → bot 3 (seat 2)
