# Round 220 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.989e-04. entropy 0.0098.

Partition: 5 4 1 3 / 7 2 6 0

PPO: 0:-0.023 1:-0.197 2:-0.007 3:-0.081 4:-0.046 5:0.121 6:-0.468 7:-0.705

Reward terms, mean per network seat: dense +1.31, taken_out -32.82, place -12.50, idle -6.69, star_denied -0.47, total -51.16, idle windows 13.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 570937936  ended tick 1200

5/shield P3 6 (k0 s0 L3 d0) | 4/shield P4 0 (k0 s0 L0 d3) | 1/boost P1 14 (k2 s1 L3 d0) | 3/cloak P2 7 (k1 s0 L2 d1)

m1 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -50.25 |
| 1 | 4 net 4 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 11 | -147.72 |
| 2 | 1 net 1 locked | boost | P1 | 14 | 2 | 1 | 3 | 0 | 0 | 1 | True | 9 | 52.50 |
| 3 | 3 net 3 locked | cloak | P2 | 7 | 1 | 0 | 2 | 1 | 1 | 2 | True | 22 | -52.68 |

Highlights:
- t404 died bot 4 (seat 1) lives left 2
- t404 kill bot 1 (seat 2) → bot 4 (seat 1)
- t406 died bot 3 (seat 3) lives left 2 (own_bomb)
- t632 star bot 1 (seat 2)
- t706 died bot 4 (seat 1) lives left 1
- t706 kill bot 1 (seat 2) → bot 4 (seat 1)
- t1173 died bot 4 (seat 1) lives left 0
- t1173 kill bot 3 (seat 3) → bot 4 (seat 1)

## Match 2  seed 617064230  ended tick 1200

7/shield P1 10 (k2 s0 L2 d1) | 2/pierce P4 4 (k0 s2 L0 d3) | 6/shield P2 9 (k1 s0 L3 d0) | 0/shield P3 8 (k0 s2 L2 d1)

m2 tally  kills=3 deaths=5 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 1 | 1 | True | 8 | 15.56 |
| 1 | 2 net 2 locked | pierce | P4 | 4 | 0 | 2 | 0 | 3 | 1 | 0 | False | 6 | -155.59 |
| 2 | 6 net 6 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 22 | -9.50 |
| 3 | 0 net 0 locked | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 9 | -61.61 |

Highlights:
- t204 star bot 0 (seat 3)
- t218 star bot 0 (seat 3)
- t324 died bot 2 (seat 1) lives left 2 (own_bomb)
- t446 star bot 2 (seat 1)
- t450 star bot 2 (seat 1)
- t706 died bot 7 (seat 0) lives left 2 (own_bomb)
- t739 died bot 2 (seat 1) lives left 1
- t739 kill bot 7 (seat 0) → bot 2 (seat 1)
- t967 died bot 0 (seat 3) lives left 2
- t967 kill bot 6 (seat 2) → bot 0 (seat 3)
- t1003 died bot 2 (seat 1) lives left 0
- t1003 kill bot 7 (seat 0) → bot 2 (seat 1)
