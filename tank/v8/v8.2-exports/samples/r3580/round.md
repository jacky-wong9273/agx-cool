# Round 3580 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.442e-04. entropy 0.0068.

Partition: 3 2 4 7 / 5 6 1 0

PPO: 0:0.024 1:-0.166 2:0.035 3:-0.062 4:-0.015 5:0.020 6:0.167 7:0.041

Reward terms, mean per network seat: dense +4.31, taken_out -22.49, place -12.50, idle -3.38, star_denied -1.41, total -35.46, idle windows 6.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 607981336  ended tick 1200

3/cloak P1 10 (k0 s3 L2 d1) | 2/pierce P4 7 (k1 s0 L2 d1) | 4/shield P2 9 (k1 s1 L2 d1) | 7/shield P3 9 (k1 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 5 | 35.50 |
| 1 | 2 net 2 locked | pierce | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 8 | -96.69 |
| 2 | 4 net 4 free | shield | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 2 | True | 6 | -38.03 |
| 3 | 7 net 7 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 10 | -44.00 |

Highlights:
- t102 star bot 4 (seat 2)
- t235 star bot 3 (seat 0)
- t308 star bot 3 (seat 0)
- t579 died bot 4 (seat 2) lives left 2
- t579 kill bot 2 (seat 1) → bot 4 (seat 2)
- t712 died bot 2 (seat 1) lives left 2
- t712 kill bot 4 (seat 2) → bot 2 (seat 1)
- t1002 died bot 3 (seat 0) lives left 2
- t1002 kill bot 7 (seat 3) → bot 3 (seat 0)
- t1190 star bot 3 (seat 0)

## Match 2  seed 554268276  ended tick 1200

5/shield P3 7 (k1 s0 L2 d1) | 6/shield P2 12 (k0 s4 L2 d1) | 1/boost P4 7 (k1 s0 L2 d1) | 0/shield P1 23 (k1 s7 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 4 | -83.35 |
| 1 | 6 net 6 free | shield | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 7 | -25.62 |
| 2 | 1 net 1 locked | boost | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 13 | -96.00 |
| 3 | 0 net 0 locked | shield | P1 | 23 | 1 | 7 | 3 | 0 | 0 | 1 | True | 1 | 64.50 |

Highlights:
- t521 star bot 0 (seat 3)
- t532 star bot 0 (seat 3)
- t580 died bot 1 (seat 2) lives left 2
- t580 kill bot 5 (seat 0) → bot 1 (seat 2)
- t603 star bot 0 (seat 3)
- t647 star bot 6 (seat 1)
- t687 star bot 6 (seat 1)
- t759 died bot 5 (seat 0) lives left 2
- t759 kill bot 1 (seat 2) → bot 5 (seat 0)
- t773 star bot 6 (seat 1)
- t825 died bot 6 (seat 1) lives left 2
- t825 kill bot 0 (seat 3) → bot 6 (seat 1)
- t883 star bot 0 (seat 3)
- t905 star bot 0 (seat 3)
- later star pickups omitted (kept the first 8)
