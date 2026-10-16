# Round 2400 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.781e-04. entropy 0.0078.

Partition: 4 6 7 2 / 0 1 3 5

PPO: 0:-0.064 1:-0.001 2:-0.020 3:-0.141 4:-0.489 5:0.869 6:0.146 7:0.902

Reward terms, mean per network seat: dense +3.88, taken_out -32.34, place -12.50, idle -4.19, star_denied -1.03, total -46.18, idle windows 8.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 999352280  ended tick 1200

4/shield P1 19 (k1 s5 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1) | 7/shield P2 13 (k1 s4 L1 d2) | 2/pierce P3 9 (k1 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P1 | 19 | 1 | 5 | 3 | 0 | 0 | 1 | True | 10 | 56.00 |
| 1 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 17 | -89.21 |
| 2 | 7 net 7 free | shield | P2 | 13 | 1 | 4 | 1 | 2 | 0 | 2 | True | 5 | -48.25 |
| 3 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 19 | -49.25 |

Highlights:
- t204 star bot 7 (seat 2)
- t333 star bot 4 (seat 0)
- t355 star bot 4 (seat 0)
- t448 star bot 4 (seat 0)
- t450 star bot 4 (seat 0)
- t459 star bot 7 (seat 2)
- t504 star bot 4 (seat 0)
- t548 died bot 7 (seat 2) lives left 2
- t548 kill bot 2 (seat 3) → bot 7 (seat 2)
- t896 star bot 7 (seat 2)
- t999 died bot 6 (seat 1) lives left 2
- t999 kill bot 7 (seat 2) → bot 6 (seat 1)
- t1038 died bot 7 (seat 2) lives left 1
- t1038 kill bot 4 (seat 0) → bot 7 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 933881371  ended tick 1200

0/shield P1 12 (k2 s1 L2 d1) | 1/boost P2 10 (k2 s0 L2 d1) | 3/cloak P4 4 (k0 s0 L2 d1) | 5/pierce P3 8 (k2 s1 L0 d3)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 12 | 2 | 1 | 2 | 1 | 0 | 3 | True | 7 | 29.91 |
| 1 | 1 net 1 locked | boost | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 1 | True | 4 | -29.33 |
| 2 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 5 | -106.99 |
| 3 | 5 net 5 free | pierce | P3 | 8 | 2 | 1 | 0 | 3 | 0 | 0 | False | 0 | -132.32 |

Highlights:
- t258 died bot 5 (seat 3) lives left 2
- t258 kill bot 1 (seat 1) → bot 5 (seat 3)
- t280 star bot 0 (seat 0)
- t375 star bot 5 (seat 3)
- t423 died bot 3 (seat 2) lives left 2
- t423 kill bot 5 (seat 3) → bot 3 (seat 2)
- t657 died bot 5 (seat 3) lives left 1
- t657 kill bot 0 (seat 0) → bot 5 (seat 3)
- t754 died bot 1 (seat 1) lives left 2
- t754 kill bot 0 (seat 0) → bot 1 (seat 1)
- t907 died bot 0 (seat 0) lives left 2
- t907 kill bot 5 (seat 3) → bot 0 (seat 0)
- t1015 died bot 5 (seat 3) lives left 0
- t1015 kill bot 1 (seat 1) → bot 5 (seat 3)
