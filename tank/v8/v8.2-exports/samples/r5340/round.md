# Round 5340 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.021e-04. entropy 0.0052.

Partition: 6 5 2 7 / 3 0 4 1

PPO: 0:-0.065 1:-0.017 2:0.003 3:-0.050 4:0.509 5:0.011 6:-0.098 7:-0.093

Reward terms, mean per network seat: dense +4.12, taken_out -17.26, place -12.50, idle -6.25, star_denied -1.41, total -33.29, idle windows 12.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 944652552  ended tick 1200

6/shield P4 2 (k0 s0 L1 d2) | 5/shield P1 12 (k2 s0 L3 d0) | 2/pierce P2 9 (k1 s0 L3 d0) | 7/shield P3 4 (k0 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 7 | -94.02 |
| 1 | 5 net 5 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 17 | 47.50 |
| 2 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 19 | -7.00 |
| 3 | 7 net 7 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 16 | -69.00 |

Highlights:
- t902 died bot 6 (seat 0) lives left 2
- t902 kill bot 5 (seat 1) → bot 6 (seat 0)
- t961 died bot 7 (seat 3) lives left 2
- t961 kill bot 2 (seat 2) → bot 7 (seat 3)
- t1147 died bot 6 (seat 0) lives left 1
- t1147 kill bot 5 (seat 1) → bot 6 (seat 0)

## Match 2  seed 661804262  ended tick 1200

3/cloak P2 14 (k0 s6 L1 d2) | 0/shield P1 30 (k2 s9 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 14 | 0 | 6 | 1 | 2 | 0 | 1 | True | 1 | -86.31 |
| 1 | 0 net 0 locked | shield | P1 | 30 | 2 | 9 | 3 | 0 | 0 | 1 | True | 3 | 70.00 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 23 | -66.75 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 14 | -60.75 |

Highlights:
- t131 died bot 3 (seat 0) lives left 2
- t131 kill bot 0 (seat 1) → bot 3 (seat 0)
- t316 star bot 0 (seat 1)
- t351 star bot 0 (seat 1)
- t364 died bot 3 (seat 0) lives left 1
- t364 kill bot 0 (seat 1) → bot 3 (seat 0)
- t404 star bot 0 (seat 1)
- t440 star bot 0 (seat 1)
- t451 star bot 0 (seat 1)
- t550 star bot 0 (seat 1)
- t564 star bot 0 (seat 1)
- t651 star bot 3 (seat 0)
- later star pickups omitted (kept the first 8)
