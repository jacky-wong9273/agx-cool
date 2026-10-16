# Round 4940 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.586e-04. entropy 0.0056.

Partition: 7 1 6 3 / 2 0 4 5

PPO: 0:-0.108 1:-0.078 2:-0.075 3:0.051 4:-0.272 5:-0.081 6:0.026 7:-0.003

Reward terms, mean per network seat: dense +6.25, taken_out -15.45, place -12.50, idle -5.31, star_denied -2.16, total -29.17, idle windows 10.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 10754327  ended tick 1200

7/shield P4 6 (k0 s0 L3 d0) | 1/boost P2 8 (k0 s1 L3 d0) | 6/shield P1 20 (k2 s5 L2 d1) | 3/cloak P3 7 (k1 s1 L1 d2)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -73.75 |
| 1 | 1 net 1 locked | boost | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 11 | -5.00 |
| 2 | 6 net 6 free | shield | P1 | 20 | 2 | 5 | 2 | 1 | 0 | 3 | True | 8 | 13.68 |
| 3 | 3 net 3 locked | cloak | P3 | 7 | 1 | 1 | 1 | 2 | 0 | 2 | True | 1 | -83.06 |

Highlights:
- t192 star bot 6 (seat 2)
- t206 star bot 6 (seat 2)
- t231 died bot 6 (seat 2) lives left 2
- t231 kill bot 3 (seat 3) → bot 6 (seat 2)
- t709 died bot 3 (seat 3) lives left 2
- t709 kill bot 6 (seat 2) → bot 3 (seat 3)
- t809 star bot 6 (seat 2)
- t850 star bot 6 (seat 2)
- t900 star bot 6 (seat 2)
- t959 star bot 1 (seat 1)
- t1062 star bot 3 (seat 3)
- t1083 died bot 3 (seat 3) lives left 1
- t1083 kill bot 6 (seat 2) → bot 3 (seat 3)

## Match 2  seed 729788678  ended tick 1200

2/pierce P4 4 (k0 s0 L2 d1) | 0/shield P1 32 (k0 s13 L3 d0) | 4/shield P2 12 (k0 s3 L3 d0) | 5/shield P3 9 (k1 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 13 | -106.70 |
| 1 | 0 net 0 locked | shield | P1 | 32 | 0 | 13 | 3 | 0 | 0 | 3 | True | 9 | 70.75 |
| 2 | 4 net 4 free | shield | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 4 | 0.75 |
| 3 | 5 net 5 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 16 | -50.00 |

Highlights:
- t345 star bot 4 (seat 2)
- t522 star bot 0 (seat 1)
- t598 star bot 0 (seat 1)
- t600 star bot 0 (seat 1)
- t650 died bot 2 (seat 0) lives left 2
- t650 kill bot 5 (seat 3) → bot 2 (seat 0)
- t653 star bot 0 (seat 1)
- t700 star bot 0 (seat 1)
- t754 star bot 0 (seat 1)
- t800 star bot 0 (seat 1)
- later star pickups omitted (kept the first 8)
