# Round 7540 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.279e-04. entropy 0.0032.

Partition: 5 4 1 7 / 3 6 0 2

PPO: 0:-0.023 1:-0.086 2:0.054 3:-0.175 4:-0.047 5:-0.121 6:0.086 7:-0.054

Reward terms, mean per network seat: dense +5.25, taken_out -29.02, place -12.50, idle -3.81, star_denied -1.59, total -41.67, idle windows 7.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 408553177  ended tick 1200

5/shield P2 13 (k1 s3 L2 d1) | 4/shield P4 4 (k0 s0 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0) | 7/shield P1 15 (k1 s3 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 13 | 1 | 3 | 2 | 1 | 0 | 3 | True | 5 | -16.95 |
| 1 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 15 | -99.03 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -52.00 |
| 3 | 7 net 7 free | shield | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 2 | True | 8 | 53.75 |

Highlights:
- t377 star bot 5 (seat 0)
- t390 star bot 7 (seat 3)
- t534 star bot 5 (seat 0)
- t792 died bot 4 (seat 1) lives left 2
- t792 kill bot 5 (seat 0) → bot 4 (seat 1)
- t824 star bot 5 (seat 0)
- t926 died bot 5 (seat 0) lives left 2
- t926 kill bot 7 (seat 3) → bot 5 (seat 0)
- t1084 star bot 7 (seat 3)
- t1108 star bot 7 (seat 3)

## Match 2  seed 192137480  ended tick 1200

3/cloak P4 5 (k1 s0 L1 d2) | 6/shield P1 21 (k1 s7 L2 d1) | 0/shield P3 9 (k1 s1 L2 d1) | 2/pierce P2 16 (k2 s3 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 1 | True | 4 | -126.54 |
| 1 | 6 net 6 free | shield | P1 | 21 | 1 | 7 | 2 | 1 | 0 | 3 | True | 1 | 19.76 |
| 2 | 0 net 0 locked | shield | P3 | 9 | 1 | 1 | 2 | 1 | 0 | 2 | True | 5 | -75.52 |
| 3 | 2 net 2 locked | pierce | P2 | 16 | 2 | 3 | 2 | 1 | 0 | 3 | True | 3 | -36.85 |

Highlights:
- t180 star bot 2 (seat 3)
- t195 star bot 6 (seat 1)
- t256 star bot 6 (seat 1)
- t331 died bot 6 (seat 1) lives left 2
- t331 kill bot 2 (seat 3) → bot 6 (seat 1)
- t348 died bot 2 (seat 3) lives left 2
- t348 kill bot 3 (seat 0) → bot 2 (seat 3)
- t421 star bot 6 (seat 1)
- t456 star bot 6 (seat 1)
- t475 star bot 2 (seat 3)
- t485 died bot 3 (seat 0) lives left 2
- t485 kill bot 0 (seat 2) → bot 3 (seat 0)
- t580 star bot 2 (seat 3)
- t588 star bot 6 (seat 1)
- t680 died bot 0 (seat 2) lives left 2
- t680 kill bot 6 (seat 1) → bot 0 (seat 2)
- t937 died bot 3 (seat 0) lives left 1
- t937 kill bot 2 (seat 3) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)
