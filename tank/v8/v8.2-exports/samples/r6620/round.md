# Round 6620 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.308e-04. entropy 0.0040.

Partition: 7 0 2 5 / 6 4 1 3

PPO: 0:0.003 1:0.017 2:-0.040 3:-0.081 4:0.286 5:-0.019 6:-0.462 7:-0.112

Reward terms, mean per network seat: dense +6.62, taken_out -15.91, place -12.50, idle -3.25, star_denied -2.53, total -27.57, idle windows 6.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 78833679  ended tick 1200

7/shield P2 6 (k0 s0 L3 d0) | 0/shield P1 30 (k0 s12 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0) | 5/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 14 | -30.50 |
| 1 | 0 net 0 locked | shield | P1 | 30 | 0 | 12 | 3 | 0 | 0 | 3 | True | 6 | 71.00 |
| 2 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 2 | -24.00 |
| 3 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 13 | -89.45 |

Highlights:
- t403 star bot 0 (seat 1)
- t565 star bot 0 (seat 1)
- t636 star bot 0 (seat 1)
- t647 star bot 0 (seat 1)
- t650 star bot 0 (seat 1)
- t752 star bot 0 (seat 1)
- t874 star bot 0 (seat 1)
- t940 star bot 0 (seat 1)
- t977 died bot 5 (seat 3) lives left 2 (own_bomb)
- later star pickups omitted (kept the first 8)

## Match 2  seed 293565803  ended tick 1200

6/shield P1 21 (k1 s6 L3 d0) | 4/shield P4 8 (k0 s2 L2 d1) | 1/boost P3 10 (k0 s4 L1 d2) | 3/cloak P2 16 (k2 s3 L2 d1)

m2 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 21 | 1 | 6 | 3 | 0 | 0 | 2 | True | 3 | 60.75 |
| 1 | 4 net 4 free | shield | P4 | 8 | 0 | 2 | 2 | 1 | 1 | 3 | True | 5 | -73.02 |
| 2 | 1 net 1 locked | boost | P3 | 10 | 0 | 4 | 1 | 2 | 0 | 3 | True | 5 | -92.87 |
| 3 | 3 net 3 locked | cloak | P2 | 16 | 2 | 3 | 2 | 1 | 0 | 1 | True | 4 | -42.46 |

Highlights:
- t151 star bot 1 (seat 2)
- t164 star bot 1 (seat 2)
- t197 died bot 3 (seat 3) lives left 2
- t197 kill bot 6 (seat 0) → bot 3 (seat 3)
- t268 star bot 6 (seat 0)
- t594 star bot 4 (seat 1)
- t613 star bot 4 (seat 1)
- t666 died bot 1 (seat 2) lives left 2
- t666 kill bot 3 (seat 3) → bot 1 (seat 2)
- t670 star bot 3 (seat 3)
- t775 star bot 1 (seat 2)
- t791 star bot 6 (seat 0)
- t968 died bot 1 (seat 2) lives left 1
- t968 kill bot 3 (seat 3) → bot 1 (seat 2)
- t1089 died bot 4 (seat 1) lives left 2 (own_bomb)
- later star pickups omitted (kept the first 8)
