# Round 140 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.996e-04. entropy 0.0099.

Partition: 6 1 3 5 / 4 0 7 2

PPO: 0:0.014 1:-0.075 2:-0.081 3:-0.249 4:-0.568 5:-0.009 6:-0.220 7:0.600

Reward terms, mean per network seat: dense -1.00, taken_out -41.88, place -12.50, idle -5.88, star_denied +0.00, total -61.25, idle windows 11.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 241094451  ended tick 1200

6/shield P2 7 (k1 s0 L2 d1) | 1/boost P3 4 (k0 s0 L2 d1) | 3/cloak P4 0 (k0 s0 L0 d3) | 5/shield P1 13 (k3 s0 L2 d1)

m1 tally  kills=4 deaths=6 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 6 | -39.35 |
| 1 | 1 net 1 locked | boost | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 17 | -73.08 |
| 2 | 3 net 3 locked | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | False | 9 | -183.03 |
| 3 | 5 net 5 free | shield | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 2 | True | 12 | 9.09 |

Highlights:
- t114 died bot 3 (seat 2) lives left 2
- t114 kill bot 5 (seat 3) → bot 3 (seat 2)
- t426 died bot 5 (seat 3) lives left 2
- t426 kill bot 6 (seat 0) → bot 5 (seat 3)
- t577 died bot 6 (seat 0) lives left 2
- t577 kill bot 5 (seat 3) → bot 6 (seat 0)
- t622 died bot 3 (seat 2) lives left 1 (own_bomb)
- t763 died bot 3 (seat 2) lives left 0
- t763 kill bot 5 (seat 3) → bot 3 (seat 2)
- t903 died bot 1 (seat 1) lives left 2 (own_bomb)

## Match 2  seed 229263663  ended tick 1200

4/shield P2 4 (k0 s0 L2 d1) | 0/shield P1 6 (k0 s0 L3 d0) | 7/shield P3 2 (k0 s0 L1 d2) | 2/pierce P4 2 (k0 s0 L1 d2)

m2 tally  kills=0 deaths=5 suicides=5

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 6 | -8.32 |
| 1 | 0 net 0 locked | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 19 | 39.00 |
| 2 | 7 net 7 free | shield | P3 | 2 | 0 | 0 | 1 | 2 | 2 | 3 | True | 6 | -113.61 |
| 3 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 2 | 2 | True | 19 | -120.73 |

Highlights:
- t385 died bot 2 (seat 3) lives left 2 (own_bomb)
- t485 died bot 7 (seat 2) lives left 2 (own_bomb)
- t986 died bot 7 (seat 2) lives left 1 (own_bomb)
- t1023 died bot 2 (seat 3) lives left 1 (own_bomb)
- t1159 died bot 4 (seat 0) lives left 2 (own_bomb)
