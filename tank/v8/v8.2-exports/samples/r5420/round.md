# Round 5420 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.909e-04. entropy 0.0051.

Partition: 0 5 6 4 / 7 1 3 2

PPO: 0:-0.095 1:-0.019 2:0.006 3:-0.065 4:0.239 5:0.349 6:1.314 7:-0.095

Reward terms, mean per network seat: dense +4.06, taken_out -23.13, place -12.50, idle -5.06, star_denied -1.31, total -37.94, idle windows 10.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 339408653  ended tick 1200

0/shield P1 26 (k0 s12 L1 d2) | 5/shield P2 10 (k2 s0 L2 d1) | 6/shield P4 8 (k2 s0 L1 d2) | 4/shield P3 9 (k1 s0 L3 d0)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 26 | 0 | 12 | 1 | 2 | 0 | 2 | True | 4 | 2.02 |
| 1 | 5 net 5 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 8 | -41.01 |
| 2 | 6 net 6 free | shield | P4 | 8 | 2 | 0 | 1 | 2 | 0 | 1 | True | 12 | -141.77 |
| 3 | 4 net 4 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 9 | -45.50 |

Highlights:
- t337 died bot 0 (seat 0) lives left 2
- t337 kill bot 6 (seat 2) → bot 0 (seat 0)
- t446 died bot 6 (seat 2) lives left 2
- t446 kill bot 4 (seat 3) → bot 6 (seat 2)
- t471 star bot 0 (seat 0)
- t505 star bot 0 (seat 0)
- t542 died bot 5 (seat 1) lives left 2
- t542 kill bot 6 (seat 2) → bot 5 (seat 1)
- t584 star bot 0 (seat 0)
- t610 star bot 0 (seat 0)
- t662 star bot 0 (seat 0)
- t683 died bot 6 (seat 2) lives left 1
- t683 kill bot 5 (seat 1) → bot 6 (seat 2)
- t880 star bot 0 (seat 0)
- t911 star bot 0 (seat 0)
- t923 died bot 0 (seat 0) lives left 1
- t923 kill bot 5 (seat 1) → bot 0 (seat 0)
- t1036 star bot 0 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 367619221  ended tick 1200

7/shield P1 9 (k1 s0 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 3/cloak P2 8 (k0 s2 L2 d1) | 2/pierce P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 16 | 44.00 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 10 | -56.00 |
| 2 | 3 net 3 locked | cloak | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 2 | -4.78 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -60.50 |

Highlights:
- t983 star bot 3 (seat 2)
- t1001 star bot 3 (seat 2)
- t1131 died bot 3 (seat 2) lives left 2
- t1131 kill bot 7 (seat 0) → bot 3 (seat 2)
