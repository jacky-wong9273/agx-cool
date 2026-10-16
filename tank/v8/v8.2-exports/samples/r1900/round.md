# Round 1900 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.223e-04. entropy 0.0083.

Partition: 4 2 0 3 / 5 7 6 1

PPO: 0:-0.114 1:-0.055 2:-0.004 3:-0.209 4:-0.390 5:-0.562 6:-0.008 7:-0.160

Reward terms, mean per network seat: dense +2.75, taken_out -17.44, place -12.50, idle -4.62, star_denied -1.03, total -32.84, idle windows 9.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 321393349  ended tick 1200

4/shield P2 7 (k1 s0 L2 d1) | 2/pierce P3 6 (k0 s0 L3 d0) | 0/shield P1 9 (k1 s0 L3 d0) | 3/cloak P4 0 (k0 s0 L0 d3)

m1 tally  kills=2 deaths=4 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 1 | 3 | True | 10 | -13.27 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 18 | -49.00 |
| 2 | 0 net 0 locked | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 20 | 42.50 |
| 3 | 3 net 3 locked | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | False | 7 | -174.34 |

Highlights:
- t295 died bot 3 (seat 3) lives left 2
- t295 kill bot 0 (seat 2) → bot 3 (seat 3)
- t432 died bot 3 (seat 3) lives left 1 (own_bomb)
- t960 died bot 3 (seat 3) lives left 0
- t960 kill bot 4 (seat 0) → bot 3 (seat 3)
- t1089 died bot 4 (seat 0) lives left 2 (own_bomb)

## Match 2  seed 758162987  ended tick 1200

5/shield P1 22 (k0 s8 L3 d0) | 7/shield P2 12 (k0 s3 L3 d0) | 6/cloak P3 7 (k1 s0 L2 d1) | 1/boost P4 7 (k1 s0 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 22 | 0 | 8 | 3 | 0 | 0 | 1 | True | 3 | 62.75 |
| 1 | 7 net 7 free | shield | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 1 | True | 2 | 2.00 |
| 2 | 6 net 6 free | cloak | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 8 | -69.37 |
| 3 | 1 net 1 locked | boost | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 6 | -64.02 |

Highlights:
- t197 star bot 7 (seat 1)
- t250 star bot 7 (seat 1)
- t268 star bot 5 (seat 0)
- t361 star bot 7 (seat 1)
- t612 star bot 5 (seat 0)
- t635 star bot 5 (seat 0)
- t672 star bot 5 (seat 0)
- t721 star bot 5 (seat 0)
- t1032 died bot 6 (seat 2) lives left 2
- t1032 kill bot 1 (seat 3) → bot 6 (seat 2)
- t1089 died bot 1 (seat 3) lives left 2
- t1089 kill bot 6 (seat 2) → bot 1 (seat 3)
- later star pickups omitted (kept the first 8)
