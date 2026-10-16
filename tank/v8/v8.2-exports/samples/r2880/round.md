# Round 2880 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.281e-04. entropy 0.0074.

Partition: 5 3 7 1 / 6 0 2 4

PPO: 0:-0.201 1:-0.029 2:0.050 3:-0.062 4:-0.038 5:0.079 6:0.020 7:-0.005

Reward terms, mean per network seat: dense +2.81, taken_out -7.07, place -12.50, idle -5.75, star_denied -0.94, total -23.44, idle windows 11.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1027725706  ended tick 1200

5/shield P4 6 (k0 s0 L3 d0) | 3/cloak P1 17 (k1 s5 L2 d1) | 7/shield P2 9 (k1 s0 L3 d0) | 1/boost P3 7 (k1 s1 L1 d2)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -73.00 |
| 1 | 3 net 3 locked | cloak | P1 | 17 | 1 | 5 | 2 | 1 | 0 | 3 | True | 1 | 50.19 |
| 2 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 5 | -1.50 |
| 3 | 1 net 1 locked | boost | P3 | 7 | 1 | 1 | 1 | 2 | 0 | 2 | True | 9 | -73.27 |

Highlights:
- t214 star bot 3 (seat 1)
- t324 star bot 3 (seat 1)
- t469 star bot 3 (seat 1)
- t500 star bot 3 (seat 1)
- t555 star bot 3 (seat 1)
- t879 died bot 1 (seat 3) lives left 2
- t879 kill bot 3 (seat 1) → bot 1 (seat 3)
- t1071 star bot 1 (seat 3)
- t1079 died bot 3 (seat 1) lives left 2
- t1079 kill bot 1 (seat 3) → bot 3 (seat 1)
- t1145 died bot 1 (seat 3) lives left 1
- t1145 kill bot 7 (seat 2) → bot 1 (seat 3)

## Match 2  seed 573545873  ended tick 1200

6/shield P1 10 (k0 s3 L2 d1) | 0/shield P3 8 (k0 s1 L3 d0) | 2/pierce P2 9 (k1 s0 L3 d0) | 4/boost P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 4 | 34.31 |
| 1 | 0 net 0 locked | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 14 | -46.75 |
| 2 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 21 | -8.50 |
| 3 | 4 net 4 free | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -69.00 |

Highlights:
- t589 star bot 6 (seat 0)
- t604 star bot 6 (seat 0)
- t650 star bot 6 (seat 0)
- t992 died bot 6 (seat 0) lives left 2
- t992 kill bot 2 (seat 2) → bot 6 (seat 0)
- t1132 star bot 0 (seat 1)
