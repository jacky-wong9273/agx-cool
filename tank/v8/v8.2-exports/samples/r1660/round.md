# Round 1660 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.402e-04. entropy 0.0085.

Partition: 1 5 7 3 / 6 0 4 2

PPO: 0:-0.060 1:-0.053 2:-0.059 3:-0.050 4:-0.866 5:1.075 6:0.018 7:-0.067

Reward terms, mean per network seat: dense +6.38, taken_out -27.49, place -12.50, idle -3.31, star_denied -2.06, total -38.99, idle windows 6.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 564661286  ended tick 1200

1/boost P1 25 (k1 s9 L2 d1) | 5/shield P4 6 (k0 s1 L2 d1) | 7/shield P3 8 (k0 s1 L3 d0) | 3/cloak P2 14 (k2 s2 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 25 | 1 | 9 | 2 | 1 | 0 | 3 | True | 2 | 50.56 |
| 1 | 5 net 5 free | shield | P4 | 6 | 0 | 1 | 2 | 1 | 0 | 2 | True | 4 | -108.40 |
| 2 | 7 net 7 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 14 | -48.50 |
| 3 | 3 net 3 locked | cloak | P2 | 14 | 2 | 2 | 2 | 1 | 0 | 3 | True | 7 | -38.79 |

Highlights:
- t196 star bot 7 (seat 2)
- t336 star bot 1 (seat 0)
- t367 died bot 5 (seat 1) lives left 2
- t367 kill bot 3 (seat 3) → bot 5 (seat 1)
- t369 star bot 1 (seat 0)
- t458 died bot 3 (seat 3) lives left 2
- t458 kill bot 1 (seat 0) → bot 3 (seat 3)
- t549 star bot 3 (seat 3)
- t550 star bot 3 (seat 3)
- t632 star bot 1 (seat 0)
- t642 star bot 1 (seat 0)
- t655 star bot 1 (seat 0)
- t992 died bot 1 (seat 0) lives left 2
- t992 kill bot 3 (seat 3) → bot 1 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 538720742  ended tick 1200

6/shield P4 7 (k1 s0 L2 d1) | 0/shield P2 14 (k0 s6 L1 d2) | 4/shield P1 15 (k1 s3 L3 d0) | 2/pierce P3 10 (k2 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 5 | -85.75 |
| 1 | 0 net 0 locked | shield | P2 | 14 | 0 | 6 | 1 | 2 | 0 | 2 | True | 4 | -65.77 |
| 2 | 4 net 4 free | shield | P1 | 15 | 1 | 3 | 3 | 0 | 0 | 2 | True | 7 | 53.50 |
| 3 | 2 net 2 locked | pierce | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 10 | -68.75 |

Highlights:
- t211 star bot 0 (seat 1)
- t302 star bot 0 (seat 1)
- t340 died bot 0 (seat 1) lives left 2
- t340 kill bot 2 (seat 3) → bot 0 (seat 1)
- t535 star bot 4 (seat 2)
- t556 star bot 4 (seat 2)
- t600 star bot 4 (seat 2)
- t813 died bot 0 (seat 1) lives left 1
- t813 kill bot 2 (seat 3) → bot 0 (seat 1)
- t851 died bot 2 (seat 3) lives left 2
- t851 kill bot 6 (seat 0) → bot 2 (seat 3)
- t921 died bot 6 (seat 0) lives left 2
- t921 kill bot 4 (seat 2) → bot 6 (seat 0)
- t989 star bot 0 (seat 1)
- t1000 star bot 0 (seat 1)
- t1070 star bot 0 (seat 1)
- later star pickups omitted (kept the first 8)
