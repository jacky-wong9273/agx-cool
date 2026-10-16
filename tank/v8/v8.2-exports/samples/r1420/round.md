# Round 1420 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.560e-04. entropy 0.0087.

Partition: 4 1 5 6 / 2 0 7 3

PPO: 0:-0.036 1:-0.007 2:-0.073 3:-0.070 4:-0.637 5:-0.064 6:-0.053 7:-0.021

Reward terms, mean per network seat: dense +1.69, taken_out -19.92, place -12.50, idle -5.12, star_denied -0.47, total -36.33, idle windows 10.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 159997728  ended tick 1200

4/shield P3 4 (k0 s0 L2 d1) | 1/boost P2 7 (k1 s0 L2 d1) | 5/shield P4 4 (k0 s0 L2 d1) | 6/shield P1 12 (k2 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 11 | -97.39 |
| 1 | 1 net 1 locked | boost | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 3 | -30.69 |
| 2 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 9 | -94.96 |
| 3 | 6 net 6 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 19 | 46.50 |

Highlights:
- t514 died bot 4 (seat 0) lives left 2
- t514 kill bot 6 (seat 3) → bot 4 (seat 0)
- t528 died bot 5 (seat 2) lives left 2
- t528 kill bot 1 (seat 1) → bot 5 (seat 2)
- t757 died bot 1 (seat 1) lives left 2
- t757 kill bot 6 (seat 3) → bot 1 (seat 1)

## Match 2  seed 99203979  ended tick 1200

2/pierce P2 10 (k0 s3 L2 d1) | 0/shield P3 9 (k1 s0 L3 d0) | 7/shield P1 13 (k1 s2 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 5 | -40.77 |
| 1 | 0 net 0 locked | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 14 | -45.75 |
| 2 | 7 net 7 free | shield | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 1 | True | 5 | 52.25 |
| 3 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 16 | -79.79 |

Highlights:
- t279 star bot 2 (seat 0)
- t304 star bot 2 (seat 0)
- t345 star bot 7 (seat 2)
- t380 star bot 2 (seat 0)
- t431 died bot 2 (seat 0) lives left 2
- t431 kill bot 7 (seat 2) → bot 2 (seat 0)
- t500 star bot 7 (seat 2)
- t1098 died bot 3 (seat 3) lives left 2
- t1098 kill bot 0 (seat 1) → bot 3 (seat 3)
