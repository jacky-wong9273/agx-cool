# Round 9840 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.006e-04. entropy 0.0011.

Partition: 2 6 4 3 / 1 5 7 0

PPO: 0:0.073 1:-0.050 2:-0.000 3:-0.029 4:-0.048 5:0.112 6:0.187 7:-0.048

Reward terms, mean per network seat: dense +8.25, taken_out -29.73, place -12.50, idle -3.19, star_denied -2.50, total -39.66, idle windows 6.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 608753731  ended tick 1200

2/pierce P2 10 (k2 s0 L2 d1) | 6/shield P3 10 (k2 s0 L2 d1) | 4/shield P4 6 (k0 s0 L3 d0) | 3/cloak P1 18 (k0 s8 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 10 | -49.17 |
| 1 | 6 net 6 free | shield | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 3 | -59.88 |
| 2 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 18 | -72.00 |
| 3 | 3 net 3 locked | cloak | P1 | 18 | 0 | 8 | 1 | 2 | 0 | 3 | True | 0 | 23.53 |

Highlights:
- t168 star bot 3 (seat 3)
- t415 star bot 3 (seat 3)
- t481 died bot 6 (seat 1) lives left 2
- t481 kill bot 2 (seat 0) → bot 6 (seat 1)
- t551 star bot 3 (seat 3)
- t631 star bot 3 (seat 3)
- t747 star bot 3 (seat 3)
- t750 star bot 3 (seat 3)
- t789 died bot 3 (seat 3) lives left 2
- t789 kill bot 6 (seat 1) → bot 3 (seat 3)
- t829 died bot 2 (seat 0) lives left 2
- t829 kill bot 6 (seat 1) → bot 2 (seat 0)
- t962 star bot 3 (seat 3)
- t1042 star bot 3 (seat 3)
- t1076 died bot 3 (seat 3) lives left 1
- t1076 kill bot 2 (seat 0) → bot 3 (seat 3)

## Match 2  seed 1017437769  ended tick 1200

1/boost P4 13 (k1 s3 L2 d1) | 5/shield P1 21 (k3 s3 L3 d0) | 7/shield P3 13 (k1 s4 L1 d2) | 0/shield P2 21 (k1 s9 L0 d3)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 13 | 1 | 3 | 2 | 1 | 0 | 2 | True | 7 | -75.77 |
| 1 | 5 net 5 free | shield | P1 | 21 | 3 | 3 | 3 | 0 | 0 | 2 | True | 5 | 58.00 |
| 2 | 7 net 7 free | shield | P3 | 13 | 1 | 4 | 1 | 2 | 0 | 2 | True | 6 | -93.57 |
| 3 | 0 net 0 locked | shield | P2 | 21 | 1 | 9 | 0 | 3 | 0 | 0 | False | 2 | -48.46 |

Highlights:
- t170 star bot 0 (seat 3)
- t238 star bot 0 (seat 3)
- t259 star bot 0 (seat 3)
- t355 died bot 0 (seat 3) lives left 2
- t355 kill bot 1 (seat 0) → bot 0 (seat 3)
- t398 star bot 7 (seat 2)
- t464 star bot 7 (seat 2)
- t467 star bot 0 (seat 3)
- t502 star bot 0 (seat 3)
- t509 star bot 1 (seat 0)
- t670 died bot 7 (seat 2) lives left 2
- t670 kill bot 0 (seat 3) → bot 7 (seat 2)
- t939 died bot 7 (seat 2) lives left 1
- t939 kill bot 5 (seat 1) → bot 7 (seat 2)
- t1016 died bot 1 (seat 0) lives left 2
- t1016 kill bot 7 (seat 2) → bot 1 (seat 0)
- t1037 died bot 0 (seat 3) lives left 1
- t1037 kill bot 5 (seat 1) → bot 0 (seat 3)
- t1154 died bot 0 (seat 3) lives left 0
- t1154 kill bot 5 (seat 1) → bot 0 (seat 3)
- later star pickups omitted (kept the first 8)
