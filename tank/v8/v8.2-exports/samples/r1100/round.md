# Round 1100 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.734e-04. entropy 0.0090.

Partition: 5 3 7 2 / 4 6 0 1

PPO: 0:-0.029 1:-0.063 2:-0.123 3:-0.052 4:1.256 5:-0.000 6:0.062 7:-0.068

Reward terms, mean per network seat: dense +4.88, taken_out -14.52, place -12.50, idle -6.56, star_denied -1.69, total -30.39, idle windows 13.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 644004048  ended tick 1200

5/shield P1 26 (k0 s11 L2 d1) | 3/cloak P3 9 (k1 s0 L3 d0) | 7/shield P4 8 (k0 s1 L3 d0) | 2/pierce P2 10 (k0 s2 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 26 | 0 | 11 | 2 | 1 | 0 | 0 | False | 2 | 68.46 |
| 1 | 3 net 3 locked | cloak | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 21 | -52.00 |
| 2 | 7 net 7 free | shield | P4 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 21 | -72.75 |
| 3 | 2 net 2 locked | pierce | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 1 | True | 15 | -7.50 |

Highlights:
- t271 star bot 2 (seat 3)
- t324 star bot 2 (seat 3)
- t412 star bot 7 (seat 2)
- t479 star bot 5 (seat 0)
- t559 star bot 5 (seat 0)
- t573 star bot 5 (seat 0)
- t604 star bot 5 (seat 0)
- t705 star bot 5 (seat 0)
- t1197 died bot 5 (seat 0) lives left 2
- t1197 kill bot 3 (seat 1) → bot 5 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 892628329  ended tick 1200

4/shield P4 2 (k0 s0 L1 d2) | 6/shield P2 9 (k1 s1 L2 d1) | 0/shield P3 9 (k1 s0 L3 d0) | 1/boost P1 16 (k2 s3 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 8 | -132.88 |
| 1 | 6 net 6 free | shield | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 4 | -16.96 |
| 2 | 0 net 0 locked | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 22 | -49.00 |
| 3 | 1 net 1 locked | boost | P1 | 16 | 2 | 3 | 2 | 1 | 0 | 2 | True | 12 | 19.49 |

Highlights:
- t286 star bot 6 (seat 1)
- t331 died bot 4 (seat 0) lives left 2
- t331 kill bot 6 (seat 1) → bot 4 (seat 0)
- t674 died bot 1 (seat 3) lives left 2
- t674 kill bot 0 (seat 2) → bot 1 (seat 3)
- t855 star bot 1 (seat 3)
- t863 star bot 1 (seat 3)
- t935 died bot 4 (seat 0) lives left 1
- t935 kill bot 1 (seat 3) → bot 4 (seat 0)
- t937 star bot 1 (seat 3)
- t988 died bot 6 (seat 1) lives left 2
- t988 kill bot 1 (seat 3) → bot 6 (seat 1)
