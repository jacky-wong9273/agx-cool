# Round 3640 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.366e-04. entropy 0.0067.

Partition: 1 7 6 3 / 0 4 5 2

PPO: 0:-0.059 1:-0.156 2:-0.034 3:-0.049 4:-0.133 5:-0.162 6:0.541 7:-0.238

Reward terms, mean per network seat: dense +3.88, taken_out -6.34, place -12.50, idle -5.06, star_denied -1.50, total -21.52, idle windows 10.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 65986198  ended tick 1200

1/boost P2 9 (k1 s0 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1) | 3/cloak P1 10 (k0 s2 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 23 | -10.00 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -51.00 |
| 2 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 7 | -72.21 |
| 3 | 3 net 3 locked | cloak | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 3 | 52.00 |

Highlights:
- t248 star bot 3 (seat 3)
- t250 star bot 3 (seat 3)
- t1126 died bot 6 (seat 2) lives left 2
- t1126 kill bot 1 (seat 0) → bot 6 (seat 2)

## Match 2  seed 896465101  ended tick 1200

0/shield P1 31 (k1 s12 L2 d1) | 4/shield P4 4 (k0 s0 L2 d1) | 5/shield P2 9 (k1 s0 L3 d0) | 2/pierce P3 8 (k0 s2 L2 d1)

m2 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 31 | 1 | 12 | 2 | 1 | 0 | 3 | True | 4 | 59.61 |
| 1 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 7 | -78.20 |
| 2 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 7 | -5.00 |
| 3 | 2 net 2 locked | pierce | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 10 | -67.38 |

Highlights:
- t269 star bot 0 (seat 0)
- t415 star bot 0 (seat 0)
- t461 star bot 0 (seat 0)
- t519 star bot 0 (seat 0)
- t550 star bot 0 (seat 0)
- t584 star bot 0 (seat 0)
- t644 star bot 0 (seat 0)
- t667 star bot 2 (seat 3)
- t923 died bot 2 (seat 3) lives left 2
- t923 kill bot 0 (seat 0) → bot 2 (seat 3)
- t1042 died bot 0 (seat 0) lives left 2
- t1042 kill bot 5 (seat 2) → bot 0 (seat 0)
- t1096 died bot 4 (seat 1) lives left 2 (own_bomb)
- later star pickups omitted (kept the first 8)
