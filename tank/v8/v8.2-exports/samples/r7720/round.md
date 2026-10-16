# Round 7720 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.106e-04. entropy 0.0031.

Partition: 5 4 7 6 / 2 1 0 3

PPO: 0:0.021 1:-0.099 2:0.062 3:-0.128 4:0.006 5:-0.201 6:0.042 7:-0.398

Reward terms, mean per network seat: dense +7.31, taken_out -36.34, place -12.50, idle -2.38, star_denied -2.25, total -46.15, idle windows 4.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 8715574  ended tick 1200

5/shield P2 14 (k2 s1 L3 d0) | 4/shield P3 12 (k0 s5 L1 d2) | 7/shield P1 21 (k3 s4 L2 d1) | 6/shield P4 12 (k0 s5 L1 d2)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 14 | 2 | 1 | 3 | 0 | 0 | 1 | True | 7 | 0.00 |
| 1 | 4 net 4 free | shield | P3 | 12 | 0 | 5 | 1 | 2 | 0 | 2 | True | 2 | -99.97 |
| 2 | 7 net 7 free | shield | P1 | 21 | 3 | 4 | 2 | 1 | 0 | 3 | True | 2 | 52.63 |
| 3 | 6 net 6 free | shield | P4 | 12 | 0 | 5 | 1 | 2 | 0 | 1 | True | 1 | -131.60 |

Highlights:
- t342 died bot 6 (seat 3) lives left 2
- t342 kill bot 7 (seat 2) → bot 6 (seat 3)
- t389 star bot 5 (seat 0)
- t411 star bot 4 (seat 1)
- t464 star bot 7 (seat 2)
- t490 died bot 6 (seat 3) lives left 1
- t490 kill bot 7 (seat 2) → bot 6 (seat 3)
- t515 star bot 4 (seat 1)
- t544 star bot 4 (seat 1)
- t600 star bot 6 (seat 3)
- t631 died bot 4 (seat 1) lives left 2
- t631 kill bot 5 (seat 0) → bot 4 (seat 1)
- t735 star bot 6 (seat 3)
- t750 star bot 6 (seat 3)
- t983 died bot 4 (seat 1) lives left 1
- t983 kill bot 7 (seat 2) → bot 4 (seat 1)
- t1097 died bot 7 (seat 2) lives left 2
- t1097 kill bot 5 (seat 0) → bot 7 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 292540573  ended tick 1200

2/pierce P2 11 (k1 s2 L2 d1) | 1/boost P3 9 (k1 s0 L3 d0) | 0/shield P1 19 (k3 s3 L2 d1) | 3/cloak P4 8 (k0 s4 L0 d3)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 3 | True | 2 | -28.83 |
| 1 | 1 net 1 locked | boost | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 23 | -51.25 |
| 2 | 0 net 0 locked | shield | P1 | 19 | 3 | 3 | 2 | 1 | 0 | 1 | True | 1 | 24.70 |
| 3 | 3 net 3 locked | cloak | P4 | 8 | 0 | 4 | 0 | 3 | 0 | 0 | False | 0 | -134.90 |

Highlights:
- t114 star bot 0 (seat 2)
- t231 star bot 0 (seat 2)
- t352 star bot 0 (seat 2)
- t385 star bot 3 (seat 3)
- t473 died bot 3 (seat 3) lives left 2
- t473 kill bot 0 (seat 2) → bot 3 (seat 3)
- t597 star bot 3 (seat 3)
- t621 died bot 0 (seat 2) lives left 2
- t621 kill bot 2 (seat 0) → bot 0 (seat 2)
- t726 died bot 2 (seat 0) lives left 2
- t726 kill bot 0 (seat 2) → bot 2 (seat 0)
- t862 star bot 2 (seat 0)
- t876 died bot 3 (seat 3) lives left 1
- t876 kill bot 1 (seat 1) → bot 3 (seat 3)
- t939 star bot 2 (seat 0)
- t969 star bot 3 (seat 3)
- t1055 died bot 3 (seat 3) lives left 0
- t1055 kill bot 0 (seat 2) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)
