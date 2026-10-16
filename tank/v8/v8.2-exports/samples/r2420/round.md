# Round 2420 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.762e-04. entropy 0.0078.

Partition: 1 4 0 3 / 2 6 7 5

PPO: 0:-0.043 1:-0.079 2:-0.026 3:-0.104 4:0.062 5:-0.082 6:-0.359 7:1.116

Reward terms, mean per network seat: dense +2.12, taken_out -38.95, place -12.50, idle -6.44, star_denied -0.75, total -56.51, idle windows 12.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 593546556  ended tick 1200

1/boost P4 0 (k0 s0 L0 d3) | 4/shield P1 13 (k3 s0 L2 d1) | 0/shield P2 9 (k1 s0 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 3 | -180.39 |
| 1 | 4 net 4 free | shield | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 3 | True | 13 | 39.35 |
| 2 | 0 net 0 locked | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 22 | -8.00 |
| 3 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | -53.00 |

Highlights:
- t294 died bot 1 (seat 0) lives left 2
- t294 kill bot 4 (seat 1) → bot 1 (seat 0)
- t452 died bot 1 (seat 0) lives left 1
- t452 kill bot 4 (seat 1) → bot 1 (seat 0)
- t800 died bot 1 (seat 0) lives left 0
- t800 kill bot 4 (seat 1) → bot 1 (seat 0)
- t1065 died bot 4 (seat 1) lives left 2
- t1065 kill bot 0 (seat 2) → bot 4 (seat 1)

## Match 2  seed 847979045  ended tick 1200

2/pierce P3 9 (k1 s0 L3 d0) | 6/shield P1 16 (k0 s6 L2 d1) | 7/shield P4 2 (k0 s0 L1 d2) | 5/pierce P2 9 (k1 s2 L1 d2)

m2 tally  kills=2 deaths=5 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 21 | -50.50 |
| 1 | 6 net 6 free | shield | P1 | 16 | 0 | 6 | 2 | 1 | 0 | 2 | True | 7 | 15.82 |
| 2 | 7 net 7 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 2 | 1 | True | 8 | -142.25 |
| 3 | 5 net 5 free | pierce | P2 | 9 | 1 | 2 | 1 | 2 | 1 | 3 | True | 5 | -73.11 |

Highlights:
- t154 died bot 5 (seat 3) lives left 2
- t154 kill bot 2 (seat 0) → bot 5 (seat 3)
- t211 star bot 6 (seat 1)
- t280 star bot 6 (seat 1)
- t298 died bot 7 (seat 2) lives left 2 (own_bomb)
- t304 star bot 6 (seat 1)
- t365 star bot 6 (seat 1)
- t419 star bot 6 (seat 1)
- t488 died bot 6 (seat 1) lives left 2
- t488 kill bot 5 (seat 3) → bot 6 (seat 1)
- t713 star bot 6 (seat 1)
- t817 died bot 7 (seat 2) lives left 1 (own_bomb)
- t853 died bot 5 (seat 3) lives left 1 (own_bomb)
- t940 star bot 5 (seat 3)
- t978 star bot 5 (seat 3)
