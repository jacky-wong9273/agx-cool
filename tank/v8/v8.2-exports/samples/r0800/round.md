# Round 800 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.859e-04. entropy 0.0093.

Partition: 5 7 0 6 / 1 3 4 2

PPO: 0:-0.113 1:0.027 2:0.053 3:-0.012 4:-0.014 5:-0.009 6:-0.101 7:-0.097

Reward terms, mean per network seat: dense -0.38, taken_out -19.32, place -12.50, idle -5.25, star_denied +0.00, total -37.44, idle windows 10.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1042730852  ended tick 1200

5/shield P2 6 (k0 s0 L3 d0) | 7/shield P4 2 (k0 s0 L1 d2) | 0/shield P3 4 (k0 s0 L2 d1) | 6/shield P1 9 (k1 s0 L3 d0)

m1 tally  kills=1 deaths=3 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -8.00 |
| 1 | 7 net 7 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 3 | True | 5 | -107.21 |
| 2 | 0 net 0 locked | shield | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 1 | True | 8 | -84.06 |
| 3 | 6 net 6 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 6 | 49.00 |

Highlights:
- t571 died bot 0 (seat 2) lives left 2 (own_bomb)
- t695 died bot 7 (seat 1) lives left 2
- t695 kill bot 6 (seat 3) → bot 7 (seat 1)
- t1107 died bot 7 (seat 1) lives left 1 (own_bomb)

## Match 2  seed 941387229  ended tick 1200

1/boost P3 4 (k0 s0 L2 d1) | 3/cloak P2 9 (k1 s0 L3 d0) | 4/shield P1 10 (k2 s0 L2 d1) | 2/pierce P4 2 (k0 s0 L1 d2)

m2 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 18 | -56.83 |
| 1 | 3 net 3 locked | cloak | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 18 | -6.00 |
| 2 | 4 net 4 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 9 | 38.78 |
| 3 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 3 | True | 5 | -125.23 |

Highlights:
- t518 died bot 2 (seat 3) lives left 2 (own_bomb)
- t938 died bot 2 (seat 3) lives left 1
- t938 kill bot 4 (seat 2) → bot 2 (seat 3)
- t1077 died bot 4 (seat 2) lives left 2
- t1077 kill bot 3 (seat 1) → bot 4 (seat 2)
- t1142 died bot 1 (seat 0) lives left 2
- t1142 kill bot 4 (seat 2) → bot 1 (seat 0)
