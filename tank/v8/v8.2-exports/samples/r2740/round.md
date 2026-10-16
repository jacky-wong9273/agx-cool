# Round 2740 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.434e-04. entropy 0.0075.

Partition: 0 6 5 3 / 7 2 1 4

PPO: 0:-0.019 1:-0.031 2:-0.093 3:0.052 4:0.684 5:-0.084 6:-0.153 7:0.055

Reward terms, mean per network seat: dense +3.44, taken_out -15.01, place -12.50, idle -3.50, star_denied -1.03, total -28.61, idle windows 7.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 389712832  ended tick 1200

0/shield P3 7 (k1 s0 L2 d1) | 6/shield P2 12 (k0 s3 L3 d0) | 5/boost P1 12 (k2 s0 L3 d0) | 3/cloak P4 2 (k0 s0 L1 d2)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 7 | -54.78 |
| 1 | 6 net 6 free | shield | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 2 | True | 3 | 4.00 |
| 2 | 5 net 5 free | boost | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 5 | 52.75 |
| 3 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 7 | -106.76 |

Highlights:
- t204 star bot 6 (seat 1)
- t865 died bot 3 (seat 3) lives left 2
- t865 kill bot 5 (seat 2) → bot 3 (seat 3)
- t1023 died bot 3 (seat 3) lives left 1
- t1023 kill bot 0 (seat 0) → bot 3 (seat 3)
- t1060 died bot 0 (seat 0) lives left 2
- t1060 kill bot 5 (seat 2) → bot 0 (seat 0)
- t1197 star bot 6 (seat 1)
- t1200 star bot 6 (seat 1)

## Match 2  seed 733835775  ended tick 1200

7/shield P1 23 (k1 s8 L2 d1) | 2/pierce P2 9 (k1 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 4/shield P3 7 (k1 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 23 | 1 | 8 | 2 | 1 | 0 | 3 | True | 1 | 54.36 |
| 1 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 0 | 0.00 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 14 | -89.45 |
| 3 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 19 | -88.96 |

Highlights:
- t375 star bot 7 (seat 0)
- t419 star bot 7 (seat 0)
- t506 star bot 7 (seat 0)
- t551 star bot 7 (seat 0)
- t559 died bot 4 (seat 3) lives left 2
- t559 kill bot 2 (seat 1) → bot 4 (seat 3)
- t613 star bot 7 (seat 0)
- t650 star bot 7 (seat 0)
- t939 star bot 7 (seat 0)
- t977 died bot 1 (seat 2) lives left 2
- t977 kill bot 7 (seat 0) → bot 1 (seat 2)
- t1032 star bot 7 (seat 0)
- t1052 died bot 7 (seat 0) lives left 2
- t1052 kill bot 4 (seat 3) → bot 7 (seat 0)
