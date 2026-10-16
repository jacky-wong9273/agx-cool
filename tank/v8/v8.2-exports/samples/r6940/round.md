# Round 6940 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.924e-04. entropy 0.0038.

Partition: 2 4 5 0 / 3 7 1 6

PPO: 0:0.015 1:-0.020 2:0.056 3:-0.051 4:-0.069 5:0.116 6:-0.601 7:-0.079

Reward terms, mean per network seat: dense +7.06, taken_out -23.24, place -12.50, idle -3.56, star_denied -2.44, total -34.67, idle windows 7.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 7878719  ended tick 1200

2/pierce P4 4 (k0 s0 L2 d1) | 4/shield P2 13 (k1 s2 L3 d0) | 5/shield P3 10 (k0 s3 L2 d1) | 0/shield P1 17 (k1 s5 L2 d1)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 9 | -85.71 |
| 1 | 4 net 4 free | shield | P2 | 13 | 1 | 2 | 3 | 0 | 0 | 2 | True | 9 | 0.00 |
| 2 | 5 net 5 free | shield | P3 | 10 | 0 | 3 | 2 | 1 | 0 | 2 | True | 4 | -67.94 |
| 3 | 0 net 0 locked | shield | P1 | 17 | 1 | 5 | 2 | 1 | 1 | 1 | True | 2 | 17.93 |

Highlights:
- t314 star bot 0 (seat 3)
- t321 star bot 5 (seat 2)
- t355 star bot 5 (seat 2)
- t400 star bot 5 (seat 2)
- t472 star bot 0 (seat 3)
- t483 died bot 0 (seat 3) lives left 2 (own_bomb)
- t706 star bot 0 (seat 3)
- t799 died bot 5 (seat 2) lives left 2
- t799 kill bot 0 (seat 3) → bot 5 (seat 2)
- t831 star bot 0 (seat 3)
- t969 star bot 4 (seat 1)
- t988 died bot 2 (seat 0) lives left 2
- t988 kill bot 4 (seat 1) → bot 2 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 177252485  ended tick 1200

3/cloak P4 4 (k0 s0 L2 d1) | 7/shield P2 16 (k0 s7 L1 d2) | 1/boost P3 12 (k2 s1 L2 d1) | 6/shield P1 28 (k2 s8 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 15 | -99.14 |
| 1 | 7 net 7 free | shield | P2 | 16 | 0 | 7 | 1 | 2 | 0 | 3 | True | 3 | -26.44 |
| 2 | 1 net 1 locked | boost | P3 | 12 | 2 | 1 | 2 | 1 | 0 | 2 | True | 11 | -83.57 |
| 3 | 6 net 6 free | shield | P1 | 28 | 2 | 8 | 3 | 0 | 0 | 2 | True | 4 | 67.50 |

Highlights:
- t284 star bot 7 (seat 1)
- t339 star bot 7 (seat 1)
- t365 star bot 6 (seat 3)
- t398 star bot 7 (seat 1)
- t483 died bot 1 (seat 2) lives left 2
- t483 kill bot 6 (seat 3) → bot 1 (seat 2)
- t489 star bot 6 (seat 3)
- t506 star bot 7 (seat 1)
- t535 star bot 6 (seat 3)
- t558 star bot 6 (seat 3)
- t839 died bot 3 (seat 0) lives left 2
- t839 kill bot 6 (seat 3) → bot 3 (seat 0)
- t850 died bot 7 (seat 1) lives left 2
- t850 kill bot 1 (seat 2) → bot 7 (seat 1)
- t1109 died bot 7 (seat 1) lives left 1
- t1109 kill bot 1 (seat 2) → bot 7 (seat 1)
- later star pickups omitted (kept the first 8)
