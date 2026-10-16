# Round 2680 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.498e-04. entropy 0.0076.

Partition: 1 2 0 4 / 3 7 6 5

PPO: 0:-0.118 1:-0.165 2:-0.122 3:-0.136 4:-0.065 5:0.069 6:-0.590 7:-0.055

Reward terms, mean per network seat: dense +3.31, taken_out -18.68, place -12.50, idle -4.06, star_denied -1.22, total -33.14, idle windows 8.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 936948172  ended tick 1200

1/boost P1 9 (k1 s0 L3 d0) | 2/pierce P2 8 (k0 s1 L3 d0) | 0/shield P4 2 (k0 s0 L1 d2) | 4/boost P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 8 | 47.75 |
| 1 | 2 net 2 locked | pierce | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 10 | -3.00 |
| 2 | 0 net 0 locked | shield | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 3 | True | 4 | -124.10 |
| 3 | 4 net 4 free | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 12 | -47.25 |

Highlights:
- t223 star bot 2 (seat 1)
- t518 died bot 0 (seat 2) lives left 2
- t518 kill bot 1 (seat 0) → bot 0 (seat 2)
- t952 died bot 0 (seat 2) lives left 1 (own_bomb)

## Match 2  seed 131698329  ended tick 1200

3/cloak P2 11 (k1 s2 L2 d1) | 7/shield P3 4 (k0 s0 L2 d1) | 6/shield P1 32 (k2 s10 L3 d0) | 5/pierce P4 4 (k0 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 3 | True | 5 | -40.42 |
| 1 | 7 net 7 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 11 | -72.34 |
| 2 | 6 net 6 free | shield | P1 | 32 | 2 | 10 | 3 | 0 | 0 | 2 | True | 1 | 74.50 |
| 3 | 5 net 5 free | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 14 | -100.29 |

Highlights:
- t257 star bot 3 (seat 0)
- t261 star bot 6 (seat 2)
- t415 star bot 6 (seat 2)
- t462 died bot 3 (seat 0) lives left 2
- t462 kill bot 6 (seat 2) → bot 3 (seat 0)
- t549 died bot 5 (seat 3) lives left 2
- t549 kill bot 6 (seat 2) → bot 5 (seat 3)
- t644 star bot 6 (seat 2)
- t664 star bot 6 (seat 2)
- t853 star bot 6 (seat 2)
- t934 star bot 6 (seat 2)
- t944 star bot 6 (seat 2)
- t1069 died bot 7 (seat 1) lives left 2
- t1069 kill bot 3 (seat 0) → bot 7 (seat 1)
- later star pickups omitted (kept the first 8)
