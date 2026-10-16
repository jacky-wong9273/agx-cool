# Round 740 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.879e-04. entropy 0.0093.

Partition: 5 0 6 2 / 3 4 7 1

PPO: 0:-0.001 1:-0.068 2:-0.063 3:-0.002 4:-0.739 5:-0.065 6:-0.027 7:-0.207

Reward terms, mean per network seat: dense +3.69, taken_out -27.88, place -12.50, idle -3.94, star_denied -0.94, total -41.57, idle windows 7.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 565552272  ended tick 1200

5/shield P1 16 (k2 s3 L2 d1) | 0/shield P2 10 (k2 s0 L2 d1) | 6/shield P4 6 (k0 s0 L3 d0) | 2/pierce P3 10 (k0 s4 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 16 | 2 | 3 | 2 | 1 | 0 | 2 | True | 5 | 26.59 |
| 1 | 0 net 0 locked | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 12 | -31.44 |
| 2 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 13 | -68.25 |
| 3 | 2 net 2 locked | pierce | P3 | 10 | 0 | 4 | 1 | 2 | 0 | 0 | False | 5 | -74.76 |

Highlights:
- t252 star bot 2 (seat 3)
- t587 star bot 5 (seat 0)
- t657 died bot 2 (seat 3) lives left 2
- t657 kill bot 5 (seat 0) → bot 2 (seat 3)
- t763 died bot 5 (seat 0) lives left 2
- t763 kill bot 0 (seat 1) → bot 5 (seat 0)
- t799 died bot 0 (seat 1) lives left 2
- t799 kill bot 5 (seat 0) → bot 0 (seat 1)
- t832 star bot 2 (seat 3)
- t850 star bot 2 (seat 3)
- t911 star bot 2 (seat 3)
- t956 star bot 5 (seat 0)
- t978 star bot 5 (seat 0)
- t1178 died bot 2 (seat 3) lives left 1
- t1178 kill bot 0 (seat 1) → bot 2 (seat 3)

## Match 2  seed 500651868  ended tick 1200

3/cloak P2 10 (k2 s0 L2 d1) | 4/shield P3 7 (k1 s0 L2 d1) | 7/shield P4 5 (k1 s0 L1 d2) | 1/boost P1 11 (k1 s3 L1 d2)

m2 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 1 | True | 15 | -36.51 |
| 1 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 0 | False | 4 | -41.25 |
| 2 | 7 net 7 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 1 | 1 | True | 5 | -112.54 |
| 3 | 1 net 1 locked | boost | P1 | 11 | 1 | 3 | 1 | 2 | 0 | 3 | True | 4 | 5.63 |

Highlights:
- t282 star bot 1 (seat 3)
- t396 star bot 1 (seat 3)
- t400 star bot 1 (seat 3)
- t554 died bot 1 (seat 3) lives left 2
- t554 kill bot 3 (seat 0) → bot 1 (seat 3)
- t604 died bot 7 (seat 2) lives left 2
- t604 kill bot 3 (seat 0) → bot 7 (seat 2)
- t722 died bot 3 (seat 0) lives left 2
- t722 kill bot 1 (seat 3) → bot 3 (seat 0)
- t1062 died bot 7 (seat 2) lives left 1 (own_bomb)
- t1083 died bot 1 (seat 3) lives left 1
- t1083 kill bot 4 (seat 1) → bot 1 (seat 3)
- t1200 died bot 4 (seat 1) lives left 2
- t1200 kill bot 7 (seat 2) → bot 4 (seat 1)
