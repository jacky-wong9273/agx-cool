# Round 6400 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.584e-04. entropy 0.0042.

Partition: 2 3 4 6 / 7 0 1 5

PPO: 0:0.175 1:-0.035 2:-0.023 3:0.021 4:-0.077 5:0.959 6:0.902 7:0.105

Reward terms, mean per network seat: dense +3.56, taken_out -15.31, place -12.50, idle -3.62, star_denied -1.03, total -28.91, idle windows 7.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 118404917  ended tick 1200

2/pierce P2 6 (k0 s0 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1) | 4/shield P1 13 (k3 s0 L2 d1) | 6/shield P3 5 (k1 s0 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 5 | -3.50 |
| 1 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 5 | -68.18 |
| 2 | 4 net 4 free | shield | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 3 | True | 6 | 43.70 |
| 3 | 6 net 6 free | shield | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 2 | True | 12 | -102.15 |

Highlights:
- t608 died bot 6 (seat 3) lives left 2
- t608 kill bot 4 (seat 2) → bot 6 (seat 3)
- t955 died bot 6 (seat 3) lives left 1
- t955 kill bot 4 (seat 2) → bot 6 (seat 3)
- t1076 died bot 4 (seat 2) lives left 2
- t1076 kill bot 6 (seat 3) → bot 4 (seat 2)
- t1155 died bot 3 (seat 1) lives left 2
- t1155 kill bot 4 (seat 2) → bot 3 (seat 1)

## Match 2  seed 808770341  ended tick 1200

7/shield P3 10 (k0 s2 L3 d0) | 0/shield P1 16 (k0 s5 L3 d0) | 1/boost P2 14 (k2 s1 L3 d0) | 5/shield P4 8 (k0 s3 L1 d2)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 11 | -44.25 |
| 1 | 0 net 0 locked | shield | P1 | 16 | 0 | 5 | 3 | 0 | 0 | 3 | True | 4 | 56.50 |
| 2 | 1 net 1 locked | boost | P2 | 14 | 2 | 1 | 3 | 0 | 0 | 2 | True | 8 | 1.00 |
| 3 | 5 net 5 free | shield | P4 | 8 | 0 | 3 | 1 | 2 | 0 | 3 | True | 7 | -114.38 |

Highlights:
- t100 star bot 1 (seat 2)
- t101 star bot 7 (seat 0)
- t206 star bot 7 (seat 0)
- t289 star bot 5 (seat 3)
- t415 died bot 5 (seat 3) lives left 2
- t415 kill bot 1 (seat 2) → bot 5 (seat 3)
- t540 star bot 0 (seat 1)
- t553 star bot 0 (seat 1)
- t604 star bot 0 (seat 1)
- t1090 died bot 5 (seat 3) lives left 1
- t1090 kill bot 1 (seat 2) → bot 5 (seat 3)
- t1139 star bot 0 (seat 1)
- later star pickups omitted (kept the first 8)
