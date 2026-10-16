# Round 9920 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.001e-04. entropy 0.0011.

Partition: 1 5 2 4 / 6 3 7 0

PPO: 0:-0.067 1:0.024 2:-0.060 3:-0.080 4:-0.260 5:-0.447 6:-0.314 7:0.773

Reward terms, mean per network seat: dense +4.00, taken_out -29.69, place -12.50, idle -4.00, star_denied -1.31, total -43.50, idle windows 8.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 701348794  ended tick 1200

1/boost P3 4 (k0 s0 L2 d1) | 5/shield P1 12 (k2 s0 L3 d0) | 2/pierce P4 2 (k0 s0 L1 d2) | 4/shield P2 10 (k2 s0 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 6 | -87.62 |
| 1 | 5 net 5 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 5 | 53.50 |
| 2 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 8 | -151.79 |
| 3 | 4 net 4 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 12 | -28.51 |

Highlights:
- t299 died bot 2 (seat 2) lives left 2
- t299 kill bot 4 (seat 3) → bot 2 (seat 2)
- t418 died bot 1 (seat 0) lives left 2
- t418 kill bot 4 (seat 3) → bot 1 (seat 0)
- t499 died bot 2 (seat 2) lives left 1
- t499 kill bot 5 (seat 1) → bot 2 (seat 2)
- t832 died bot 4 (seat 3) lives left 2
- t832 kill bot 5 (seat 1) → bot 4 (seat 3)

## Match 2  seed 451232365  ended tick 1200

6/shield P2 12 (k2 s0 L3 d0) | 3/cloak P3 8 (k0 s2 L2 d1) | 7/shield P4 6 (k0 s1 L2 d1) | 0/shield P1 26 (k0 s11 L2 d1)

m2 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 11 | -4.00 |
| 1 | 3 net 3 locked | cloak | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 0 | False | 9 | -47.64 |
| 2 | 7 net 7 free | shield | P4 | 6 | 0 | 1 | 2 | 1 | 1 | 3 | True | 11 | -105.36 |
| 3 | 0 net 0 locked | shield | P1 | 26 | 0 | 11 | 2 | 1 | 0 | 1 | True | 2 | 23.40 |

Highlights:
- t150 star bot 0 (seat 3)
- t326 died bot 0 (seat 3) lives left 2
- t326 kill bot 6 (seat 0) → bot 0 (seat 3)
- t571 star bot 0 (seat 3)
- t584 died bot 7 (seat 2) lives left 2 (own_bomb)
- t652 star bot 0 (seat 3)
- t680 star bot 3 (seat 1)
- t687 star bot 7 (seat 2)
- t727 star bot 0 (seat 3)
- t873 star bot 0 (seat 3)
- t903 star bot 0 (seat 3)
- t1172 died bot 3 (seat 1) lives left 2
- t1172 kill bot 6 (seat 0) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)
