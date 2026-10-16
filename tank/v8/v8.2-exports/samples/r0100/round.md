# Round 100 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.998e-04. entropy 0.0099.

Partition: 2 4 6 0 / 1 5 3 7

PPO: 0:-0.121 1:-0.104 2:-0.022 3:-0.097 4:0.026 5:0.025 6:0.215 7:-0.121

Reward terms, mean per network seat: dense -0.50, taken_out -49.17, place -12.50, idle -5.81, star_denied -0.41, total -68.39, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 475566870  ended tick 1200

2/pierce P1 4 (k0 s0 L2 d1) | 4/shield P2 4 (k0 s0 L2 d1) | 6/shield P4 3 (k1 s0 L0 d3) | 0/shield P3 4 (k0 s0 L2 d1)

m1 tally  kills=1 deaths=6 suicides=5

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 4 | 0 | 0 | 2 | 1 | 1 | 1 | True | 15 | -46.58 |
| 1 | 4 net 4 free | shield | P2 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 17 | -44.95 |
| 2 | 6 net 6 free | shield | P4 | 3 | 1 | 0 | 0 | 3 | 3 | 0 | False | 10 | -182.28 |
| 3 | 0 net 0 locked | shield | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 15 | -18.83 |

Highlights:
- t286 died bot 6 (seat 2) lives left 2 (own_bomb)
- t497 died bot 2 (seat 0) lives left 2 (own_bomb)
- t519 died bot 6 (seat 2) lives left 1 (own_bomb)
- t579 died bot 4 (seat 1) lives left 2
- t579 kill bot 6 (seat 2) → bot 4 (seat 1)
- t732 died bot 6 (seat 2) lives left 0 (own_bomb)
- t1045 died bot 0 (seat 3) lives left 2 (own_bomb)

## Match 2  seed 334030462  ended tick 1200

1/boost P4 0 (k0 s0 L0 d3) | 5/cloak P2 6 (k0 s2 L1 d2) | 3/cloak P1 18 (k2 s3 L3 d0) | 7/shield P3 2 (k0 s0 L1 d2)

m2 tally  kills=2 deaths=7 suicides=5

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 0 | 0 | 0 | 0 | 3 | 2 | 0 | False | 13 | -147.76 |
| 1 | 5 net 5 free | cloak | P2 | 6 | 0 | 2 | 1 | 2 | 2 | 0 | False | 12 | -48.28 |
| 2 | 3 net 3 locked | cloak | P1 | 18 | 2 | 3 | 3 | 0 | 0 | 1 | True | 5 | 58.00 |
| 3 | 7 net 7 free | shield | P3 | 2 | 0 | 0 | 1 | 2 | 1 | 3 | True | 6 | -116.42 |

Highlights:
- t219 star bot 5 (seat 1)
- t283 died bot 7 (seat 3) lives left 2 (own_bomb)
- t442 died bot 5 (seat 1) lives left 2 (own_bomb)
- t535 star bot 5 (seat 1)
- t613 died bot 1 (seat 0) lives left 2 (own_bomb)
- t768 died bot 1 (seat 0) lives left 1 (own_bomb)
- t889 died bot 7 (seat 3) lives left 1
- t889 kill bot 3 (seat 2) → bot 7 (seat 3)
- t985 star bot 3 (seat 2)
- t1083 died bot 1 (seat 0) lives left 0
- t1083 kill bot 3 (seat 2) → bot 1 (seat 0)
- t1094 star bot 3 (seat 2)
- t1171 star bot 3 (seat 2)
- t1189 died bot 5 (seat 1) lives left 1 (own_bomb)
