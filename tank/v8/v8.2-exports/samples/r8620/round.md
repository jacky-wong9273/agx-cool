# Round 8620 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.416e-04. entropy 0.0022.

Partition: 4 5 3 6 / 7 2 1 0

PPO: 0:0.068 1:0.024 2:0.042 3:-0.045 4:-0.259 5:0.374 6:0.018 7:-0.054

Reward terms, mean per network seat: dense +6.62, taken_out -24.85, place -12.50, idle -5.25, star_denied -2.03, total -38.00, idle windows 10.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 772425913  ended tick 1200

4/shield P4 6 (k0 s0 L3 d0) | 5/shield P2 22 (k2 s7 L1 d2) | 3/cloak P1 22 (k2 s8 L0 d3) | 6/shield P3 12 (k2 s1 L2 d1)

m1 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 15 | -71.50 |
| 1 | 5 net 5 free | shield | P2 | 22 | 2 | 7 | 1 | 2 | 0 | 2 | True | 0 | -50.59 |
| 2 | 3 net 3 locked | cloak | P1 | 22 | 2 | 8 | 0 | 3 | 0 | 0 | False | 0 | -23.44 |
| 3 | 6 net 6 free | shield | P3 | 12 | 2 | 1 | 2 | 1 | 0 | 3 | True | 4 | -83.53 |

Highlights:
- t191 star bot 6 (seat 3)
- t200 died bot 3 (seat 2) lives left 2
- t200 kill bot 5 (seat 1) → bot 3 (seat 2)
- t222 star bot 5 (seat 1)
- t351 died bot 6 (seat 3) lives left 2
- t351 kill bot 3 (seat 2) → bot 6 (seat 3)
- t353 star bot 3 (seat 2)
- t401 star bot 3 (seat 2)
- t485 star bot 5 (seat 1)
- t496 died bot 5 (seat 1) lives left 2
- t496 kill bot 6 (seat 3) → bot 5 (seat 1)
- t523 star bot 3 (seat 2)
- t550 star bot 3 (seat 2)
- t638 star bot 3 (seat 2)
- t789 died bot 3 (seat 2) lives left 1
- t789 kill bot 6 (seat 3) → bot 3 (seat 2)
- t862 died bot 5 (seat 1) lives left 1
- t862 kill bot 3 (seat 2) → bot 5 (seat 1)
- t1039 died bot 3 (seat 2) lives left 0
- t1039 kill bot 5 (seat 1) → bot 3 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 953788515  ended tick 1200

7/shield P4 4 (k0 s0 L2 d1) | 2/pierce P3 6 (k0 s0 L3 d0) | 1/boost P2 9 (k1 s0 L3 d0) | 0/shield P1 18 (k0 s6 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 23 | -75.46 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -51.50 |
| 2 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 22 | -9.50 |
| 3 | 0 net 0 locked | shield | P1 | 18 | 0 | 6 | 3 | 0 | 0 | 2 | True | 0 | 61.50 |

Highlights:
- t234 star bot 0 (seat 3)
- t628 star bot 0 (seat 3)
- t986 star bot 0 (seat 3)
- t1009 star bot 0 (seat 3)
- t1050 star bot 0 (seat 3)
- t1100 star bot 0 (seat 3)
- t1190 died bot 7 (seat 0) lives left 2
- t1190 kill bot 1 (seat 2) → bot 7 (seat 0)
