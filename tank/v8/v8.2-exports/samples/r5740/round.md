# Round 5740 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.464e-04. entropy 0.0048.

Partition: 1 2 3 4 / 0 7 5 6

PPO: 0:0.046 1:-0.116 2:-0.106 3:-0.067 4:0.006 5:-0.445 6:0.513 7:-0.043

Reward terms, mean per network seat: dense +6.56, taken_out -12.96, place -12.50, idle -3.69, star_denied -2.31, total -24.90, idle windows 7.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 967736464  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0) | 3/cloak P1 26 (k0 s10 L3 d0) | 4/shield P2 16 (k0 s5 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 17 | -62.25 |
| 1 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 8 | -57.75 |
| 2 | 3 net 3 locked | cloak | P1 | 26 | 0 | 10 | 3 | 0 | 0 | 3 | True | 3 | 67.25 |
| 3 | 4 net 4 free | shield | P2 | 16 | 0 | 5 | 3 | 0 | 0 | 1 | True | 4 | 4.50 |

Highlights:
- t319 star bot 4 (seat 3)
- t434 star bot 3 (seat 2)
- t456 star bot 3 (seat 2)
- t535 star bot 3 (seat 2)
- t550 star bot 3 (seat 2)
- t580 star bot 4 (seat 3)
- t600 star bot 3 (seat 2)
- t700 star bot 3 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 996078549  ended tick 1200

0/shield P3 6 (k0 s3 L0 d3) | 7/shield P4 6 (k0 s0 L3 d0) | 5/shield P1 18 (k4 s0 L3 d0) | 6/shield P2 18 (k0 s7 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 6 | 0 | 3 | 0 | 3 | 0 | 0 | False | 2 | -113.31 |
| 1 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 14 | -70.50 |
| 2 | 5 net 5 free | shield | P1 | 18 | 4 | 0 | 3 | 0 | 0 | 1 | True | 8 | 54.50 |
| 3 | 6 net 6 free | shield | P2 | 18 | 0 | 7 | 2 | 1 | 0 | 2 | True | 3 | -21.66 |

Highlights:
- t167 star bot 0 (seat 0)
- t226 star bot 0 (seat 0)
- t307 star bot 0 (seat 0)
- t450 star bot 6 (seat 3)
- t473 star bot 6 (seat 3)
- t500 star bot 6 (seat 3)
- t550 star bot 6 (seat 3)
- t579 star bot 6 (seat 3)
- t682 died bot 0 (seat 0) lives left 2
- t682 kill bot 5 (seat 2) → bot 0 (seat 0)
- t730 died bot 6 (seat 3) lives left 2
- t730 kill bot 5 (seat 2) → bot 6 (seat 3)
- t790 died bot 0 (seat 0) lives left 1
- t790 kill bot 5 (seat 2) → bot 0 (seat 0)
- t1083 died bot 0 (seat 0) lives left 0
- t1083 kill bot 5 (seat 2) → bot 0 (seat 0)
- later star pickups omitted (kept the first 8)
