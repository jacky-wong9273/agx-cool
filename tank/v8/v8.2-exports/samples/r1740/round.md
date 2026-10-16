# Round 1740 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.345e-04. entropy 0.0084.

Partition: 7 4 0 2 / 6 5 1 3

PPO: 0:0.016 1:0.038 2:-0.051 3:0.003 4:0.102 5:0.235 6:-0.357 7:-0.093

Reward terms, mean per network seat: dense +5.69, taken_out -7.19, place -12.50, idle -6.75, star_denied -2.06, total -22.82, idle windows 13.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 956043677  ended tick 1200

7/shield P3 6 (k0 s0 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0) | 0/shield P2 10 (k0 s3 L2 d1) | 2/pierce P1 15 (k1 s3 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -59.50 |
| 1 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -63.50 |
| 2 | 0 net 0 locked | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 10 | -24.97 |
| 3 | 2 net 2 locked | pierce | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 3 | True | 13 | 51.25 |

Highlights:
- t370 star bot 2 (seat 3)
- t400 star bot 2 (seat 3)
- t517 star bot 2 (seat 3)
- t527 star bot 0 (seat 2)
- t612 star bot 0 (seat 2)
- t678 star bot 0 (seat 2)
- t892 died bot 0 (seat 2) lives left 2
- t892 kill bot 2 (seat 3) → bot 0 (seat 2)

## Match 2  seed 876363011  ended tick 1200

6/pierce P3 10 (k0 s3 L2 d1) | 5/pierce P4 4 (k0 s0 L2 d1) | 1/boost P1 30 (k0 s12 L3 d0) | 3/cloak P2 14 (k2 s1 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | pierce | P3 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 8 | -65.97 |
| 1 | 5 net 5 free | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 21 | -87.11 |
| 2 | 1 net 1 locked | boost | P1 | 30 | 0 | 12 | 3 | 0 | 0 | 2 | True | 5 | 70.00 |
| 3 | 3 net 3 locked | cloak | P2 | 14 | 2 | 1 | 3 | 0 | 0 | 1 | True | 12 | -2.75 |

Highlights:
- t179 star bot 3 (seat 3)
- t296 star bot 6 (seat 0)
- t356 star bot 6 (seat 0)
- t400 star bot 6 (seat 0)
- t442 star bot 1 (seat 2)
- t527 star bot 1 (seat 2)
- t583 star bot 1 (seat 2)
- t609 star bot 1 (seat 2)
- t892 died bot 6 (seat 0) lives left 2
- t892 kill bot 3 (seat 3) → bot 6 (seat 0)
- t1072 died bot 5 (seat 1) lives left 2
- t1072 kill bot 3 (seat 3) → bot 5 (seat 1)
- later star pickups omitted (kept the first 8)
