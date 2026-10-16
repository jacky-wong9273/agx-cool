# Round 3480 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.569e-04. entropy 0.0069.

Partition: 6 1 5 2 / 7 0 4 3

PPO: 0:-0.047 1:-0.068 2:0.003 3:-0.098 4:-0.401 5:-0.121 6:-0.130 7:0.045

Reward terms, mean per network seat: dense +6.19, taken_out -10.89, place -12.50, idle -4.31, star_denied -2.25, total -23.76, idle windows 8.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 559664301  ended tick 1200

6/shield P2 6 (k0 s0 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 5/shield P4 6 (k0 s0 L3 d0) | 2/pierce P1 26 (k0 s10 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -45.83 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 4 | -38.83 |
| 2 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 4 | -37.83 |
| 3 | 2 net 2 locked | pierce | P1 | 26 | 0 | 10 | 3 | 0 | 0 | 2 | True | 4 | 67.50 |

Highlights:
- t282 star bot 2 (seat 3)
- t316 star bot 2 (seat 3)
- t374 star bot 2 (seat 3)
- t408 star bot 2 (seat 3)
- t639 star bot 2 (seat 3)
- t659 star bot 2 (seat 3)
- t740 star bot 2 (seat 3)
- t1001 star bot 2 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 523112779  ended tick 1200

7/shield P4 4 (k0 s0 L2 d1) | 0/shield P3 11 (k1 s2 L2 d1) | 4/shield P2 12 (k2 s0 L3 d0) | 3/cloak P1 28 (k0 s12 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 14 | -115.03 |
| 1 | 0 net 0 locked | shield | P3 | 11 | 1 | 2 | 2 | 1 | 0 | 2 | True | 4 | -49.69 |
| 2 | 4 net 4 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 14 | -4.50 |
| 3 | 3 net 3 locked | cloak | P1 | 28 | 0 | 12 | 2 | 1 | 0 | 2 | True | 5 | 34.10 |

Highlights:
- t333 star bot 3 (seat 3)
- t375 star bot 3 (seat 3)
- t400 star bot 3 (seat 3)
- t402 died bot 7 (seat 0) lives left 2
- t402 kill bot 4 (seat 2) → bot 7 (seat 0)
- t580 star bot 3 (seat 3)
- t605 star bot 0 (seat 1)
- t645 died bot 3 (seat 3) lives left 2
- t645 kill bot 0 (seat 1) → bot 3 (seat 3)
- t651 star bot 0 (seat 1)
- t783 star bot 3 (seat 3)
- t800 star bot 3 (seat 3)
- t1090 died bot 0 (seat 1) lives left 2
- t1090 kill bot 4 (seat 2) → bot 0 (seat 1)
- later star pickups omitted (kept the first 8)
