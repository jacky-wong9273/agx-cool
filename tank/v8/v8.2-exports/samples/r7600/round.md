# Round 7600 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.220e-04. entropy 0.0032.

Partition: 5 1 7 4 / 2 3 6 0

PPO: 0:-0.098 1:-0.116 2:-0.059 3:-0.132 4:-0.135 5:0.083 6:0.033 7:-0.179

Reward terms, mean per network seat: dense +6.56, taken_out -16.40, place -12.50, idle -4.94, star_denied -2.44, total -29.72, idle windows 9.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 841226310  ended tick 1200

5/shield P1 16 (k0 s6 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0) | 7/shield P2 11 (k1 s1 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 16 | 0 | 6 | 2 | 1 | 0 | 3 | True | 3 | 22.27 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -64.25 |
| 2 | 7 net 7 free | shield | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 3 | True | 12 | -2.50 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 18 | -61.75 |

Highlights:
- t212 star bot 7 (seat 2)
- t304 star bot 5 (seat 0)
- t362 star bot 5 (seat 0)
- t412 star bot 5 (seat 0)
- t470 star bot 5 (seat 0)
- t602 died bot 5 (seat 0) lives left 2
- t602 kill bot 7 (seat 2) → bot 5 (seat 0)
- t1124 star bot 5 (seat 0)
- t1165 star bot 5 (seat 0)

## Match 2  seed 57398505  ended tick 1200

2/pierce P3 15 (k1 s4 L2 d1) | 3/cloak P4 9 (k1 s0 L3 d0) | 6/shield P1 21 (k1 s7 L2 d1) | 0/shield P2 20 (k0 s8 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 15 | 1 | 4 | 2 | 1 | 0 | 2 | True | 0 | -82.56 |
| 1 | 3 net 3 locked | cloak | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 16 | -70.75 |
| 2 | 6 net 6 free | shield | P1 | 21 | 1 | 7 | 2 | 1 | 0 | 1 | True | 5 | 22.09 |
| 3 | 0 net 0 locked | shield | P2 | 20 | 0 | 8 | 2 | 1 | 0 | 3 | True | 2 | -0.28 |

Highlights:
- t177 died bot 2 (seat 0) lives left 2
- t177 kill bot 3 (seat 1) → bot 2 (seat 0)
- t261 star bot 6 (seat 2)
- t299 star bot 6 (seat 2)
- t333 star bot 6 (seat 2)
- t398 star bot 0 (seat 3)
- t400 star bot 0 (seat 3)
- t402 star bot 6 (seat 2)
- t466 star bot 6 (seat 2)
- t508 star bot 0 (seat 3)
- t604 died bot 6 (seat 2) lives left 2
- t604 kill bot 2 (seat 0) → bot 6 (seat 2)
- t1073 died bot 0 (seat 3) lives left 2
- t1073 kill bot 6 (seat 2) → bot 0 (seat 3)
- later star pickups omitted (kept the first 8)
