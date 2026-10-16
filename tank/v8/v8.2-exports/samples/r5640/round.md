# Round 5640 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.602e-04. entropy 0.0049.

Partition: 6 2 4 5 / 3 0 7 1

PPO: 0:-0.062 1:-0.023 2:0.126 3:-0.119 4:-0.041 5:-0.023 6:0.400 7:0.020

Reward terms, mean per network seat: dense +5.94, taken_out -8.37, place -12.50, idle -5.81, star_denied -2.06, total -22.81, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 511401348  ended tick 1200

6/shield P4 4 (k0 s0 L2 d1) | 2/pierce P1 14 (k0 s4 L3 d0) | 4/shield P3 7 (k1 s0 L2 d1) | 5/shield P2 10 (k2 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 20 | -72.98 |
| 1 | 2 net 2 locked | pierce | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 3 | True | 5 | 55.50 |
| 2 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 14 | -67.39 |
| 3 | 5 net 5 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 15 | -7.91 |

Highlights:
- t819 star bot 2 (seat 1)
- t882 star bot 2 (seat 1)
- t931 died bot 4 (seat 2) lives left 2
- t931 kill bot 5 (seat 3) → bot 4 (seat 2)
- t995 star bot 2 (seat 1)
- t1060 star bot 2 (seat 1)
- t1158 died bot 5 (seat 3) lives left 2
- t1158 kill bot 4 (seat 2) → bot 5 (seat 3)
- t1195 died bot 6 (seat 0) lives left 2
- t1195 kill bot 5 (seat 3) → bot 6 (seat 0)

## Match 2  seed 574999043  ended tick 1200

3/cloak P1 26 (k0 s11 L2 d1) | 0/shield P2 23 (k1 s7 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 26 | 0 | 11 | 2 | 1 | 0 | 2 | True | 2 | 25.58 |
| 1 | 0 net 0 locked | shield | P2 | 23 | 1 | 7 | 3 | 0 | 0 | 2 | True | 2 | 12.75 |
| 2 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 15 | -63.00 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -65.00 |

Highlights:
- t298 star bot 0 (seat 1)
- t300 star bot 0 (seat 1)
- t322 star bot 3 (seat 0)
- t435 died bot 3 (seat 0) lives left 2
- t435 kill bot 0 (seat 1) → bot 3 (seat 0)
- t506 star bot 0 (seat 1)
- t550 star bot 3 (seat 0)
- t602 star bot 3 (seat 0)
- t627 star bot 3 (seat 0)
- t657 star bot 3 (seat 0)
- later star pickups omitted (kept the first 8)
