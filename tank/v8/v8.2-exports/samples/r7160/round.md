# Round 7160 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.676e-04. entropy 0.0036.

Partition: 6 4 3 2 / 0 5 7 1

PPO: 0:0.008 1:0.013 2:-0.086 3:-0.018 4:-0.087 5:0.055 6:-0.470 7:-0.002

Reward terms, mean per network seat: dense +4.94, taken_out -21.59, place -12.50, idle -3.06, star_denied -1.59, total -33.80, idle windows 6.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 516909458  ended tick 1200

6/shield P1 19 (k1 s5 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 3/cloak P4 6 (k0 s0 L3 d0) | 2/pierce P2 12 (k0 s4 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 19 | 1 | 5 | 3 | 0 | 0 | 3 | True | 3 | 60.50 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 12 | -59.25 |
| 2 | 3 net 3 locked | cloak | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 13 | -59.25 |
| 3 | 2 net 2 locked | pierce | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 2 | True | 1 | -39.17 |

Highlights:
- t120 star bot 2 (seat 3)
- t273 star bot 6 (seat 0)
- t366 died bot 2 (seat 3) lives left 2
- t366 kill bot 6 (seat 0) → bot 2 (seat 3)
- t402 star bot 6 (seat 0)
- t455 star bot 2 (seat 3)
- t507 star bot 2 (seat 3)
- t550 star bot 2 (seat 3)
- t800 star bot 6 (seat 0)
- t1141 star bot 6 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 689682462  ended tick 1200

0/shield P4 10 (k0 s3 L2 d1) | 5/shield P2 11 (k1 s3 L1 d2) | 7/shield P1 14 (k2 s2 L2 d1) | 1/boost P3 10 (k2 s0 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P4 | 10 | 0 | 3 | 2 | 1 | 0 | 2 | True | 4 | -86.89 |
| 1 | 5 net 5 free | shield | P2 | 11 | 1 | 3 | 1 | 2 | 0 | 1 | True | 2 | -61.47 |
| 2 | 7 net 7 free | shield | P1 | 14 | 2 | 2 | 2 | 1 | 0 | 3 | True | 5 | 34.10 |
| 3 | 1 net 1 locked | boost | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 9 | -59.01 |

Highlights:
- t461 star bot 0 (seat 0)
- t476 star bot 5 (seat 1)
- t488 star bot 5 (seat 1)
- t503 star bot 5 (seat 1)
- t565 died bot 5 (seat 1) lives left 2
- t565 kill bot 1 (seat 3) → bot 5 (seat 1)
- t630 star bot 0 (seat 0)
- t782 star bot 0 (seat 0)
- t810 died bot 0 (seat 0) lives left 2
- t810 kill bot 7 (seat 2) → bot 0 (seat 0)
- t833 died bot 5 (seat 1) lives left 1
- t833 kill bot 1 (seat 3) → bot 5 (seat 1)
- t884 star bot 7 (seat 2)
- t900 star bot 7 (seat 2)
- t939 died bot 7 (seat 2) lives left 2
- t939 kill bot 5 (seat 1) → bot 7 (seat 2)
- t991 died bot 1 (seat 3) lives left 2
- t991 kill bot 7 (seat 2) → bot 1 (seat 3)
