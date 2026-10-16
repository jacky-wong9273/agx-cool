# Round 3220 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.888e-04. entropy 0.0071.

Partition: 3 5 2 4 / 1 6 7 0

PPO: 0:-0.088 1:-0.050 2:-0.046 3:-0.059 4:-0.531 5:-0.142 6:0.261 7:-0.064

Reward terms, mean per network seat: dense +0.38, taken_out -10.32, place -12.50, idle -5.94, star_denied -0.09, total -28.47, idle windows 11.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 862837086  ended tick 1200

3/cloak P4 2 (k0 s0 L1 d2) | 5/shield P3 8 (k0 s1 L3 d0) | 2/pierce P1 9 (k1 s0 L3 d0) | 4/shield P2 9 (k1 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 13 | -146.49 |
| 1 | 5 net 5 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 10 | -43.00 |
| 2 | 2 net 2 locked | pierce | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 3 | 25.25 |
| 3 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 4 | 25.25 |

Highlights:
- t409 star bot 5 (seat 1)
- t425 died bot 3 (seat 0) lives left 2
- t425 kill bot 2 (seat 2) → bot 3 (seat 0)
- t673 died bot 3 (seat 0) lives left 1
- t673 kill bot 4 (seat 3) → bot 3 (seat 0)

## Match 2  seed 504584699  ended tick 1200

1/boost P4 4 (k0 s0 L2 d1) | 6/shield P2 6 (k0 s0 L3 d0) | 7/shield P1 9 (k1 s0 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 18 | -77.79 |
| 1 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 14 | -27.50 |
| 2 | 7 net 7 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 14 | 46.00 |
| 3 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 19 | -29.50 |

Highlights:
- t1125 died bot 1 (seat 0) lives left 2
- t1125 kill bot 7 (seat 2) → bot 1 (seat 0)
