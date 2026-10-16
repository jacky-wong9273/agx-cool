# Round 1680 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.388e-04. entropy 0.0085.

Partition: 0 2 7 5 / 6 4 3 1

PPO: 0:0.043 1:-0.194 2:0.010 3:0.015 4:-0.743 5:-0.322 6:-0.075 7:-0.616

Reward terms, mean per network seat: dense +1.38, taken_out -8.91, place -12.50, idle -6.00, star_denied -0.47, total -26.50, idle windows 12.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 593771173  ended tick 1200

0/shield P2 10 (k0 s2 L3 d0) | 2/pierce P4 2 (k0 s0 L1 d2) | 7/shield P1 12 (k2 s0 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 11 | -2.00 |
| 1 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 3 | -98.31 |
| 2 | 7 net 7 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 11 | 49.50 |
| 3 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 11 | -47.00 |

Highlights:
- t139 star bot 0 (seat 0)
- t151 star bot 0 (seat 0)
- t770 died bot 2 (seat 1) lives left 2
- t770 kill bot 7 (seat 2) → bot 2 (seat 1)
- t1160 died bot 2 (seat 1) lives left 1
- t1160 kill bot 7 (seat 2) → bot 2 (seat 1)

## Match 2  seed 258844956  ended tick 1200

6/shield P4 2 (k0 s0 L1 d2) | 4/shield P2 9 (k1 s0 L3 d0) | 3/cloak P3 9 (k1 s0 L3 d0) | 1/boost P1 12 (k0 s3 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 0 | False | 11 | -107.18 |
| 1 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 17 | -27.25 |
| 2 | 3 net 3 locked | cloak | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 23 | -30.25 |
| 3 | 1 net 1 locked | boost | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 1 | True | 9 | 50.50 |

Highlights:
- t577 died bot 6 (seat 0) lives left 2
- t577 kill bot 3 (seat 2) → bot 6 (seat 0)
- t758 star bot 1 (seat 3)
- t873 star bot 1 (seat 3)
- t1132 star bot 1 (seat 3)
- t1194 died bot 6 (seat 0) lives left 1
- t1194 kill bot 4 (seat 1) → bot 6 (seat 0)
