# Round 6500 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.457e-04. entropy 0.0042.

Partition: 1 5 3 2 / 0 4 7 6

PPO: 0:-0.025 1:0.024 2:0.067 3:-0.113 4:-0.004 5:1.023 6:-0.027 7:-0.169

Reward terms, mean per network seat: dense +5.19, taken_out -24.37, place -12.50, idle -3.56, star_denied -1.59, total -36.84, idle windows 7.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 385016032  ended tick 1200

1/boost P3 5 (k1 s0 L1 d2) | 5/shield P4 5 (k1 s0 L1 d2) | 3/cloak P2 12 (k0 s3 L3 d0) | 2/pierce P1 28 (k2 s8 L3 d0)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 0 | False | 16 | -93.38 |
| 1 | 5 net 5 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 18 | -107.17 |
| 2 | 3 net 3 locked | cloak | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 3 | 2.50 |
| 3 | 2 net 2 locked | pierce | P1 | 28 | 2 | 8 | 3 | 0 | 0 | 2 | True | 5 | 68.25 |

Highlights:
- t328 star bot 2 (seat 3)
- t355 star bot 2 (seat 3)
- t418 star bot 2 (seat 3)
- t479 star bot 2 (seat 3)
- t504 star bot 2 (seat 3)
- t525 died bot 5 (seat 1) lives left 2
- t525 kill bot 2 (seat 3) → bot 5 (seat 1)
- t526 star bot 3 (seat 2)
- t550 star bot 2 (seat 3)
- t599 star bot 3 (seat 2)
- t743 died bot 1 (seat 0) lives left 2
- t743 kill bot 2 (seat 3) → bot 1 (seat 0)
- t1130 died bot 5 (seat 1) lives left 1
- t1130 kill bot 1 (seat 0) → bot 5 (seat 1)
- t1181 died bot 1 (seat 0) lives left 1
- t1181 kill bot 5 (seat 1) → bot 1 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 427956238  ended tick 1200

0/shield P3 6 (k0 s2 L1 d2) | 4/shield P1 17 (k3 s1 L3 d0) | 7/shield P4 6 (k0 s0 L3 d0) | 6/shield P2 10 (k0 s3 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 6 | 0 | 2 | 1 | 2 | 0 | 2 | True | 5 | -123.36 |
| 1 | 4 net 4 free | shield | P1 | 17 | 3 | 1 | 3 | 0 | 0 | 2 | True | 3 | 57.75 |
| 2 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 5 | -65.00 |
| 3 | 6 net 6 free | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 2 | True | 2 | -34.30 |

Highlights:
- t283 star bot 0 (seat 0)
- t356 star bot 6 (seat 3)
- t421 died bot 0 (seat 0) lives left 2
- t421 kill bot 4 (seat 1) → bot 0 (seat 0)
- t476 star bot 6 (seat 3)
- t504 star bot 6 (seat 3)
- t548 died bot 0 (seat 0) lives left 1
- t548 kill bot 4 (seat 1) → bot 0 (seat 0)
- t600 died bot 6 (seat 3) lives left 2
- t600 kill bot 4 (seat 1) → bot 6 (seat 3)
- t665 star bot 0 (seat 0)
- t860 star bot 4 (seat 1)
