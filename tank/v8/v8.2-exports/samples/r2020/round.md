# Round 2020 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.125e-04. entropy 0.0082.

Partition: 1 0 6 4 / 7 2 5 3

PPO: 0:-0.034 1:-0.179 2:-0.079 3:-0.007 4:0.192 5:-0.038 6:0.246 7:-0.068

Reward terms, mean per network seat: dense +6.88, taken_out -18.60, place -12.50, idle -5.88, star_denied -2.53, total -32.63, idle windows 11.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 267250250  ended tick 1200

1/boost P1 34 (k0 s15 L2 d1) | 0/shield P3 7 (k1 s0 L2 d1) | 6/shield P2 16 (k2 s3 L2 d1) | 4/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 34 | 0 | 15 | 2 | 1 | 0 | 3 | True | 3 | 68.20 |
| 1 | 0 net 0 locked | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 18 | -99.34 |
| 2 | 6 net 6 free | shield | P2 | 16 | 2 | 3 | 2 | 1 | 0 | 1 | True | 10 | -44.87 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -76.00 |

Highlights:
- t230 died bot 0 (seat 1) lives left 2
- t230 kill bot 6 (seat 2) → bot 0 (seat 1)
- t291 died bot 6 (seat 2) lives left 2
- t291 kill bot 0 (seat 1) → bot 6 (seat 2)
- t298 star bot 1 (seat 0)
- t300 star bot 1 (seat 0)
- t352 star bot 1 (seat 0)
- t402 star bot 1 (seat 0)
- t450 star bot 1 (seat 0)
- t504 star bot 1 (seat 0)
- t554 star bot 1 (seat 0)
- t590 star bot 1 (seat 0)
- t1110 died bot 1 (seat 0) lives left 2
- t1110 kill bot 6 (seat 2) → bot 1 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 868341606  ended tick 1200

7/shield P2 11 (k1 s1 L3 d0) | 2/pierce P1 20 (k0 s8 L2 d1) | 5/shield P3 6 (k0 s0 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 2 | True | 19 | -7.00 |
| 1 | 2 net 2 locked | pierce | P1 | 20 | 0 | 8 | 2 | 1 | 1 | 2 | True | 2 | 45.34 |
| 2 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 4 | -44.25 |
| 3 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 15 | -103.09 |

Highlights:
- t118 star bot 7 (seat 0)
- t212 star bot 2 (seat 1)
- t256 star bot 2 (seat 1)
- t389 star bot 2 (seat 1)
- t438 star bot 2 (seat 1)
- t594 star bot 2 (seat 1)
- t604 star bot 2 (seat 1)
- t720 died bot 3 (seat 3) lives left 2
- t720 kill bot 7 (seat 0) → bot 3 (seat 3)
- t749 star bot 2 (seat 1)
- t985 died bot 2 (seat 1) lives left 2 (own_bomb)
- later star pickups omitted (kept the first 8)
