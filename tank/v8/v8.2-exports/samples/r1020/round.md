# Round 1020 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.771e-04. entropy 0.0091.

Partition: 1 4 3 6 / 0 5 2 7

PPO: 0:-0.086 1:-0.014 2:-0.144 3:-0.123 4:0.001 5:0.044 6:-0.419 7:1.410

Reward terms, mean per network seat: dense +0.75, taken_out -27.88, place -12.50, idle -5.62, star_denied -0.19, total -45.44, idle windows 11.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 70978324  ended tick 1200

1/boost P3 2 (k0 s0 L1 d2) | 4/shield P1 13 (k3 s0 L2 d1) | 3/cloak P4 2 (k0 s0 L1 d2) | 6/cloak P2 9 (k1 s0 L3 d0)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 8 | -114.81 |
| 1 | 4 net 4 free | shield | P1 | 13 | 3 | 0 | 2 | 1 | 1 | 1 | True | 10 | 8.99 |
| 2 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 18 | -93.47 |
| 3 | 6 net 6 free | cloak | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 18 | -7.00 |

Highlights:
- t403 died bot 4 (seat 1) lives left 2 (own_bomb)
- t494 died bot 1 (seat 0) lives left 2
- t494 kill bot 4 (seat 1) → bot 1 (seat 0)
- t822 died bot 3 (seat 2) lives left 2
- t822 kill bot 4 (seat 1) → bot 3 (seat 2)
- t979 died bot 1 (seat 0) lives left 1
- t979 kill bot 6 (seat 3) → bot 1 (seat 0)
- t1152 died bot 3 (seat 2) lives left 1
- t1152 kill bot 4 (seat 1) → bot 3 (seat 2)

## Match 2  seed 553097104  ended tick 1200

0/shield P3 4 (k0 s0 L2 d1) | 5/shield P1 13 (k1 s2 L3 d0) | 2/pierce P2 7 (k1 s0 L2 d1) | 7/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 19 | -70.46 |
| 1 | 5 net 5 free | shield | P1 | 13 | 1 | 2 | 3 | 0 | 0 | 2 | True | 11 | 51.00 |
| 2 | 2 net 2 locked | pierce | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 4 | -43.37 |
| 3 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 2 | -94.42 |

Highlights:
- t151 star bot 5 (seat 1)
- t215 star bot 5 (seat 1)
- t446 died bot 2 (seat 2) lives left 2
- t446 kill bot 5 (seat 1) → bot 2 (seat 2)
- t462 died bot 7 (seat 3) lives left 2 (own_bomb)
- t1099 died bot 0 (seat 0) lives left 2
- t1099 kill bot 2 (seat 2) → bot 0 (seat 0)
