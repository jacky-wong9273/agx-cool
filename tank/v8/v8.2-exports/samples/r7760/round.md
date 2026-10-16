# Round 7760 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.069e-04. entropy 0.0030.

Partition: 3 6 2 7 / 4 5 0 1

PPO: 0:0.058 1:-0.102 2:0.007 3:-0.154 4:0.099 5:-0.366 6:0.336 7:-0.376

Reward terms, mean per network seat: dense +3.75, taken_out -33.46, place -12.50, idle -2.56, star_denied -0.84, total -45.62, idle windows 5.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 629477816  ended tick 1200

3/cloak P2 6 (k0 s0 L3 d0) | 6/shield P4 2 (k0 s0 L1 d2) | 2/pierce P3 6 (k0 s0 L3 d0) | 7/shield P1 14 (k2 s1 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 2 | -21.75 |
| 1 | 6 net 6 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 2 | -99.57 |
| 2 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 15 | -27.75 |
| 3 | 7 net 7 free | shield | P1 | 14 | 2 | 1 | 3 | 0 | 0 | 1 | True | 4 | 54.50 |

Highlights:
- t343 star bot 7 (seat 3)
- t844 died bot 6 (seat 1) lives left 2
- t844 kill bot 7 (seat 3) → bot 6 (seat 1)
- t1093 died bot 6 (seat 1) lives left 1
- t1093 kill bot 7 (seat 3) → bot 6 (seat 1)

## Match 2  seed 427930607  ended tick 1200

4/shield P3 6 (k2 s0 L0 d3) | 5/shield P1 20 (k2 s5 L2 d1) | 0/shield P2 19 (k3 s3 L2 d1) | 1/boost P4 4 (k0 s1 L1 d2)

m2 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 6 | 2 | 0 | 0 | 3 | 0 | 0 | False | 2 | -151.79 |
| 1 | 5 net 5 free | shield | P1 | 20 | 2 | 5 | 2 | 1 | 0 | 1 | True | 1 | 32.79 |
| 2 | 0 net 0 locked | shield | P2 | 19 | 3 | 3 | 2 | 1 | 0 | 2 | True | 2 | -29.53 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 1 | 1 | 2 | 0 | 3 | True | 13 | -121.87 |

Highlights:
- t54 star bot 1 (seat 3)
- t196 died bot 4 (seat 0) lives left 2
- t196 kill bot 5 (seat 1) → bot 4 (seat 0)
- t493 died bot 0 (seat 2) lives left 2
- t493 kill bot 4 (seat 0) → bot 0 (seat 2)
- t523 star bot 5 (seat 1)
- t540 died bot 4 (seat 0) lives left 1
- t540 kill bot 5 (seat 1) → bot 4 (seat 0)
- t548 died bot 1 (seat 3) lives left 2
- t548 kill bot 0 (seat 2) → bot 1 (seat 3)
- t648 star bot 5 (seat 1)
- t650 star bot 5 (seat 1)
- t700 star bot 0 (seat 2)
- t756 star bot 0 (seat 2)
- t778 died bot 5 (seat 1) lives left 2
- t778 kill bot 4 (seat 0) → bot 5 (seat 1)
- t856 died bot 4 (seat 0) lives left 0
- t856 kill bot 0 (seat 2) → bot 4 (seat 0)
- t901 star bot 0 (seat 2)
- t965 star bot 5 (seat 1)
- t1033 died bot 1 (seat 3) lives left 1
- t1033 kill bot 0 (seat 2) → bot 1 (seat 3)
- later star pickups omitted (kept the first 8)
