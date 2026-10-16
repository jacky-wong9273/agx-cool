# Round 5780 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.409e-04. entropy 0.0048.

Partition: 6 0 3 7 / 4 5 1 2

PPO: 0:-0.071 1:-0.065 2:-0.128 3:-0.049 4:0.102 5:-0.013 6:-0.001 7:-0.037

Reward terms, mean per network seat: dense +4.38, taken_out -37.48, place -12.50, idle -5.81, star_denied -1.22, total -52.64, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 41733448  ended tick 1200

6/shield P1 28 (k4 s5 L3 d0) | 0/shield P2 10 (k0 s5 L0 d3) | 3/cloak P3 10 (k0 s3 L2 d1) | 7/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 28 | 4 | 5 | 3 | 0 | 0 | 1 | True | 2 | 68.00 |
| 1 | 0 net 0 locked | shield | P2 | 10 | 0 | 5 | 0 | 3 | 0 | 0 | False | 1 | -75.17 |
| 2 | 3 net 3 locked | cloak | P3 | 10 | 0 | 3 | 2 | 1 | 0 | 1 | True | 1 | -83.99 |
| 3 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 21 | -74.25 |

Highlights:
- t128 star bot 6 (seat 0)
- t320 died bot 3 (seat 2) lives left 2
- t320 kill bot 6 (seat 0) → bot 3 (seat 2)
- t388 star bot 0 (seat 1)
- t445 star bot 0 (seat 1)
- t455 star bot 0 (seat 1)
- t471 died bot 0 (seat 1) lives left 2
- t471 kill bot 6 (seat 0) → bot 0 (seat 1)
- t624 star bot 0 (seat 1)
- t630 star bot 6 (seat 0)
- t655 star bot 3 (seat 2)
- t695 star bot 6 (seat 0)
- t816 died bot 0 (seat 1) lives left 1
- t816 kill bot 6 (seat 0) → bot 0 (seat 1)
- t1084 died bot 0 (seat 1) lives left 0
- t1084 kill bot 6 (seat 0) → bot 0 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 724516499  ended tick 1200

4/shield P4 3 (k1 s0 L0 d3) | 5/shield P2 6 (k0 s0 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 2/pierce P1 13 (k3 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 0 | False | 5 | -197.55 |
| 1 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -32.00 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -31.50 |
| 3 | 2 net 2 locked | pierce | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 3 | True | 17 | 5.36 |

Highlights:
- t54 died bot 4 (seat 0) lives left 2
- t54 kill bot 2 (seat 3) → bot 4 (seat 0)
- t357 died bot 2 (seat 3) lives left 2
- t357 kill bot 4 (seat 0) → bot 2 (seat 3)
- t358 died bot 4 (seat 0) lives left 1
- t358 kill bot 2 (seat 3) → bot 4 (seat 0)
- t471 died bot 4 (seat 0) lives left 0
- t471 kill bot 2 (seat 3) → bot 4 (seat 0)
