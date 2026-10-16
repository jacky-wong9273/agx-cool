# Round 6660 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.259e-04. entropy 0.0040.

Partition: 3 5 7 4 / 1 6 0 2

PPO: 0:-0.041 1:-0.039 2:-0.098 3:0.038 4:-0.533 5:-0.093 6:-0.031 7:-0.119

Reward terms, mean per network seat: dense +4.44, taken_out -11.43, place -12.50, idle -5.00, star_denied -1.59, total -26.09, idle windows 10.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 771964089  ended tick 1200

3/cloak P2 13 (k1 s4 L1 d2) | 5/shield P4 4 (k0 s0 L2 d1) | 7/shield P3 6 (k0 s0 L3 d0) | 4/shield P1 34 (k2 s11 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 13 | 1 | 4 | 1 | 2 | 0 | 3 | True | 2 | -39.47 |
| 1 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 13 | -76.52 |
| 2 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -56.25 |
| 3 | 4 net 4 free | shield | P1 | 34 | 2 | 11 | 3 | 0 | 0 | 1 | True | 3 | 74.50 |

Highlights:
- t229 star bot 4 (seat 3)
- t253 star bot 4 (seat 3)
- t287 star bot 3 (seat 0)
- t409 star bot 3 (seat 0)
- t498 star bot 4 (seat 3)
- t500 star bot 4 (seat 3)
- t640 died bot 3 (seat 0) lives left 2
- t640 kill bot 4 (seat 3) → bot 3 (seat 0)
- t653 star bot 4 (seat 3)
- t779 star bot 4 (seat 3)
- t1103 died bot 3 (seat 0) lives left 1
- t1103 kill bot 4 (seat 3) → bot 3 (seat 0)
- t1154 died bot 5 (seat 1) lives left 2
- t1154 kill bot 3 (seat 0) → bot 5 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 590119108  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 6/shield P1 9 (k1 s0 L3 d0) | 0/shield P2 8 (k0 s2 L2 d1) | 2/pierce P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 9 | -55.50 |
| 1 | 6 net 6 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 5 | 49.00 |
| 2 | 0 net 0 locked | shield | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 3 | -42.95 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 21 | -61.50 |

Highlights:
- t365 died bot 0 (seat 2) lives left 2
- t365 kill bot 6 (seat 1) → bot 0 (seat 2)
- t719 star bot 0 (seat 2)
- t987 star bot 0 (seat 2)
