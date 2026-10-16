# Round 2580 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.602e-04. entropy 0.0077.

Partition: 1 5 6 0 / 2 4 3 7

PPO: 0:-0.039 1:-0.100 2:0.030 3:-0.114 4:-0.088 5:-0.020 6:-0.531 7:-0.130

Reward terms, mean per network seat: dense -0.06, taken_out -5.58, place -12.50, idle -4.44, star_denied -0.09, total -22.67, idle windows 8.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 407640903  ended tick 1200

1/boost P4 4 (k0 s0 L2 d1) | 5/shield P1 6 (k0 s0 L3 d0) | 6/shield P2 6 (k0 s0 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 6 | -77.37 |
| 1 | 5 net 5 free | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 11 | -3.17 |
| 2 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 5 | 0.33 |
| 3 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 10 | -2.17 |

Highlights:
- t1049 died bot 1 (seat 0) lives left 2 (own_bomb)

## Match 2  seed 450046818  ended tick 1200

2/pierce P4 4 (k0 s0 L2 d1) | 4/boost P1 9 (k1 s0 L3 d0) | 3/cloak P2 9 (k1 s0 L3 d0) | 7/shield P3 6 (k0 s1 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 16 | -92.44 |
| 1 | 4 net 4 free | boost | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 14 | 20.25 |
| 2 | 3 net 3 locked | cloak | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 3 | 25.25 |
| 3 | 7 net 7 free | shield | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 6 | -52.04 |

Highlights:
- t901 died bot 2 (seat 0) lives left 2
- t901 kill bot 4 (seat 1) → bot 2 (seat 0)
- t1016 star bot 7 (seat 3)
- t1098 died bot 7 (seat 3) lives left 2
- t1098 kill bot 3 (seat 2) → bot 7 (seat 3)
