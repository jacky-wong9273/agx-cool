# Round 9120 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.171e-04. entropy 0.0018.

Partition: 2 4 3 6 / 5 1 0 7

PPO: 0:-0.032 1:-0.048 2:-0.078 3:0.062 4:-0.007 5:-0.191 6:0.683 7:0.056

Reward terms, mean per network seat: dense +4.25, taken_out -25.96, place -12.50, idle -2.94, star_denied -1.50, total -38.64, idle windows 5.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 281119494  ended tick 1200

2/pierce P3 10 (k2 s0 L2 d1) | 4/shield P4 6 (k0 s0 L3 d0) | 3/cloak P1 12 (k0 s4 L2 d1) | 6/shield P2 11 (k1 s2 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 1 | True | 14 | -94.08 |
| 1 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 9 | -67.00 |
| 2 | 3 net 3 locked | cloak | P1 | 12 | 0 | 4 | 2 | 1 | 0 | 2 | True | 11 | 43.63 |
| 3 | 6 net 6 free | shield | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 1 | True | 0 | -44.78 |

Highlights:
- t67 died bot 2 (seat 0) lives left 2
- t67 kill bot 6 (seat 3) → bot 2 (seat 0)
- t119 died bot 6 (seat 3) lives left 2
- t119 kill bot 2 (seat 0) → bot 6 (seat 3)
- t248 star bot 6 (seat 3)
- t290 star bot 6 (seat 3)
- t640 star bot 3 (seat 2)
- t826 star bot 3 (seat 2)
- t870 star bot 3 (seat 2)
- t1004 star bot 3 (seat 2)
- t1130 died bot 3 (seat 2) lives left 2
- t1130 kill bot 2 (seat 0) → bot 3 (seat 2)

## Match 2  seed 186632664  ended tick 1200

5/shield P4 6 (k0 s0 L3 d0) | 1/boost P2 10 (k2 s0 L2 d1) | 0/shield P1 24 (k0 s10 L2 d1) | 7/shield P3 7 (k1 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 1 | -64.00 |
| 1 | 1 net 1 locked | boost | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 1 | True | 10 | -44.70 |
| 2 | 0 net 0 locked | shield | P1 | 24 | 0 | 10 | 2 | 1 | 0 | 2 | True | 1 | 44.92 |
| 3 | 7 net 7 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 1 | -83.15 |

Highlights:
- t155 star bot 0 (seat 2)
- t211 star bot 0 (seat 2)
- t454 died bot 7 (seat 3) lives left 2
- t454 kill bot 1 (seat 1) → bot 7 (seat 3)
- t487 died bot 1 (seat 1) lives left 2
- t487 kill bot 7 (seat 3) → bot 1 (seat 1)
- t583 star bot 0 (seat 2)
- t658 star bot 0 (seat 2)
- t715 star bot 0 (seat 2)
- t794 star bot 0 (seat 2)
- t802 star bot 0 (seat 2)
- t903 died bot 0 (seat 2) lives left 2
- t903 kill bot 1 (seat 1) → bot 0 (seat 2)
- t987 star bot 0 (seat 2)
- later star pickups omitted (kept the first 8)
