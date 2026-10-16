# Round 1880 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.238e-04. entropy 0.0083.

Partition: 1 7 6 0 / 4 2 5 3

PPO: 0:-0.041 1:-0.088 2:-0.068 3:-0.076 4:-0.045 5:-0.063 6:-0.380 7:-0.040

Reward terms, mean per network seat: dense +3.88, taken_out -16.42, place -12.50, idle -5.44, star_denied -1.41, total -31.89, idle windows 10.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 793653413  ended tick 1200

1/boost P3 9 (k1 s0 L3 d0) | 7/shield P1 12 (k0 s4 L2 d1) | 6/boost P2 11 (k1 s2 L2 d1) | 0/shield P4 7 (k1 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 4 | -41.50 |
| 1 | 7 net 7 free | shield | P1 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 12 | 32.86 |
| 2 | 6 net 6 free | boost | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 2 | True | 8 | -37.69 |
| 3 | 0 net 0 locked | shield | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 12 | -108.91 |

Highlights:
- t426 died bot 0 (seat 3) lives left 2
- t426 kill bot 6 (seat 2) → bot 0 (seat 3)
- t567 died bot 6 (seat 2) lives left 2
- t567 kill bot 0 (seat 3) → bot 6 (seat 2)
- t800 star bot 7 (seat 1)
- t850 star bot 7 (seat 1)
- t902 star bot 7 (seat 1)
- t961 star bot 7 (seat 1)
- t989 died bot 7 (seat 1) lives left 2
- t989 kill bot 1 (seat 0) → bot 7 (seat 1)
- t1053 star bot 6 (seat 2)
- t1165 star bot 6 (seat 2)

## Match 2  seed 201031359  ended tick 1200

4/shield P3 6 (k0 s0 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1) | 5/shield P1 24 (k0 s9 L3 d0) | 3/cloak P2 9 (k1 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -54.75 |
| 1 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 15 | -106.34 |
| 2 | 5 net 5 free | shield | P1 | 24 | 0 | 9 | 3 | 0 | 0 | 1 | True | 5 | 64.50 |
| 3 | 3 net 3 locked | cloak | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 7 | -3.25 |

Highlights:
- t560 star bot 5 (seat 2)
- t653 died bot 2 (seat 1) lives left 2
- t653 kill bot 3 (seat 3) → bot 2 (seat 1)
- t693 star bot 5 (seat 2)
- t704 star bot 5 (seat 2)
- t844 star bot 5 (seat 2)
- t970 star bot 5 (seat 2)
- t1012 star bot 5 (seat 2)
- t1051 star bot 5 (seat 2)
- t1127 star bot 5 (seat 2)
- later star pickups omitted (kept the first 8)
