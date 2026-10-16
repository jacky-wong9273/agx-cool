# Round 6960 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.901e-04. entropy 0.0037.

Partition: 6 2 4 1 / 0 7 3 5

PPO: 0:-0.058 1:-0.037 2:0.050 3:-0.099 4:-0.090 5:0.074 6:-0.222 7:-0.018

Reward terms, mean per network seat: dense +5.56, taken_out -15.10, place -12.50, idle -3.38, star_denied -1.78, total -27.19, idle windows 6.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 804660333  ended tick 1200

6/shield P1 19 (k1 s6 L2 d1) | 2/pierce P4 4 (k0 s0 L2 d1) | 4/shield P2 10 (k2 s0 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 19 | 1 | 6 | 2 | 1 | 0 | 3 | True | 1 | 53.39 |
| 1 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 6 | -67.71 |
| 2 | 4 net 4 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 1 | True | 6 | -29.43 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 21 | -53.00 |

Highlights:
- t275 star bot 6 (seat 0)
- t310 star bot 6 (seat 0)
- t470 star bot 6 (seat 0)
- t737 star bot 6 (seat 0)
- t750 star bot 6 (seat 0)
- t794 died bot 4 (seat 2) lives left 2
- t794 kill bot 6 (seat 0) → bot 4 (seat 2)
- t1002 star bot 6 (seat 0)
- t1091 died bot 6 (seat 0) lives left 2
- t1091 kill bot 4 (seat 2) → bot 6 (seat 0)
- t1182 died bot 2 (seat 1) lives left 2
- t1182 kill bot 4 (seat 2) → bot 2 (seat 1)

## Match 2  seed 464423402  ended tick 1200

0/shield P3 9 (k1 s2 L1 d2) | 7/shield P2 17 (k3 s2 L2 d1) | 3/cloak P4 6 (k0 s0 L3 d0) | 5/shield P1 22 (k0 s9 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 9 | 1 | 2 | 1 | 2 | 0 | 3 | True | 10 | -78.19 |
| 1 | 7 net 7 free | shield | P2 | 17 | 3 | 2 | 2 | 1 | 0 | 0 | False | 1 | 6.08 |
| 2 | 3 net 3 locked | cloak | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 6 | -67.25 |
| 3 | 5 net 5 free | shield | P1 | 22 | 0 | 9 | 2 | 1 | 0 | 1 | True | 3 | 18.56 |

Highlights:
- t322 died bot 5 (seat 3) lives left 2
- t322 kill bot 7 (seat 1) → bot 5 (seat 3)
- t543 star bot 5 (seat 3)
- t554 star bot 5 (seat 3)
- t589 star bot 0 (seat 0)
- t602 star bot 0 (seat 0)
- t651 star bot 5 (seat 3)
- t750 star bot 5 (seat 3)
- t803 died bot 0 (seat 0) lives left 2
- t803 kill bot 7 (seat 1) → bot 0 (seat 0)
- t805 star bot 5 (seat 3)
- t854 star bot 5 (seat 3)
- t1129 died bot 0 (seat 0) lives left 1
- t1129 kill bot 7 (seat 1) → bot 0 (seat 0)
- t1177 died bot 7 (seat 1) lives left 2
- t1177 kill bot 0 (seat 0) → bot 7 (seat 1)
- later star pickups omitted (kept the first 8)
