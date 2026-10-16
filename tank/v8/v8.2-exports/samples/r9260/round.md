# Round 9260 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.121e-04. entropy 0.0017.

Partition: 1 3 0 5 / 7 6 2 4

PPO: 0:0.023 1:-0.005 2:0.123 3:-0.106 4:0.100 5:-0.022 6:0.087 7:0.228

Reward terms, mean per network seat: dense +3.00, taken_out -11.65, place -12.50, idle -6.00, star_denied -1.12, total -28.28, idle windows 12.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 206352653  ended tick 1200

1/boost P4 4 (k0 s0 L2 d1) | 3/cloak P1 21 (k1 s6 L3 d0) | 0/shield P2 18 (k0 s6 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 19 | -97.14 |
| 1 | 3 net 3 locked | cloak | P1 | 21 | 1 | 6 | 3 | 0 | 0 | 1 | True | 2 | 61.00 |
| 2 | 0 net 0 locked | shield | P2 | 18 | 0 | 6 | 3 | 0 | 0 | 2 | True | 1 | 9.00 |
| 3 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 10 | -48.50 |

Highlights:
- t219 star bot 0 (seat 2)
- t332 star bot 0 (seat 2)
- t381 star bot 3 (seat 1)
- t434 star bot 0 (seat 2)
- t438 star bot 3 (seat 1)
- t451 star bot 0 (seat 2)
- t550 star bot 0 (seat 2)
- t584 star bot 3 (seat 1)
- t902 died bot 1 (seat 0) lives left 2
- t902 kill bot 3 (seat 1) → bot 1 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 663448397  ended tick 1200

7/shield P3 4 (k0 s0 L2 d1) | 6/shield P1 9 (k1 s0 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1) | 4/shield P2 9 (k1 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 10 | -85.27 |
| 1 | 6 net 6 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 19 | 18.50 |
| 2 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 21 | -103.80 |
| 3 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 14 | 20.00 |

Highlights:
- t430 died bot 2 (seat 2) lives left 2
- t430 kill bot 6 (seat 1) → bot 2 (seat 2)
- t787 died bot 7 (seat 0) lives left 2
- t787 kill bot 4 (seat 3) → bot 7 (seat 0)
