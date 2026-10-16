# Round 2000 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.141e-04. entropy 0.0082.

Partition: 1 4 7 5 / 3 6 2 0

PPO: 0:-0.035 1:0.034 2:-0.079 3:-0.102 4:-0.050 5:-0.210 6:-0.101 7:-0.170

Reward terms, mean per network seat: dense +1.94, taken_out -16.44, place -12.50, idle -4.88, star_denied -0.66, total -32.53, idle windows 9.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 687353305  ended tick 1200

1/boost P1 16 (k0 s6 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 7/shield P2 9 (k1 s0 L3 d0) | 5/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 16 | 0 | 6 | 2 | 1 | 0 | 1 | True | 3 | 15.19 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 22 | -63.00 |
| 2 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 9 | -3.50 |
| 3 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 1 | -52.50 |

Highlights:
- t250 star bot 1 (seat 0)
- t373 star bot 1 (seat 0)
- t391 died bot 1 (seat 0) lives left 2
- t391 kill bot 7 (seat 2) → bot 1 (seat 0)
- t1098 star bot 1 (seat 0)
- t1100 star bot 1 (seat 0)
- t1162 star bot 1 (seat 0)
- t1200 star bot 1 (seat 0)

## Match 2  seed 965677055  ended tick 1200

3/cloak P3 6 (k0 s0 L3 d0) | 6/shield P1 12 (k2 s0 L3 d0) | 2/pierce P2 9 (k1 s1 L2 d1) | 0/shield P4 2 (k0 s0 L1 d2)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -52.25 |
| 1 | 6 net 6 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 5 | 52.75 |
| 2 | 2 net 2 locked | pierce | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 2 | True | 6 | -26.35 |
| 3 | 0 net 0 locked | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 9 | -130.58 |

Highlights:
- t461 died bot 0 (seat 3) lives left 2
- t461 kill bot 6 (seat 1) → bot 0 (seat 3)
- t555 star bot 2 (seat 2)
- t835 died bot 2 (seat 2) lives left 2
- t835 kill bot 6 (seat 1) → bot 2 (seat 2)
- t923 died bot 0 (seat 3) lives left 1
- t923 kill bot 2 (seat 2) → bot 0 (seat 3)
