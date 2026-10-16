# Round 9180 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.149e-04. entropy 0.0017.

Partition: 3 7 0 6 / 1 2 4 5

PPO: 0:0.079 1:0.117 2:0.112 3:-0.043 4:-0.066 5:-0.011 6:-0.209 7:0.125

Reward terms, mean per network seat: dense +3.06, taken_out -43.82, place -12.50, idle -4.88, star_denied -0.66, total -58.79, idle windows 9.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 122493866  ended tick 1200

3/cloak P3 10 (k0 s4 L1 d2) | 7/shield P4 0 (k0 s0 L0 d3) | 0/shield P1 18 (k2 s3 L3 d0) | 6/shield P2 15 (k3 s0 L3 d0)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 10 | 0 | 4 | 1 | 2 | 0 | 2 | True | 3 | -122.22 |
| 1 | 7 net 7 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 0 | -179.79 |
| 2 | 0 net 0 locked | shield | P1 | 18 | 2 | 3 | 3 | 0 | 0 | 2 | True | 1 | 59.50 |
| 3 | 6 net 6 free | shield | P2 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 18 | -2.25 |

Highlights:
- t241 star bot 3 (seat 0)
- t252 star bot 3 (seat 0)
- t282 star bot 0 (seat 2)
- t292 died bot 7 (seat 1) lives left 2
- t292 kill bot 6 (seat 3) → bot 7 (seat 1)
- t293 died bot 3 (seat 0) lives left 2
- t293 kill bot 0 (seat 2) → bot 3 (seat 0)
- t442 star bot 0 (seat 2)
- t498 star bot 3 (seat 0)
- t500 star bot 3 (seat 0)
- t530 died bot 3 (seat 0) lives left 1
- t530 kill bot 0 (seat 2) → bot 3 (seat 0)
- t531 died bot 7 (seat 1) lives left 1
- t531 kill bot 6 (seat 3) → bot 7 (seat 1)
- t644 star bot 0 (seat 2)
- t770 died bot 7 (seat 1) lives left 0
- t770 kill bot 6 (seat 3) → bot 7 (seat 1)

## Match 2  seed 797286839  ended tick 1200

1/boost P2 8 (k2 s0 L1 d2) | 2/pierce P1 9 (k1 s0 L3 d0) | 4/shield P3 7 (k1 s0 L2 d1) | 5/shield P4 5 (k1 s0 L1 d2)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 1 | True | 9 | -63.01 |
| 1 | 2 net 2 locked | pierce | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 16 | 45.00 |
| 2 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 12 | -62.38 |
| 3 | 5 net 5 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 1 | True | 19 | -145.20 |

Highlights:
- t470 died bot 5 (seat 3) lives left 2
- t470 kill bot 1 (seat 0) → bot 5 (seat 3)
- t608 died bot 1 (seat 0) lives left 2
- t608 kill bot 2 (seat 1) → bot 1 (seat 0)
- t668 died bot 5 (seat 3) lives left 1
- t668 kill bot 4 (seat 2) → bot 5 (seat 3)
- t874 died bot 1 (seat 0) lives left 1
- t874 kill bot 5 (seat 3) → bot 1 (seat 0)
- t978 died bot 4 (seat 2) lives left 2
- t978 kill bot 1 (seat 0) → bot 4 (seat 2)
