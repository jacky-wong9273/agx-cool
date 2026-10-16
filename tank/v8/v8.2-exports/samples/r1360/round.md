# Round 1360 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.596e-04. entropy 0.0088.

Partition: 6 0 2 4 / 7 1 5 3

PPO: 0:-0.006 1:-0.091 2:0.075 3:-0.025 4:-0.479 5:-0.169 6:0.685 7:-0.013

Reward terms, mean per network seat: dense +1.38, taken_out -17.27, place -12.50, idle -4.38, star_denied -0.66, total -33.43, idle windows 8.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 153435974  ended tick 1200

6/pierce P4 5 (k1 s0 L1 d2) | 0/shield P2 10 (k0 s3 L2 d1) | 2/pierce P3 6 (k0 s0 L3 d0) | 4/shield P1 11 (k1 s1 L3 d0)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | pierce | P4 | 5 | 1 | 0 | 1 | 2 | 1 | 2 | True | 11 | -133.31 |
| 1 | 0 net 0 locked | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 2 | True | 3 | -29.24 |
| 2 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 2 | -43.00 |
| 3 | 4 net 4 free | shield | P1 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 5 | 50.75 |

Highlights:
- t332 star bot 0 (seat 1)
- t363 died bot 6 (seat 0) lives left 2
- t363 kill bot 4 (seat 3) → bot 6 (seat 0)
- t728 died bot 0 (seat 1) lives left 2
- t728 kill bot 6 (seat 0) → bot 0 (seat 1)
- t896 star bot 0 (seat 1)
- t899 died bot 6 (seat 0) lives left 1 (own_bomb)
- t900 star bot 0 (seat 1)
- t960 star bot 4 (seat 3)

## Match 2  seed 152728004  ended tick 1200

7/shield P1 10 (k0 s3 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0) | 5/shield P2 9 (k1 s0 L3 d0) | 3/cloak P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 10 | 0 | 3 | 2 | 1 | 0 | 1 | True | 5 | 10.15 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 8 | -55.75 |
| 2 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 21 | -8.25 |
| 3 | 3 net 3 locked | cloak | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -58.75 |

Highlights:
- t223 star bot 7 (seat 0)
- t283 star bot 7 (seat 0)
- t482 died bot 7 (seat 0) lives left 2
- t482 kill bot 5 (seat 2) → bot 7 (seat 0)
- t682 star bot 7 (seat 0)
