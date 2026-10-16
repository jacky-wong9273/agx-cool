# Round 8920 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.257e-04. entropy 0.0020.

Partition: 0 6 7 1 / 4 2 3 5

PPO: 0:-0.048 1:-0.029 2:-0.105 3:-0.043 4:-0.106 5:0.008 6:-0.218 7:-0.022

Reward terms, mean per network seat: dense +4.50, taken_out -8.79, place -12.50, idle -5.38, star_denied -1.50, total -23.67, idle windows 10.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 748764202  ended tick 1200

0/shield P1 10 (k0 s2 L3 d0) | 6/shield P2 9 (k1 s0 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 1 | 53.50 |
| 1 | 6 net 6 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 16 | -6.50 |
| 2 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 7 | -44.00 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 21 | -78.87 |

Highlights:
- t368 star bot 0 (seat 0)
- t379 star bot 0 (seat 0)
- t1130 died bot 1 (seat 3) lives left 2
- t1130 kill bot 6 (seat 1) → bot 1 (seat 3)

## Match 2  seed 956710206  ended tick 1200

4/shield P4 9 (k1 s0 L3 d0) | 2/pierce P2 12 (k2 s0 L3 d0) | 3/cloak P1 24 (k0 s11 L1 d2) | 5/shield P3 10 (k0 s3 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 22 | -72.00 |
| 1 | 2 net 2 locked | pierce | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 14 | -5.00 |
| 2 | 3 net 3 locked | cloak | P1 | 24 | 0 | 11 | 1 | 2 | 0 | 3 | True | 1 | 29.24 |
| 3 | 5 net 5 free | shield | P3 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 4 | -65.70 |

Highlights:
- t337 star bot 5 (seat 3)
- t343 star bot 3 (seat 2)
- t451 star bot 3 (seat 2)
- t463 star bot 3 (seat 2)
- t469 star bot 5 (seat 3)
- t517 star bot 3 (seat 2)
- t550 star bot 3 (seat 2)
- t632 star bot 3 (seat 2)
- t781 died bot 3 (seat 2) lives left 2
- t781 kill bot 2 (seat 1) → bot 3 (seat 2)
- t852 died bot 5 (seat 3) lives left 2
- t852 kill bot 4 (seat 0) → bot 5 (seat 3)
- t1093 died bot 3 (seat 2) lives left 1
- t1093 kill bot 2 (seat 1) → bot 3 (seat 2)
- later star pickups omitted (kept the first 8)
