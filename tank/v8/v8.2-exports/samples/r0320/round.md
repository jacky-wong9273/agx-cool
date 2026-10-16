# Round 320 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.977e-04. entropy 0.0097.

Partition: 0 5 2 7 / 3 6 4 1

PPO: 0:-0.098 1:-0.035 2:-0.052 3:-0.195 4:0.047 5:-0.042 6:-0.099 7:-0.050

Reward terms, mean per network seat: dense +1.31, taken_out -25.64, place -12.50, idle -7.00, star_denied -0.47, total -44.30, idle windows 14.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 446657343  ended tick 1200

0/shield P1 10 (k2 s0 L2 d1) | 5/shield P4 5 (k1 s0 L1 d2) | 2/pierce P2 6 (k0 s0 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 5 | 14.17 |
| 1 | 5 net 5 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 6 | -92.41 |
| 2 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 19 | -30.50 |
| 3 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -32.00 |

Highlights:
- t563 died bot 0 (seat 0) lives left 2
- t563 kill bot 5 (seat 1) → bot 0 (seat 0)
- t883 died bot 5 (seat 1) lives left 2
- t883 kill bot 0 (seat 0) → bot 5 (seat 1)
- t1138 died bot 5 (seat 1) lives left 1
- t1138 kill bot 0 (seat 0) → bot 5 (seat 1)

## Match 2  seed 555000076  ended tick 1200

3/cloak P3 6 (k0 s1 L2 d1) | 6/shield P2 7 (k1 s0 L2 d1) | 4/shield P1 15 (k1 s4 L2 d1) | 1/boost P4 4 (k0 s0 L2 d1)

m2 tally  kills=2 deaths=4 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 1 | True | 13 | -82.82 |
| 1 | 6 net 6 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 1 | 2 | True | 20 | -43.81 |
| 2 | 4 net 4 free | shield | P1 | 15 | 1 | 4 | 2 | 1 | 0 | 1 | True | 10 | 14.20 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 15 | -101.22 |

Highlights:
- t346 star bot 4 (seat 2)
- t350 star bot 4 (seat 2)
- t432 star bot 3 (seat 0)
- t525 died bot 4 (seat 2) lives left 2
- t525 kill bot 6 (seat 1) → bot 4 (seat 2)
- t647 died bot 3 (seat 0) lives left 2
- t647 kill bot 4 (seat 2) → bot 3 (seat 0)
- t679 died bot 6 (seat 1) lives left 2 (own_bomb)
- t751 died bot 1 (seat 3) lives left 2 (own_bomb)
- t1197 star bot 4 (seat 2)
- t1200 star bot 4 (seat 2)
