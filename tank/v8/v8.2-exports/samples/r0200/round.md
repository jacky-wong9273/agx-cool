# Round 200 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.991e-04. entropy 0.0098.

Partition: 7 6 1 5 / 0 4 3 2

PPO: 0:-0.053 1:-0.032 2:-0.017 3:-0.200 4:0.108 5:-0.616 6:-0.584 7:0.531

Reward terms, mean per network seat: dense -1.31, taken_out -32.68, place -12.50, idle -7.88, star_denied +0.00, total -54.37, idle windows 15.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 136089230  ended tick 1200

7/pierce P3 5 (k1 s0 L1 d2) | 6/shield P2 6 (k0 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 5/shield P1 7 (k1 s0 L2 d1)

m1 tally  kills=2 deaths=4 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | pierce | P3 | 5 | 1 | 0 | 1 | 2 | 2 | 1 | True | 12 | -127.37 |
| 1 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -8.00 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 8 | -100.38 |
| 3 | 5 net 5 free | shield | P1 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 10 | 39.37 |

Highlights:
- t234 died bot 7 (seat 0) lives left 2 (own_bomb)
- t671 died bot 1 (seat 2) lives left 2
- t671 kill bot 5 (seat 3) → bot 1 (seat 2)
- t678 died bot 7 (seat 0) lives left 1 (own_bomb)
- t1121 died bot 5 (seat 3) lives left 2
- t1121 kill bot 7 (seat 0) → bot 5 (seat 3)

## Match 2  seed 250521729  ended tick 1200

0/shield P3 4 (k0 s0 L2 d1) | 4/shield P1 6 (k0 s0 L3 d0) | 3/cloak P2 6 (k0 s0 L3 d0) | 2/pierce P4 0 (k0 s0 L0 d3)

m2 tally  kills=0 deaths=4 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 23 | -81.14 |
| 1 | 4 net 4 free | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | 12.00 |
| 2 | 3 net 3 locked | cloak | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | 14.50 |
| 3 | 2 net 2 locked | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 3 | 0 | False | 13 | -183.95 |

Highlights:
- t217 died bot 2 (seat 3) lives left 2 (own_bomb)
- t472 died bot 2 (seat 3) lives left 1 (own_bomb)
- t810 died bot 0 (seat 0) lives left 2 (own_bomb)
- t847 died bot 2 (seat 3) lives left 0 (own_bomb)
