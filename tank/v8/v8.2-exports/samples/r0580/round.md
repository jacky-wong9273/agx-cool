# Round 580 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.926e-04. entropy 0.0095.

Partition: 0 3 5 4 / 2 1 6 7

PPO: 0:-0.030 1:-0.016 2:-0.077 3:-0.063 4:-0.345 5:0.028 6:-0.161 7:-0.062

Reward terms, mean per network seat: dense +0.31, taken_out -44.45, place -12.50, idle -4.88, star_denied -0.19, total -61.70, idle windows 9.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 356506315  ended tick 1200

0/shield P2 9 (k1 s0 L3 d0) | 3/cloak P4 3 (k1 s0 L0 d3) | 5/pierce P3 8 (k2 s0 L1 d2) | 4/shield P1 11 (k1 s2 L2 d1)

m1 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 19 | -7.50 |
| 1 | 3 net 3 locked | cloak | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 0 | False | 6 | -171.92 |
| 2 | 5 net 5 free | pierce | P3 | 8 | 2 | 0 | 1 | 2 | 1 | 0 | False | 5 | -75.59 |
| 3 | 4 net 4 free | shield | P1 | 11 | 1 | 2 | 2 | 1 | 0 | 1 | True | 7 | 9.39 |

Highlights:
- t208 died bot 3 (seat 1) lives left 2
- t208 kill bot 5 (seat 2) → bot 3 (seat 1)
- t274 star bot 4 (seat 3)
- t300 star bot 4 (seat 3)
- t437 died bot 4 (seat 3) lives left 2
- t437 kill bot 3 (seat 1) → bot 4 (seat 3)
- t522 died bot 3 (seat 1) lives left 1
- t522 kill bot 5 (seat 2) → bot 3 (seat 1)
- t681 died bot 5 (seat 2) lives left 2 (own_bomb)
- t929 died bot 3 (seat 1) lives left 0
- t929 kill bot 4 (seat 3) → bot 3 (seat 1)
- t1183 died bot 5 (seat 2) lives left 1
- t1183 kill bot 0 (seat 0) → bot 5 (seat 2)

## Match 2  seed 302580249  ended tick 1200

2/pierce P2 4 (k0 s0 L2 d1) | 1/boost P4 2 (k0 s0 L1 d2) | 6/shield P1 8 (k2 s0 L1 d2) | 7/cloak P3 4 (k0 s0 L2 d1)

m2 tally  kills=2 deaths=6 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 5 | -39.63 |
| 1 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 3 | True | 12 | -114.78 |
| 2 | 6 net 6 free | shield | P1 | 8 | 2 | 0 | 1 | 2 | 2 | 1 | True | 6 | -25.06 |
| 3 | 7 net 7 free | cloak | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 18 | -68.51 |

Highlights:
- t455 died bot 6 (seat 2) lives left 2 (own_bomb)
- t530 died bot 1 (seat 1) lives left 2 (own_bomb)
- t587 died bot 7 (seat 3) lives left 2 (own_bomb)
- t694 died bot 6 (seat 2) lives left 1 (own_bomb)
- t1018 died bot 2 (seat 0) lives left 2
- t1018 kill bot 6 (seat 2) → bot 2 (seat 0)
- t1124 died bot 1 (seat 1) lives left 1
- t1124 kill bot 6 (seat 2) → bot 1 (seat 1)
