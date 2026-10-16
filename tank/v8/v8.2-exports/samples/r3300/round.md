# Round 3300 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.792e-04. entropy 0.0070.

Partition: 2 6 3 1 / 5 0 7 4

PPO: 0:-0.069 1:0.204 2:-0.033 3:-0.086 4:0.299 5:0.067 6:-0.110 7:-0.057

Reward terms, mean per network seat: dense +4.81, taken_out -29.80, place -12.50, idle -5.06, star_denied -1.19, total -43.74, idle windows 10.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 165848187  ended tick 1200

2/pierce P2 15 (k3 s0 L3 d0) | 6/shield P1 21 (k1 s6 L3 d0) | 3/cloak P3 8 (k0 s2 L2 d1) | 1/boost P4 0 (k0 s0 L0 d3)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 15 | 3 | 0 | 3 | 0 | 0 | 1 | True | 20 | -4.00 |
| 1 | 6 net 6 free | shield | P1 | 21 | 1 | 6 | 3 | 0 | 0 | 3 | True | 3 | 63.00 |
| 2 | 3 net 3 locked | cloak | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 4 | -73.13 |
| 3 | 1 net 1 locked | boost | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 4 | -202.01 |

Highlights:
- t185 died bot 1 (seat 3) lives left 2
- t185 kill bot 2 (seat 0) → bot 1 (seat 3)
- t238 star bot 3 (seat 2)
- t263 star bot 6 (seat 1)
- t290 died bot 1 (seat 3) lives left 1
- t290 kill bot 2 (seat 0) → bot 1 (seat 3)
- t297 star bot 6 (seat 1)
- t387 star bot 6 (seat 1)
- t415 died bot 1 (seat 3) lives left 0
- t415 kill bot 2 (seat 0) → bot 1 (seat 3)
- t639 star bot 6 (seat 1)
- t705 star bot 3 (seat 2)
- t725 died bot 3 (seat 2) lives left 2
- t725 kill bot 6 (seat 1) → bot 3 (seat 2)
- t753 star bot 6 (seat 1)
- t800 star bot 6 (seat 1)

## Match 2  seed 873251582  ended tick 1200

5/shield P2 15 (k3 s0 L3 d0) | 0/shield P1 16 (k0 s6 L2 d1) | 7/shield P4 4 (k0 s0 L2 d1) | 4/shield P3 5 (k1 s0 L1 d2)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 15 | 3 | 0 | 3 | 0 | 0 | 3 | True | 16 | -0.50 |
| 1 | 0 net 0 locked | shield | P1 | 16 | 0 | 6 | 2 | 1 | 0 | 3 | True | 2 | 41.22 |
| 2 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 16 | -84.02 |
| 3 | 4 net 4 free | shield | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 0 | False | 16 | -90.48 |

Highlights:
- t224 star bot 0 (seat 1)
- t250 star bot 0 (seat 1)
- t493 died bot 4 (seat 3) lives left 2
- t493 kill bot 5 (seat 0) → bot 4 (seat 3)
- t704 star bot 0 (seat 1)
- t888 star bot 0 (seat 1)
- t911 star bot 0 (seat 1)
- t961 star bot 0 (seat 1)
- t972 died bot 0 (seat 1) lives left 2
- t972 kill bot 5 (seat 0) → bot 0 (seat 1)
- t1047 died bot 7 (seat 2) lives left 2
- t1047 kill bot 4 (seat 3) → bot 7 (seat 2)
- t1190 died bot 4 (seat 3) lives left 1
- t1190 kill bot 5 (seat 0) → bot 4 (seat 3)
