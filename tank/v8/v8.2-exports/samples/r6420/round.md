# Round 6420 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.559e-04. entropy 0.0042.

Partition: 5 1 0 3 / 2 6 7 4

PPO: 0:-0.105 1:-0.030 2:-0.015 3:-0.154 4:0.064 5:-0.624 6:-0.438 7:-0.046

Reward terms, mean per network seat: dense +3.00, taken_out -13.73, place -12.50, idle -2.00, star_denied -1.03, total -26.26, idle windows 4.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 448776069  ended tick 1200

5/shield P1 9 (k1 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 0/shield P2 6 (k0 s0 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 3 | 50.50 |
| 1 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 7 | -95.69 |
| 2 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 0 | -21.50 |
| 3 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 2 | -21.00 |

Highlights:
- t757 died bot 1 (seat 1) lives left 2
- t757 kill bot 5 (seat 0) → bot 1 (seat 1)

## Match 2  seed 112801645  ended tick 1200

2/pierce P4 4 (k0 s0 L2 d1) | 6/shield P1 20 (k0 s7 L3 d0) | 7/shield P3 7 (k1 s0 L2 d1) | 4/shield P2 18 (k2 s4 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 13 | -74.03 |
| 1 | 6 net 6 free | shield | P1 | 20 | 0 | 7 | 3 | 0 | 0 | 1 | True | 2 | 61.00 |
| 2 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 3 | -84.36 |
| 3 | 4 net 4 free | shield | P2 | 18 | 2 | 4 | 2 | 1 | 0 | 3 | True | 2 | -25.03 |

Highlights:
- t298 star bot 6 (seat 1)
- t300 star bot 6 (seat 1)
- t310 star bot 6 (seat 1)
- t330 star bot 4 (seat 3)
- t341 star bot 6 (seat 1)
- t437 died bot 7 (seat 2) lives left 2
- t437 kill bot 4 (seat 3) → bot 7 (seat 2)
- t648 died bot 4 (seat 3) lives left 2
- t648 kill bot 7 (seat 2) → bot 4 (seat 3)
- t830 star bot 6 (seat 1)
- t868 star bot 6 (seat 1)
- t868 star bot 4 (seat 3)
- t1165 died bot 2 (seat 0) lives left 2
- t1165 kill bot 4 (seat 3) → bot 2 (seat 0)
- later star pickups omitted (kept the first 8)
