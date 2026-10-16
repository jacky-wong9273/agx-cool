# Round 5580 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.685e-04. entropy 0.0050.

Partition: 7 4 3 6 / 0 2 5 1

PPO: 0:0.064 1:-0.081 2:0.156 3:-0.132 4:-0.134 5:0.036 6:0.026 7:-0.048

Reward terms, mean per network seat: dense +4.88, taken_out -15.68, place -12.50, idle -4.69, star_denied -1.69, total -29.68, idle windows 9.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 986421869  ended tick 1200

7/shield P4 4 (k0 s0 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 3/cloak P1 32 (k2 s11 L2 d1) | 6/shield P2 17 (k1 s5 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 23 | -77.29 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 18 | -53.00 |
| 2 | 3 net 3 locked | cloak | P1 | 32 | 2 | 11 | 2 | 1 | 0 | 3 | True | 4 | 49.69 |
| 3 | 6 net 6 free | shield | P2 | 17 | 1 | 5 | 2 | 1 | 0 | 1 | True | 4 | -12.90 |

Highlights:
- t304 star bot 3 (seat 2)
- t306 star bot 6 (seat 3)
- t398 star bot 3 (seat 2)
- t400 star bot 3 (seat 2)
- t407 star bot 6 (seat 3)
- t447 star bot 3 (seat 2)
- t450 star bot 3 (seat 2)
- t652 star bot 6 (seat 3)
- t886 died bot 3 (seat 2) lives left 2
- t886 kill bot 6 (seat 3) → bot 3 (seat 2)
- t974 died bot 6 (seat 3) lives left 2
- t974 kill bot 3 (seat 2) → bot 6 (seat 3)
- t1197 died bot 7 (seat 0) lives left 2
- t1197 kill bot 3 (seat 2) → bot 7 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 579409168  ended tick 1200

0/shield P2 8 (k0 s2 L2 d1) | 2/pierce P3 7 (k1 s0 L2 d1) | 5/shield P1 9 (k1 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1)

m2 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 1 | True | 5 | -41.47 |
| 1 | 2 net 2 locked | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 1 | 2 | True | 3 | -82.48 |
| 2 | 5 net 5 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 17 | 44.00 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 1 | -64.02 |

Highlights:
- t442 died bot 2 (seat 1) lives left 2 (own_bomb)
- t478 died bot 0 (seat 0) lives left 2
- t478 kill bot 5 (seat 2) → bot 0 (seat 0)
- t586 star bot 0 (seat 0)
- t605 star bot 0 (seat 0)
- t1184 died bot 1 (seat 3) lives left 2
- t1184 kill bot 2 (seat 1) → bot 1 (seat 3)
