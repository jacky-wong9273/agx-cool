# Round 7080 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.765e-04. entropy 0.0036.

Partition: 4 5 1 0 / 7 3 2 6

PPO: 0:0.020 1:-0.090 2:0.076 3:0.034 4:-0.007 5:0.090 6:-0.127 7:0.022

Reward terms, mean per network seat: dense +6.44, taken_out -16.50, place -12.50, idle -3.31, star_denied -2.34, total -28.22, idle windows 6.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 504984466  ended tick 1200

4/shield P4 9 (k1 s0 L3 d0) | 5/shield P2 18 (k0 s7 L2 d1) | 1/boost P3 11 (k1 s1 L3 d0) | 0/shield P1 20 (k0 s8 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 7 | -65.50 |
| 1 | 5 net 5 free | shield | P2 | 18 | 0 | 7 | 2 | 1 | 0 | 2 | True | 3 | -38.47 |
| 2 | 1 net 1 locked | boost | P3 | 11 | 1 | 1 | 3 | 0 | 0 | 2 | True | 17 | -48.25 |
| 3 | 0 net 0 locked | shield | P1 | 20 | 0 | 8 | 2 | 1 | 0 | 2 | True | 0 | 23.23 |

Highlights:
- t155 star bot 1 (seat 2)
- t210 died bot 5 (seat 1) lives left 2
- t210 kill bot 1 (seat 2) → bot 5 (seat 1)
- t319 star bot 5 (seat 1)
- t329 star bot 5 (seat 1)
- t400 star bot 5 (seat 1)
- t452 star bot 5 (seat 1)
- t492 star bot 0 (seat 3)
- t503 star bot 0 (seat 3)
- t534 died bot 0 (seat 3) lives left 2
- t534 kill bot 4 (seat 0) → bot 0 (seat 3)
- t600 star bot 5 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 723533951  ended tick 1200

7/shield P3 11 (k1 s1 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1) | 2/pierce P1 15 (k1 s3 L3 d0) | 6/shield P2 14 (k0 s5 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 11 | 1 | 1 | 3 | 0 | 0 | 3 | True | 9 | -42.00 |
| 1 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 12 | -101.89 |
| 2 | 2 net 2 locked | pierce | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 2 | True | 2 | 56.00 |
| 3 | 6 net 6 free | shield | P2 | 14 | 0 | 5 | 2 | 1 | 0 | 3 | True | 3 | -8.84 |

Highlights:
- t116 star bot 2 (seat 2)
- t318 star bot 6 (seat 3)
- t393 star bot 7 (seat 0)
- t413 star bot 6 (seat 3)
- t577 star bot 6 (seat 3)
- t600 star bot 6 (seat 3)
- t713 died bot 3 (seat 1) lives left 2
- t713 kill bot 2 (seat 2) → bot 3 (seat 1)
- t870 star bot 2 (seat 2)
- t882 star bot 2 (seat 2)
- t1029 died bot 6 (seat 3) lives left 2
- t1029 kill bot 7 (seat 0) → bot 6 (seat 3)
- later star pickups omitted (kept the first 8)
