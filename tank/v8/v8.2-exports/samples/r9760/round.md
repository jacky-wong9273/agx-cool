# Round 9760 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.013e-04. entropy 0.0012.

Partition: 5 7 3 6 / 1 2 4 0

PPO: 0:0.120 1:-0.034 2:0.056 3:-0.031 4:1.671 5:-0.322 6:0.363 7:1.165

Reward terms, mean per network seat: dense +10.25, taken_out -45.99, place -12.50, idle -4.38, star_denied -3.28, total -55.90, idle windows 8.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 427179579  ended tick 1200

5/shield P2 23 (k1 s8 L2 d1) | 7/shield P4 7 (k1 s0 L2 d1) | 3/cloak P1 28 (k0 s12 L2 d1) | 6/shield P3 10 (k2 s0 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 23 | 1 | 8 | 2 | 1 | 0 | 3 | True | 3 | 8.47 |
| 1 | 7 net 7 free | shield | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 6 | -111.64 |
| 2 | 3 net 3 locked | cloak | P1 | 28 | 0 | 12 | 2 | 1 | 0 | 1 | True | 2 | 29.51 |
| 3 | 6 net 6 free | shield | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 13 | -76.21 |

Highlights:
- t257 star bot 3 (seat 2)
- t313 died bot 7 (seat 1) lives left 2
- t313 kill bot 6 (seat 3) → bot 7 (seat 1)
- t322 star bot 3 (seat 2)
- t340 star bot 5 (seat 0)
- t370 star bot 3 (seat 2)
- t390 star bot 5 (seat 0)
- t402 star bot 3 (seat 2)
- t527 died bot 3 (seat 2) lives left 2
- t527 kill bot 7 (seat 1) → bot 3 (seat 2)
- t559 star bot 5 (seat 0)
- t572 star bot 5 (seat 0)
- t778 died bot 6 (seat 3) lives left 2
- t778 kill bot 5 (seat 0) → bot 6 (seat 3)
- t1151 died bot 5 (seat 0) lives left 2
- t1151 kill bot 6 (seat 3) → bot 5 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 703388271  ended tick 1200

1/boost P3 7 (k1 s0 L2 d1) | 2/pierce P2 8 (k2 s0 L1 d2) | 4/shield P4 5 (k1 s0 L1 d2) | 0/shield P1 40 (k2 s15 L2 d1)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 16 | -79.60 |
| 1 | 2 net 2 locked | pierce | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 1 | True | 14 | -99.90 |
| 2 | 4 net 4 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 2 | True | 14 | -156.04 |
| 3 | 0 net 0 locked | shield | P1 | 40 | 2 | 15 | 2 | 1 | 0 | 3 | True | 2 | 38.22 |

Highlights:
- t206 died bot 2 (seat 1) lives left 2
- t206 kill bot 0 (seat 3) → bot 2 (seat 1)
- t264 died bot 4 (seat 2) lives left 2
- t264 kill bot 1 (seat 0) → bot 4 (seat 2)
- t283 died bot 0 (seat 3) lives left 2
- t283 kill bot 2 (seat 1) → bot 0 (seat 3)
- t326 died bot 2 (seat 1) lives left 1
- t326 kill bot 4 (seat 2) → bot 2 (seat 1)
- t411 star bot 0 (seat 3)
- t433 star bot 0 (seat 3)
- t506 star bot 0 (seat 3)
- t523 died bot 4 (seat 2) lives left 1
- t523 kill bot 0 (seat 3) → bot 4 (seat 2)
- t566 star bot 0 (seat 3)
- t612 star bot 0 (seat 3)
- t650 star bot 0 (seat 3)
- t679 star bot 0 (seat 3)
- t737 star bot 0 (seat 3)
- t775 died bot 1 (seat 0) lives left 2
- t775 kill bot 2 (seat 1) → bot 1 (seat 0)
- later star pickups omitted (kept the first 8)
