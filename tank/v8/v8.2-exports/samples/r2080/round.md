# Round 2080 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.074e-04. entropy 0.0081.

Partition: 2 0 7 3 / 1 5 6 4

PPO: 0:0.012 1:-0.097 2:-0.159 3:-0.012 4:-0.121 5:-0.062 6:1.261 7:0.209

Reward terms, mean per network seat: dense +2.50, taken_out -25.99, place -12.50, idle -3.75, star_denied -0.84, total -40.58, idle windows 7.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 932970879  ended tick 1200

2/pierce P2 9 (k1 s0 L3 d0) | 0/shield P4 4 (k0 s0 L2 d1) | 7/shield P3 7 (k1 s0 L2 d1) | 3/cloak P1 10 (k0 s3 L2 d1)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 9 | -2.75 |
| 1 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 10 | -70.53 |
| 2 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 7 | -82.89 |
| 3 | 3 net 3 locked | cloak | P1 | 10 | 0 | 3 | 2 | 1 | 1 | 1 | True | 4 | 15.27 |

Highlights:
- t506 died bot 7 (seat 2) lives left 2
- t506 kill bot 2 (seat 0) → bot 7 (seat 2)
- t609 died bot 3 (seat 3) lives left 2 (own_bomb)
- t917 star bot 3 (seat 3)
- t950 star bot 3 (seat 3)
- t1150 star bot 3 (seat 3)
- t1165 died bot 0 (seat 1) lives left 2
- t1165 kill bot 7 (seat 2) → bot 0 (seat 1)

## Match 2  seed 52575060  ended tick 1200

1/boost P2 12 (k2 s1 L2 d1) | 5/shield P1 14 (k0 s5 L2 d1) | 6/shield P4 5 (k1 s0 L1 d2) | 4/shield P3 9 (k1 s0 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 12 | 2 | 1 | 2 | 1 | 0 | 2 | True | 6 | -41.31 |
| 1 | 5 net 5 free | shield | P1 | 14 | 0 | 5 | 2 | 1 | 0 | 3 | True | 2 | 32.23 |
| 2 | 6 net 6 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 1 | True | 7 | -127.70 |
| 3 | 4 net 4 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 15 | -47.00 |

Highlights:
- t186 star bot 1 (seat 0)
- t321 star bot 5 (seat 1)
- t398 died bot 6 (seat 2) lives left 2
- t398 kill bot 1 (seat 0) → bot 6 (seat 2)
- t401 died bot 1 (seat 0) lives left 2
- t401 kill bot 6 (seat 2) → bot 1 (seat 0)
- t412 star bot 5 (seat 1)
- t453 star bot 5 (seat 1)
- t485 star bot 5 (seat 1)
- t503 star bot 5 (seat 1)
- t869 died bot 5 (seat 1) lives left 2
- t869 kill bot 4 (seat 3) → bot 5 (seat 1)
- t960 died bot 6 (seat 2) lives left 1
- t960 kill bot 1 (seat 0) → bot 6 (seat 2)
