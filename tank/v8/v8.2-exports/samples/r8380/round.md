# Round 8380 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.570e-04. entropy 0.0025.

Partition: 1 4 3 0 / 7 6 5 2

PPO: 0:-0.081 1:-0.068 2:-0.080 3:-0.036 4:-0.368 5:0.072 6:0.016 7:0.075

Reward terms, mean per network seat: dense +2.81, taken_out -22.78, place -12.50, idle -5.56, star_denied -0.62, total -38.66, idle windows 11.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 981597020  ended tick 1200

1/boost P4 6 (k0 s0 L3 d0) | 4/shield P2 9 (k1 s0 L3 d0) | 3/cloak P3 8 (k0 s2 L2 d1) | 0/shield P1 12 (k0 s3 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -73.25 |
| 1 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 20 | -8.25 |
| 2 | 3 net 3 locked | cloak | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 5 | -63.85 |
| 3 | 0 net 0 locked | shield | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 1 | 55.00 |

Highlights:
- t146 star bot 0 (seat 3)
- t155 star bot 0 (seat 3)
- t513 star bot 3 (seat 2)
- t550 star bot 3 (seat 2)
- t894 died bot 3 (seat 2) lives left 2
- t894 kill bot 4 (seat 1) → bot 3 (seat 2)
- t1110 star bot 0 (seat 3)

## Match 2  seed 532209574  ended tick 1200

7/shield P1 15 (k3 s0 L3 d0) | 6/shield P2 9 (k1 s1 L2 d1) | 5/shield P3 5 (k1 s1 L0 d3) | 2/pierce P4 4 (k0 s0 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 14 | 51.00 |
| 1 | 6 net 6 free | shield | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 7 | -10.89 |
| 2 | 5 net 5 free | shield | P3 | 5 | 1 | 1 | 0 | 3 | 0 | 0 | False | 3 | -146.84 |
| 3 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 15 | -112.16 |

Highlights:
- t352 died bot 5 (seat 2) lives left 2
- t352 kill bot 7 (seat 0) → bot 5 (seat 2)
- t397 died bot 2 (seat 3) lives left 2
- t397 kill bot 5 (seat 2) → bot 2 (seat 3)
- t616 star bot 5 (seat 2)
- t663 died bot 5 (seat 2) lives left 1
- t663 kill bot 6 (seat 1) → bot 5 (seat 2)
- t805 died bot 5 (seat 2) lives left 0
- t805 kill bot 7 (seat 0) → bot 5 (seat 2)
- t915 star bot 6 (seat 1)
- t1078 died bot 6 (seat 1) lives left 2
- t1078 kill bot 7 (seat 0) → bot 6 (seat 1)
