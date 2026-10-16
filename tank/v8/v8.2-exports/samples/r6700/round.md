# Round 6700 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.210e-04. entropy 0.0040.

Partition: 6 0 4 3 / 7 1 5 2

PPO: 0:0.025 1:-0.033 2:-0.044 3:0.149 4:-0.061 5:-0.022 6:-0.080 7:0.115

Reward terms, mean per network seat: dense +3.44, taken_out -18.15, place -12.50, idle -5.38, star_denied -1.12, total -33.71, idle windows 10.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 888171179  ended tick 1200

6/shield P2 18 (k0 s7 L2 d1) | 0/shield P3 10 (k0 s3 L2 d1) | 4/shield P1 18 (k4 s0 L3 d0) | 3/cloak P4 6 (k0 s2 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 18 | 0 | 7 | 2 | 1 | 0 | 3 | True | 2 | -16.21 |
| 1 | 0 net 0 locked | shield | P3 | 10 | 0 | 3 | 2 | 1 | 0 | 2 | True | 3 | -80.67 |
| 2 | 4 net 4 free | shield | P1 | 18 | 4 | 0 | 3 | 0 | 0 | 2 | True | 5 | 56.00 |
| 3 | 3 net 3 locked | cloak | P4 | 6 | 0 | 2 | 1 | 2 | 0 | 3 | True | 10 | -112.09 |

Highlights:
- t413 star bot 0 (seat 1)
- t462 died bot 0 (seat 1) lives left 2
- t462 kill bot 4 (seat 2) → bot 0 (seat 1)
- t542 star bot 6 (seat 0)
- t551 star bot 6 (seat 0)
- t583 star bot 0 (seat 1)
- t654 star bot 6 (seat 0)
- t702 star bot 6 (seat 0)
- t784 died bot 3 (seat 3) lives left 2
- t784 kill bot 4 (seat 2) → bot 3 (seat 3)
- t833 died bot 6 (seat 0) lives left 2
- t833 kill bot 4 (seat 2) → bot 6 (seat 0)
- t929 star bot 3 (seat 3)
- t951 star bot 3 (seat 3)
- t996 died bot 3 (seat 3) lives left 1
- t996 kill bot 4 (seat 2) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 176003559  ended tick 1200

7/shield P3 4 (k0 s0 L2 d1) | 1/boost P2 6 (k0 s0 L3 d0) | 5/shield P1 9 (k1 s0 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 18 | -70.98 |
| 1 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -12.50 |
| 2 | 5 net 5 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 14 | 45.00 |
| 3 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 10 | -78.24 |

Highlights:
- t917 died bot 2 (seat 3) lives left 2
- t917 kill bot 5 (seat 2) → bot 2 (seat 3)
- t1080 died bot 7 (seat 0) lives left 2 (own_bomb)
