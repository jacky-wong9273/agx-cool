# Round 4760 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.840e-04. entropy 0.0057.

Partition: 1 4 5 6 / 2 7 3 0

PPO: 0:0.019 1:-0.105 2:0.056 3:0.013 4:0.035 5:0.001 6:2.093 7:-0.081

Reward terms, mean per network seat: dense +1.81, taken_out -32.21, place -12.50, idle -6.88, star_denied -0.84, total -50.61, idle windows 13.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 53290404  ended tick 1200

1/boost P2 6 (k0 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 5/shield P1 8 (k2 s0 L1 d2) | 6/boost P4 0 (k0 s0 L0 d3)

m1 tally  kills=2 deaths=5 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -32.50 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -31.50 |
| 2 | 5 net 5 free | shield | P1 | 8 | 2 | 0 | 1 | 2 | 2 | 3 | True | 11 | -28.58 |
| 3 | 6 net 6 free | boost | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | False | 2 | -178.84 |

Highlights:
- t348 died bot 5 (seat 2) lives left 2 (own_bomb)
- t348 died bot 6 (seat 3) lives left 2
- t348 kill bot 5 (seat 2) → bot 6 (seat 3)
- t489 died bot 6 (seat 3) lives left 1
- t489 kill bot 5 (seat 2) → bot 6 (seat 3)
- t711 died bot 5 (seat 2) lives left 1 (own_bomb)
- t775 died bot 6 (seat 3) lives left 0 (own_bomb)

## Match 2  seed 455766559  ended tick 1200

2/pierce P4 4 (k0 s0 L2 d1) | 7/shield P3 9 (k1 s0 L3 d0) | 3/cloak P1 16 (k0 s6 L2 d1) | 0/shield P2 12 (k0 s3 L3 d0)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 1 | True | 18 | -116.13 |
| 1 | 7 net 7 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 17 | -47.75 |
| 2 | 3 net 3 locked | cloak | P1 | 16 | 0 | 6 | 2 | 1 | 0 | 3 | True | 12 | 27.40 |
| 3 | 0 net 0 locked | shield | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 3 | 3.00 |

Highlights:
- t269 star bot 0 (seat 3)
- t281 star bot 0 (seat 3)
- t421 star bot 0 (seat 3)
- t427 died bot 2 (seat 0) lives left 2 (own_bomb)
- t835 died bot 3 (seat 2) lives left 2
- t835 kill bot 7 (seat 1) → bot 3 (seat 2)
- t927 star bot 3 (seat 2)
- t975 star bot 3 (seat 2)
- t1016 star bot 3 (seat 2)
- t1067 star bot 3 (seat 2)
- t1112 star bot 3 (seat 2)
- later star pickups omitted (kept the first 8)
