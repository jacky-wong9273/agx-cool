# Round 9380 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.085e-04. entropy 0.0016.

Partition: 3 6 2 7 / 5 4 1 0

PPO: 0:-0.034 1:-0.054 2:-0.109 3:0.105 4:-0.095 5:-0.204 6:0.346 7:0.002

Reward terms, mean per network seat: dense +8.56, taken_out -45.12, place -12.50, idle -4.19, star_denied -2.41, total -55.65, idle windows 8.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 263832403  ended tick 1200

3/cloak P4 7 (k1 s2 L0 d3) | 6/shield P1 24 (k2 s7 L2 d1) | 2/pierce P3 10 (k2 s0 L2 d1) | 7/shield P2 16 (k2 s4 L1 d2)

m1 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 7 | 1 | 2 | 0 | 3 | 0 | 0 | False | 1 | -183.69 |
| 1 | 6 net 6 free | shield | P1 | 24 | 2 | 7 | 2 | 1 | 0 | 1 | True | 2 | 18.13 |
| 2 | 2 net 2 locked | pierce | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 1 | True | 17 | -93.02 |
| 3 | 7 net 7 free | shield | P2 | 16 | 2 | 4 | 1 | 2 | 0 | 2 | True | 4 | -46.41 |

Highlights:
- t113 star bot 7 (seat 3)
- t173 star bot 7 (seat 3)
- t202 died bot 6 (seat 1) lives left 2
- t202 kill bot 3 (seat 0) → bot 6 (seat 1)
- t254 star bot 7 (seat 3)
- t262 died bot 3 (seat 0) lives left 2
- t262 kill bot 6 (seat 1) → bot 3 (seat 0)
- t307 died bot 2 (seat 2) lives left 2
- t307 kill bot 7 (seat 3) → bot 2 (seat 2)
- t320 star bot 7 (seat 3)
- t361 star bot 3 (seat 0)
- t373 died bot 3 (seat 0) lives left 1
- t373 kill bot 7 (seat 3) → bot 3 (seat 0)
- t452 died bot 7 (seat 3) lives left 2
- t452 kill bot 2 (seat 2) → bot 7 (seat 3)
- t459 star bot 3 (seat 0)
- t623 died bot 3 (seat 0) lives left 0
- t623 kill bot 6 (seat 1) → bot 3 (seat 0)
- t662 star bot 6 (seat 1)
- t905 star bot 6 (seat 1)
- t1074 died bot 7 (seat 3) lives left 1
- t1074 kill bot 2 (seat 2) → bot 7 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 142036477  ended tick 1200

5/shield P2 18 (k2 s4 L2 d1) | 4/shield P3 9 (k1 s0 L3 d0) | 1/boost P4 7 (k1 s0 L2 d1) | 0/shield P1 24 (k0 s11 L1 d2)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 18 | 2 | 4 | 2 | 1 | 0 | 2 | True | 5 | -13.71 |
| 1 | 4 net 4 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 18 | -49.75 |
| 2 | 1 net 1 locked | boost | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 18 | -94.33 |
| 3 | 0 net 0 locked | shield | P1 | 24 | 0 | 11 | 1 | 2 | 0 | 3 | True | 2 | 17.55 |

Highlights:
- t364 star bot 5 (seat 0)
- t398 star bot 0 (seat 3)
- t400 star bot 0 (seat 3)
- t420 died bot 0 (seat 3) lives left 2
- t420 kill bot 5 (seat 0) → bot 0 (seat 3)
- t517 star bot 0 (seat 3)
- t529 star bot 5 (seat 0)
- t575 star bot 0 (seat 3)
- t691 star bot 0 (seat 3)
- t748 star bot 0 (seat 3)
- t903 died bot 1 (seat 2) lives left 2
- t903 kill bot 5 (seat 0) → bot 1 (seat 2)
- t938 died bot 5 (seat 0) lives left 2
- t938 kill bot 4 (seat 1) → bot 5 (seat 0)
- t1118 died bot 0 (seat 3) lives left 1
- t1118 kill bot 1 (seat 2) → bot 0 (seat 3)
- later star pickups omitted (kept the first 8)
