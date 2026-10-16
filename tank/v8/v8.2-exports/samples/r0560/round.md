# Round 560 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.931e-04. entropy 0.0095.

Partition: 0 5 2 4 / 1 3 7 6

PPO: 0:-0.038 1:-0.049 2:-0.083 3:-0.114 4:-0.004 5:0.027 6:-0.090 7:-0.070

Reward terms, mean per network seat: dense +0.50, taken_out -7.12, place -12.50, idle -5.94, star_denied -0.09, total -25.15, idle windows 11.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 33523064  ended tick 1200

0/shield P1 15 (k3 s0 L3 d0) | 5/shield P2 6 (k0 s1 L2 d1) | 2/pierce P4 2 (k0 s0 L1 d2) | 4/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 3 | True | 12 | 52.75 |
| 1 | 5 net 5 free | shield | P2 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 14 | -25.35 |
| 2 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 0 | False | 11 | -89.13 |
| 3 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 3 | -42.25 |

Highlights:
- t971 died bot 5 (seat 1) lives left 2
- t971 kill bot 0 (seat 0) → bot 5 (seat 1)
- t976 died bot 2 (seat 2) lives left 2
- t976 kill bot 0 (seat 0) → bot 2 (seat 2)
- t1161 star bot 5 (seat 1)
- t1175 died bot 2 (seat 2) lives left 1
- t1175 kill bot 0 (seat 0) → bot 2 (seat 2)

## Match 2  seed 266698486  ended tick 1200

1/boost P2 6 (k0 s0 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 7/shield P4 4 (k0 s0 L2 d1) | 6/shield P1 7 (k1 s0 L2 d1)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 12 | -26.50 |
| 1 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 19 | -30.00 |
| 2 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 11 | -73.45 |
| 3 | 6 net 6 free | shield | P1 | 7 | 1 | 0 | 2 | 1 | 1 | 2 | True | 13 | 32.70 |

Highlights:
- t1063 died bot 6 (seat 3) lives left 2 (own_bomb)
- t1129 died bot 7 (seat 2) lives left 2
- t1129 kill bot 6 (seat 3) → bot 7 (seat 2)
