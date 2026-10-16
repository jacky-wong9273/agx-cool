# Round 2780 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.391e-04. entropy 0.0075.

Partition: 1 5 4 6 / 0 3 2 7

PPO: 0:-0.012 1:-0.135 2:0.085 3:-0.069 4:0.381 5:-0.691 6:-0.003 7:-0.117

Reward terms, mean per network seat: dense +2.06, taken_out -23.09, place -12.50, idle -4.62, star_denied -0.56, total -38.71, idle windows 9.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 117001225  ended tick 1200

1/boost P3 5 (k1 s0 L1 d2) | 5/shield P1 12 (k2 s0 L3 d0) | 4/shield P4 5 (k1 s0 L1 d2) | 6/shield P2 12 (k0 s3 L3 d0)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 2 | True | 6 | -145.57 |
| 1 | 5 net 5 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 5 | 52.25 |
| 2 | 4 net 4 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 1 | True | 15 | -127.20 |
| 3 | 6 net 6 free | shield | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 2 | True | 2 | 4.50 |

Highlights:
- t112 died bot 1 (seat 0) lives left 2
- t112 kill bot 5 (seat 1) → bot 1 (seat 0)
- t406 died bot 1 (seat 0) lives left 1
- t406 kill bot 4 (seat 2) → bot 1 (seat 0)
- t468 star bot 6 (seat 3)
- t500 star bot 6 (seat 3)
- t518 died bot 4 (seat 2) lives left 2
- t518 kill bot 1 (seat 0) → bot 4 (seat 2)
- t611 star bot 6 (seat 3)
- t789 died bot 4 (seat 2) lives left 1
- t789 kill bot 5 (seat 1) → bot 4 (seat 2)

## Match 2  seed 812747893  ended tick 1200

0/shield P1 12 (k2 s0 L3 d0) | 3/cloak P3 6 (k0 s2 L1 d2) | 2/pierce P4 6 (k0 s0 L3 d0) | 7/shield P2 8 (k0 s1 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 10 | 49.75 |
| 1 | 3 net 3 locked | cloak | P3 | 6 | 0 | 2 | 1 | 2 | 0 | 3 | True | 3 | -66.68 |
| 2 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -72.25 |
| 3 | 7 net 7 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 11 | -4.50 |

Highlights:
- t173 star bot 7 (seat 3)
- t937 star bot 3 (seat 1)
- t951 star bot 3 (seat 1)
- t983 died bot 3 (seat 1) lives left 2
- t983 kill bot 0 (seat 0) → bot 3 (seat 1)
- t1106 died bot 3 (seat 1) lives left 1
- t1106 kill bot 0 (seat 0) → bot 3 (seat 1)
