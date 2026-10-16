# Round 1300 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.630e-04. entropy 0.0088.

Partition: 7 3 2 1 / 6 5 4 0

PPO: 0:-0.003 1:-0.019 2:-0.133 3:-0.034 4:-0.071 5:1.975 6:-0.128 7:-0.168

Reward terms, mean per network seat: dense +1.25, taken_out -44.50, place -12.50, idle -4.88, star_denied -0.28, total -60.90, idle windows 9.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 550531976  ended tick 1200

7/shield P2 7 (k1 s0 L2 d1) | 3/cloak P1 8 (k2 s0 L1 d2) | 2/pierce P4 4 (k0 s1 L1 d2) | 1/boost P3 6 (k0 s0 L3 d0)

m1 tally  kills=3 deaths=5 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 12 | -47.12 |
| 1 | 3 net 3 locked | cloak | P1 | 8 | 2 | 0 | 1 | 2 | 2 | 1 | True | 10 | -37.94 |
| 2 | 2 net 2 locked | pierce | P4 | 4 | 0 | 1 | 1 | 2 | 0 | 3 | True | 7 | -136.84 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 13 | -47.25 |

Highlights:
- t225 died bot 3 (seat 1) lives left 2 (own_bomb)
- t304 star bot 2 (seat 2)
- t308 died bot 2 (seat 2) lives left 2
- t308 kill bot 7 (seat 0) → bot 2 (seat 2)
- t446 died bot 7 (seat 0) lives left 2
- t446 kill bot 3 (seat 1) → bot 7 (seat 0)
- t550 died bot 3 (seat 1) lives left 1 (own_bomb)
- t811 died bot 2 (seat 2) lives left 1
- t811 kill bot 3 (seat 1) → bot 2 (seat 2)

## Match 2  seed 479331737  ended tick 1200

6/pierce P3 6 (k0 s0 L3 d0) | 5/boost P4 0 (k0 s0 L0 d3) | 4/shield P2 6 (k0 s1 L2 d1) | 0/shield P1 20 (k4 s1 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 16 | -49.00 |
| 1 | 5 net 5 free | boost | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 7 | -185.14 |
| 2 | 4 net 4 free | shield | P2 | 6 | 0 | 1 | 2 | 1 | 0 | 2 | True | 7 | -44.67 |
| 3 | 0 net 0 locked | shield | P1 | 20 | 4 | 1 | 3 | 0 | 0 | 3 | True | 6 | 60.75 |

Highlights:
- t184 star bot 4 (seat 2)
- t325 died bot 5 (seat 1) lives left 2
- t325 kill bot 0 (seat 3) → bot 5 (seat 1)
- t412 star bot 0 (seat 3)
- t462 died bot 4 (seat 2) lives left 2
- t462 kill bot 0 (seat 3) → bot 4 (seat 2)
- t478 died bot 5 (seat 1) lives left 1
- t478 kill bot 0 (seat 3) → bot 5 (seat 1)
- t721 died bot 5 (seat 1) lives left 0
- t721 kill bot 0 (seat 3) → bot 5 (seat 1)
