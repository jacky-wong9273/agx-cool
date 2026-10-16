# Round 1120 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.725e-04. entropy 0.0090.

Partition: 3 1 2 4 / 5 7 0 6

PPO: 0:0.009 1:-0.016 2:-0.024 3:-0.124 4:-0.354 5:0.427 6:0.005 7:-0.070

Reward terms, mean per network seat: dense +1.88, taken_out -20.75, place -12.50, idle -4.19, star_denied -0.66, total -36.22, idle windows 8.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 632371140  ended tick 1200

3/cloak P4 4 (k0 s0 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0) | 2/pierce P2 10 (k0 s2 L3 d0) | 4/shield P1 13 (k1 s2 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 4 | -113.00 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 15 | -49.50 |
| 2 | 2 net 2 locked | pierce | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 9 | -1.50 |
| 3 | 4 net 4 free | shield | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 2 | True | 0 | 56.00 |

Highlights:
- t218 star bot 2 (seat 2)
- t222 died bot 3 (seat 0) lives left 2
- t222 kill bot 4 (seat 3) → bot 3 (seat 0)
- t273 star bot 2 (seat 2)
- t326 star bot 4 (seat 3)
- t1013 star bot 4 (seat 3)

## Match 2  seed 764355381  ended tick 1200

5/shield P2 9 (k1 s1 L2 d1) | 7/shield P1 12 (k2 s1 L2 d1) | 0/shield P3 6 (k0 s1 L2 d1) | 6/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 1 | -34.96 |
| 1 | 7 net 7 free | shield | P1 | 12 | 2 | 1 | 2 | 1 | 0 | 2 | True | 9 | 6.12 |
| 2 | 0 net 0 locked | shield | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 2 | True | 10 | -82.65 |
| 3 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 19 | -70.25 |

Highlights:
- t250 star bot 5 (seat 0)
- t302 died bot 7 (seat 1) lives left 2
- t302 kill bot 5 (seat 0) → bot 7 (seat 1)
- t367 star bot 0 (seat 2)
- t528 star bot 7 (seat 1)
- t574 died bot 5 (seat 0) lives left 2
- t574 kill bot 7 (seat 1) → bot 5 (seat 0)
- t583 died bot 0 (seat 2) lives left 2
- t583 kill bot 7 (seat 1) → bot 0 (seat 2)
