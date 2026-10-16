# Round 2960 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.191e-04. entropy 0.0073.

Partition: 2 6 0 4 / 1 5 3 7

PPO: 0:-0.022 1:-0.162 2:-0.091 3:0.009 4:-0.241 5:-0.357 6:0.736 7:-0.033

Reward terms, mean per network seat: dense +2.38, taken_out -14.52, place -12.50, idle -4.94, star_denied -0.94, total -30.52, idle windows 9.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 361068831  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 6/shield P4 2 (k0 s0 L1 d2) | 0/shield P2 8 (k0 s2 L2 d1) | 4/shield P1 12 (k2 s0 L3 d0)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 6 | -45.00 |
| 1 | 6 net 6 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 3 | True | 20 | -121.60 |
| 2 | 0 net 0 locked | shield | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 3 | -33.46 |
| 3 | 4 net 4 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 10 | 50.00 |

Highlights:
- t62 star bot 0 (seat 2)
- t517 died bot 6 (seat 1) lives left 2 (own_bomb)
- t669 died bot 0 (seat 2) lives left 2
- t669 kill bot 4 (seat 3) → bot 0 (seat 2)
- t877 star bot 0 (seat 2)
- t1107 died bot 6 (seat 1) lives left 1
- t1107 kill bot 4 (seat 3) → bot 6 (seat 1)

## Match 2  seed 441026625  ended tick 1200

1/boost P4 2 (k0 s0 L1 d2) | 5/shield P2 12 (k2 s0 L3 d0) | 3/cloak P1 22 (k0 s8 L3 d0) | 7/cloak P3 6 (k0 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 9 | -104.07 |
| 1 | 5 net 5 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 9 | -1.50 |
| 2 | 3 net 3 locked | cloak | P1 | 22 | 0 | 8 | 3 | 0 | 0 | 2 | True | 5 | 63.00 |
| 3 | 7 net 7 free | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 17 | -51.50 |

Highlights:
- t318 star bot 3 (seat 2)
- t454 star bot 3 (seat 2)
- t500 star bot 3 (seat 2)
- t668 star bot 3 (seat 2)
- t766 died bot 1 (seat 0) lives left 2
- t766 kill bot 5 (seat 1) → bot 1 (seat 0)
- t881 star bot 3 (seat 2)
- t914 star bot 3 (seat 2)
- t955 star bot 3 (seat 2)
- t1000 star bot 3 (seat 2)
- t1148 died bot 1 (seat 0) lives left 1
- t1148 kill bot 5 (seat 1) → bot 1 (seat 0)
