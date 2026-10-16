# Round 6020 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.083e-04. entropy 0.0046.

Partition: 7 4 1 3 / 5 6 0 2

PPO: 0:-0.146 1:-0.057 2:-0.063 3:0.038 4:0.318 5:-0.222 6:0.635 7:-0.074

Reward terms, mean per network seat: dense +1.75, taken_out -19.41, place -12.50, idle -4.44, star_denied -0.66, total -35.26, idle windows 8.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 725332551  ended tick 1200

7/shield P4 4 (k0 s0 L2 d1) | 4/shield P3 8 (k0 s3 L1 d2) | 1/boost P1 15 (k3 s0 L3 d0) | 3/cloak P2 10 (k0 s4 L1 d2)

m1 tally  kills=3 deaths=5 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 9 | -109.23 |
| 1 | 4 net 4 free | shield | P3 | 8 | 0 | 3 | 1 | 2 | 1 | 3 | True | 1 | -79.50 |
| 2 | 1 net 1 locked | boost | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 14 | 49.75 |
| 3 | 3 net 3 locked | cloak | P2 | 10 | 0 | 4 | 1 | 2 | 0 | 3 | True | 3 | -39.22 |

Highlights:
- t286 star bot 4 (seat 1)
- t299 star bot 3 (seat 3)
- t300 star bot 3 (seat 3)
- t460 died bot 7 (seat 0) lives left 2 (own_bomb)
- t555 died bot 4 (seat 1) lives left 2 (own_bomb)
- t702 star bot 4 (seat 1)
- t730 died bot 3 (seat 3) lives left 2
- t730 kill bot 1 (seat 2) → bot 3 (seat 3)
- t853 star bot 4 (seat 1)
- t973 star bot 3 (seat 3)
- t1000 star bot 3 (seat 3)
- t1079 died bot 3 (seat 3) lives left 1
- t1079 kill bot 1 (seat 2) → bot 3 (seat 3)
- t1169 died bot 4 (seat 1) lives left 1
- t1169 kill bot 1 (seat 2) → bot 4 (seat 1)

## Match 2  seed 546255822  ended tick 1200

5/shield P1 9 (k1 s0 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1) | 0/shield P2 6 (k0 s0 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 1 | 51.50 |
| 1 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 11 | -99.36 |
| 2 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 11 | -25.50 |
| 3 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -30.50 |

Highlights:
- t731 died bot 6 (seat 1) lives left 2
- t731 kill bot 5 (seat 0) → bot 6 (seat 1)
