# Round 6540 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.407e-04. entropy 0.0041.

Partition: 2 7 4 1 / 0 3 6 5

PPO: 0:0.134 1:-0.007 2:-0.052 3:0.056 4:-0.048 5:0.481 6:-0.096 7:0.010

Reward terms, mean per network seat: dense +5.94, taken_out -19.95, place -12.50, idle -4.19, star_denied -1.97, total -32.66, idle windows 8.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 124313479  ended tick 1200

2/pierce P2 7 (k1 s0 L2 d1) | 7/shield P4 4 (k0 s0 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 1/boost P1 9 (k1 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 10 | -46.58 |
| 1 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 14 | -108.68 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 3 | -42.50 |
| 3 | 1 net 1 locked | boost | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 10 | 48.00 |

Highlights:
- t400 died bot 2 (seat 0) lives left 2
- t400 kill bot 1 (seat 3) → bot 2 (seat 0)
- t488 died bot 7 (seat 1) lives left 2
- t488 kill bot 2 (seat 0) → bot 7 (seat 1)

## Match 2  seed 856341519  ended tick 1200

0/shield P2 17 (k1 s5 L2 d1) | 3/cloak P3 14 (k0 s6 L1 d2) | 6/shield P1 30 (k2 s9 L3 d0) | 5/shield P4 8 (k0 s1 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 17 | 1 | 5 | 2 | 1 | 0 | 3 | True | 4 | -7.14 |
| 1 | 3 net 3 locked | cloak | P3 | 14 | 0 | 6 | 1 | 2 | 0 | 3 | True | 6 | -101.92 |
| 2 | 6 net 6 free | shield | P1 | 30 | 2 | 9 | 3 | 0 | 0 | 2 | True | 1 | 70.00 |
| 3 | 5 net 5 free | shield | P4 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 19 | -72.50 |

Highlights:
- t118 star bot 5 (seat 3)
- t179 star bot 6 (seat 2)
- t312 star bot 6 (seat 2)
- t336 star bot 0 (seat 0)
- t346 star bot 3 (seat 1)
- t415 star bot 3 (seat 1)
- t420 died bot 3 (seat 1) lives left 2
- t420 kill bot 0 (seat 0) → bot 3 (seat 1)
- t454 star bot 6 (seat 2)
- t550 star bot 6 (seat 2)
- t911 died bot 3 (seat 1) lives left 1
- t911 kill bot 6 (seat 2) → bot 3 (seat 1)
- t1052 died bot 0 (seat 0) lives left 2
- t1052 kill bot 6 (seat 2) → bot 0 (seat 0)
- later star pickups omitted (kept the first 8)
