# Round 4660 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.981e-04. entropy 0.0058.

Partition: 1 6 2 4 / 5 7 3 0

PPO: 0:-0.102 1:-0.109 2:-0.018 3:-0.058 4:-0.300 5:0.776 6:-0.086 7:-0.023

Reward terms, mean per network seat: dense +1.56, taken_out -10.69, place -12.50, idle -5.31, star_denied -0.75, total -27.69, idle windows 10.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1020217063  ended tick 1200

1/boost P1 10 (k0 s2 L3 d0) | 6/pierce P2 6 (k0 s0 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 1 | True | 5 | 50.50 |
| 1 | 6 net 6 free | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 6 | -37.33 |
| 2 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 13 | -41.83 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -45.83 |

Highlights:
- t464 star bot 1 (seat 0)
- t504 star bot 1 (seat 0)

## Match 2  seed 411209911  ended tick 1200

5/shield P4 4 (k0 s0 L2 d1) | 7/shield P3 6 (k0 s0 L3 d0) | 3/cloak P1 16 (k0 s6 L2 d1) | 0/shield P2 12 (k2 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 15 | -114.54 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 5 | -45.00 |
| 2 | 3 net 3 locked | cloak | P1 | 16 | 0 | 6 | 2 | 1 | 0 | 1 | True | 3 | 15.99 |
| 3 | 0 net 0 locked | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 14 | -3.50 |

Highlights:
- t220 star bot 3 (seat 2)
- t309 star bot 3 (seat 2)
- t361 died bot 5 (seat 0) lives left 2
- t361 kill bot 0 (seat 3) → bot 5 (seat 0)
- t422 died bot 3 (seat 2) lives left 2
- t422 kill bot 0 (seat 3) → bot 3 (seat 2)
- t559 star bot 3 (seat 2)
- t1000 star bot 3 (seat 2)
- t1068 star bot 3 (seat 2)
- t1122 star bot 3 (seat 2)
