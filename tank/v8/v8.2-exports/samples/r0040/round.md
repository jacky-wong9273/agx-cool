# Round 40 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.000e-03. entropy 0.0100.

Partition: 7 2 6 0 / 5 3 4 1

PPO: 0:-0.028 1:-0.091 2:-0.171 3:-0.071 4:-0.530 5:1.012 6:0.625 7:-0.394

Reward terms, mean per network seat: dense +0.31, taken_out -70.67, place -12.50, idle -6.44, star_denied -0.47, total -89.77, idle windows 12.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 809472723  ended tick 1183

7/shield P1 9 (k3 s0 L0 d3) | 2/pierce P2 3 (k1 s0 L0 d3) | 6/shield P4 0 (k0 s0 L0 d3) | 0/shield P3 2 (k0 s0 L1 d2)

m1 tally  kills=4 deaths=11 suicides=7

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 9 | 3 | 0 | 0 | 3 | 2 | 0 | False | 10 | -13.88 |
| 1 | 2 net 2 locked | pierce | P2 | 3 | 1 | 0 | 0 | 3 | 1 | 0 | False | 11 | -86.78 |
| 2 | 6 net 6 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 2 | 0 | False | 13 | -182.67 |
| 3 | 0 net 0 locked | shield | P3 | 2 | 0 | 0 | 1 | 2 | 2 | 2 | True | 19 | -110.22 |

Highlights:
- t320 died bot 6 (seat 2) lives left 2 (own_bomb)
- t408 died bot 0 (seat 3) lives left 2 (own_bomb)
- t461 died bot 2 (seat 1) lives left 2
- t461 kill bot 7 (seat 0) → bot 2 (seat 1)
- t530 died bot 7 (seat 0) lives left 2 (own_bomb)
- t554 died bot 6 (seat 2) lives left 1 (own_bomb)
- t781 died bot 6 (seat 2) lives left 0
- t781 kill bot 7 (seat 0) → bot 6 (seat 2)
- t819 died bot 2 (seat 1) lives left 1
- t819 kill bot 7 (seat 0) → bot 2 (seat 1)
- t898 died bot 7 (seat 0) lives left 1
- t898 kill bot 2 (seat 1) → bot 7 (seat 0)
- t1022 died bot 0 (seat 3) lives left 1 (own_bomb)
- t1065 died bot 2 (seat 1) lives left 0 (own_bomb)
- t1183 died bot 7 (seat 0) lives left 0 (own_bomb)

## Match 2  seed 157813406  ended tick 1200

5/pierce P4 0 (k0 s0 L0 d3) | 3/cloak P3 4 (k0 s0 L2 d1) | 4/shield P2 12 (k2 s0 L3 d0) | 1/boost P1 13 (k1 s5 L0 d3)

m2 tally  kills=3 deaths=7 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | False | 8 | -185.78 |
| 1 | 3 net 3 locked | cloak | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 1 | True | 22 | -91.20 |
| 2 | 4 net 4 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 19 | -4.75 |
| 3 | 1 net 1 locked | boost | P1 | 13 | 1 | 5 | 0 | 3 | 2 | 0 | False | 1 | -42.85 |

Highlights:
- t231 died bot 5 (seat 0) lives left 2 (own_bomb)
- t272 star bot 1 (seat 3)
- t312 star bot 1 (seat 3)
- t380 star bot 1 (seat 3)
- t402 star bot 1 (seat 3)
- t514 died bot 1 (seat 3) lives left 2 (own_bomb)
- t567 died bot 5 (seat 0) lives left 1
- t567 kill bot 1 (seat 3) → bot 5 (seat 0)
- t603 died bot 3 (seat 1) lives left 2 (own_bomb)
- t651 star bot 1 (seat 3)
- t692 died bot 1 (seat 3) lives left 1 (own_bomb)
- t716 died bot 5 (seat 0) lives left 0
- t716 kill bot 4 (seat 2) → bot 5 (seat 0)
- t794 died bot 1 (seat 3) lives left 0
- t794 kill bot 4 (seat 2) → bot 1 (seat 3)
