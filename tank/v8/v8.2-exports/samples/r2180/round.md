# Round 2180 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.986e-04. entropy 0.0080.

Partition: 6 7 0 2 / 1 3 4 5

PPO: 0:0.009 1:-0.051 2:0.006 3:-0.050 4:-0.047 5:-0.101 6:-0.388 7:1.081

Reward terms, mean per network seat: dense +3.25, taken_out -41.07, place -12.50, idle -4.50, star_denied -0.69, total -55.50, idle windows 9.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 821119731  ended tick 1200

6/shield P1 12 (k0 s3 L3 d0) | 7/shield P4 3 (k1 s0 L0 d3) | 0/shield P3 8 (k2 s0 L1 d2) | 2/pierce P2 9 (k1 s0 L3 d0)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 1 | 55.50 |
| 1 | 7 net 7 free | shield | P4 | 3 | 1 | 0 | 0 | 3 | 1 | 0 | False | 6 | -172.98 |
| 2 | 0 net 0 locked | shield | P3 | 8 | 2 | 0 | 1 | 2 | 0 | 3 | True | 13 | -93.83 |
| 3 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 13 | -4.75 |

Highlights:
- t200 star bot 6 (seat 0)
- t338 died bot 7 (seat 1) lives left 2
- t338 kill bot 0 (seat 2) → bot 7 (seat 1)
- t591 died bot 7 (seat 1) lives left 1
- t591 kill bot 0 (seat 2) → bot 7 (seat 1)
- t608 died bot 0 (seat 2) lives left 2
- t608 kill bot 7 (seat 1) → bot 0 (seat 2)
- t817 died bot 7 (seat 1) lives left 0 (own_bomb)
- t1043 died bot 0 (seat 2) lives left 1
- t1043 kill bot 2 (seat 3) → bot 0 (seat 2)
- t1120 star bot 6 (seat 0)
- t1150 star bot 6 (seat 0)

## Match 2  seed 97813763  ended tick 1200

1/boost P1 19 (k1 s5 L3 d0) | 3/cloak P4 0 (k0 s0 L0 d3) | 4/shield P2 18 (k4 s0 L3 d0) | 5/boost P3 2 (k0 s0 L1 d2)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 19 | 1 | 5 | 3 | 0 | 0 | 3 | True | 4 | 61.00 |
| 1 | 3 net 3 locked | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 8 | -157.47 |
| 2 | 4 net 4 free | shield | P2 | 18 | 4 | 0 | 3 | 0 | 0 | 2 | True | 9 | 5.75 |
| 3 | 5 net 5 free | boost | P3 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 18 | -137.24 |

Highlights:
- t333 died bot 3 (seat 1) lives left 2
- t333 kill bot 1 (seat 0) → bot 3 (seat 1)
- t355 died bot 5 (seat 3) lives left 2
- t355 kill bot 4 (seat 2) → bot 5 (seat 3)
- t372 star bot 1 (seat 0)
- t437 star bot 1 (seat 0)
- t450 star bot 1 (seat 0)
- t517 died bot 5 (seat 3) lives left 1
- t517 kill bot 4 (seat 2) → bot 5 (seat 3)
- t721 died bot 3 (seat 1) lives left 1
- t721 kill bot 4 (seat 2) → bot 3 (seat 1)
- t895 star bot 1 (seat 0)
- t917 star bot 1 (seat 0)
- t1064 died bot 3 (seat 1) lives left 0
- t1064 kill bot 4 (seat 2) → bot 3 (seat 1)
