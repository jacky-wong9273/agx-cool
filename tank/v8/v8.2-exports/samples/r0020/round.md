# Round 20 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.000e-03. entropy 0.0100.

Partition: 2 3 1 6 / 5 0 7 4

PPO: 0:-0.021 1:0.007 2:0.031 3:-0.089 4:-0.368 5:0.082 6:0.004 7:-0.742

Reward terms, mean per network seat: dense -1.75, taken_out -64.42, place -12.50, idle -6.25, star_denied +0.00, total -84.92, idle windows 12.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 257115677  ended tick 1200

2/pierce P1 7 (k1 s0 L2 d1) | 3/cloak P3 4 (k0 s0 L2 d1) | 1/boost P2 6 (k2 s0 L0 d3) | 6/shield P4 0 (k0 s0 L0 d3)

m1 tally  kills=3 deaths=8 suicides=5

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 7 | 1 | 0 | 2 | 1 | 1 | 3 | True | 18 | 36.30 |
| 1 | 3 net 3 locked | cloak | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 1 | True | 21 | -93.15 |
| 2 | 1 net 1 locked | boost | P2 | 6 | 2 | 0 | 0 | 3 | 2 | 0 | False | 4 | -76.76 |
| 3 | 6 net 6 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | False | 6 | -178.14 |

Highlights:
- t174 died bot 6 (seat 3) lives left 2
- t174 kill bot 1 (seat 2) → bot 6 (seat 3)
- t228 died bot 1 (seat 2) lives left 2
- t228 kill bot 2 (seat 0) → bot 1 (seat 2)
- t489 died bot 3 (seat 1) lives left 2 (own_bomb)
- t611 died bot 6 (seat 3) lives left 1 (own_bomb)
- t772 died bot 1 (seat 2) lives left 1 (own_bomb)
- t830 died bot 6 (seat 3) lives left 0
- t830 kill bot 1 (seat 2) → bot 6 (seat 3)
- t1132 died bot 2 (seat 0) lives left 2 (own_bomb)
- t1196 died bot 1 (seat 2) lives left 0 (own_bomb)

## Match 2  seed 429769387  ended tick 1200

5/shield P3 0 (k0 s0 L0 d3) | 0/shield P4 0 (k0 s0 L0 d3) | 7/shield P2 5 (k1 s0 L1 d2) | 4/shield P1 7 (k1 s0 L2 d1)

m2 tally  kills=2 deaths=9 suicides=7

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 0 | 0 | 0 | 0 | 3 | 3 | 0 | False | 15 | -162.36 |
| 1 | 0 net 0 locked | shield | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | False | 6 | -141.36 |
| 2 | 7 net 7 free | shield | P2 | 5 | 1 | 0 | 1 | 2 | 2 | 1 | True | 14 | -66.73 |
| 3 | 4 net 4 free | shield | P1 | 7 | 1 | 0 | 2 | 1 | 1 | 1 | True | 16 | 2.86 |

Highlights:
- t183 died bot 5 (seat 0) lives left 2 (own_bomb)
- t314 died bot 0 (seat 1) lives left 2 (own_bomb)
- t412 died bot 5 (seat 0) lives left 1 (own_bomb)
- t506 died bot 4 (seat 3) lives left 2 (own_bomb)
- t519 died bot 0 (seat 1) lives left 1
- t519 kill bot 7 (seat 2) → bot 0 (seat 1)
- t579 died bot 7 (seat 2) lives left 2 (own_bomb)
- t922 died bot 7 (seat 2) lives left 1 (own_bomb)
- t1075 died bot 5 (seat 0) lives left 0 (own_bomb)
- t1200 died bot 0 (seat 1) lives left 0
- t1200 kill bot 4 (seat 3) → bot 0 (seat 1)
