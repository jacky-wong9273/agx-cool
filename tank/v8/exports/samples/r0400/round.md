# warm 400 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 8.000e-05. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 6 9 0 7 / 4 1 2 3 / 10 11 5 8

PPO: 0:0.104 1:0.170 2:-0.042 3:-0.036 4:0.079 5:0.084 6:0.092 7:-0.031 8:0.299 9:-0.020 10:0.070 11:-0.024

Reward terms, mean per network seat: dense +43.17, taken_out -7.72, place +0.00, idle -1.46, star_denied -0.70, wasted -3.67, total +29.61, idle windows 2.9, shots 87.1, wasted 73.4, self hits 0.67.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 984695560  ended tick 1200

6/pierce P2 17 (k1 s6 L1 d2) | 9/boost P4 14 (k0 s5 L2 d1) | 0/shield P1 17 (k1 s5 L2 d1) | 7/cloak P3 16 (k2 s3 L2 d1)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P2 | 17 | 1 | 6 | 1 | 2 | 0 | 96 | 81 | 0 | 2 | True | 6 | 40.68 |
| 1 | 9 net 9 boost | boost | P4 | 14 | 0 | 5 | 2 | 1 | 1 | 102 | 86 | 1 | 2 | True | 1 | 23.44 |
| 2 | 0 net 0 shield | shield | P1 | 17 | 1 | 5 | 2 | 1 | 0 | 83 | 67 | 0 | 2 | True | 3 | 40.39 |
| 3 | 7 net 7 cloak | cloak | P3 | 16 | 2 | 3 | 2 | 1 | 0 | 104 | 84 | 0 | 3 | True | 2 | 18.94 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +48.00 | +3.00 | -3.50 | -7.12 | +6.00 | -3.00 | -0.65 | +2.00 | -4.05 | +40.68 |
| 1 | 9 | +40.00 | +0.00 | -3.00 | -3.56 | -9.00 | -0.50 | -0.70 | +4.50 | -4.30 | +23.44 |
| 2 | 0 | +40.00 | +3.00 | -2.00 | -3.56 | +6.00 | -1.50 | -0.70 | +2.50 | -3.35 | +40.39 |
| 3 | 7 | +24.00 | +6.00 | -3.00 | -3.56 | -3.00 | -1.00 | -0.80 | +4.50 | -4.20 | +18.94 |

Highlights:
- t150 star bot 7 (seat 3)
- t243 died bot 9 (seat 1) lives left 2 (own_shell)
- t263 star bot 0 (seat 2)
- t308 star bot 0 (seat 2)
- t314 star bot 7 (seat 3)
- t336 star bot 0 (seat 2)
- t352 star bot 0 (seat 2)
- t428 star bot 6 (seat 0)
- t437 star bot 7 (seat 3)
- t474 died bot 6 (seat 0) lives left 2
- t474 kill bot 7 (seat 3) → bot 6 (seat 0)
- t704 died bot 0 (seat 2) lives left 2
- t704 kill bot 6 (seat 0) → bot 0 (seat 2)
- t893 died bot 6 (seat 0) lives left 1
- t893 kill bot 7 (seat 3) → bot 6 (seat 0)
- t915 died bot 7 (seat 3) lives left 2
- t915 kill bot 0 (seat 2) → bot 7 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 1005369229  ended tick 1200

4/shield P2 17 (k1 s6 L1 d2) | 1/boost P4 13 (k1 s5 L0 d3) | 2/pierce P1 28 (k4 s6 L2 d1) | 3/cloak P3 15 (k1 s5 L1 d2)

m2 tally  kills=7 deaths=8 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 shield | shield | P2 | 17 | 1 | 6 | 1 | 2 | 0 | 66 | 54 | 0 | 0 | False | 1 | 41.02 |
| 1 | 1 net 1 boost | boost | P4 | 13 | 1 | 5 | 0 | 3 | 0 | 66 | 59 | 0 | 0 | False | 4 | 11.27 |
| 2 | 2 net 2 pierce | pierce | P1 | 28 | 4 | 6 | 2 | 1 | 0 | 99 | 84 | 0 | 1 | True | 4 | 60.44 |
| 3 | 3 net 3 cloak | cloak | P3 | 15 | 1 | 5 | 1 | 2 | 1 | 88 | 75 | 1 | 3 | True | 4 | 27.78 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | +48.00 | +3.00 | -3.00 | -5.98 | +3.00 | -0.50 | -0.80 | +0.00 | -2.70 | +41.02 |
| 1 | 1 | +40.00 | +3.00 | -4.50 | -12.58 | -9.00 | -2.00 | -0.70 | +0.00 | -2.95 | +11.27 |
| 2 | 2 | +48.00 | +12.00 | -2.50 | -3.56 | +9.00 | -2.00 | -0.80 | +4.50 | -4.20 | +60.44 |
| 3 | 3 | +40.00 | +3.00 | -3.00 | -7.12 | -3.00 | -2.00 | -0.85 | +4.50 | -3.75 | +27.78 |

Highlights:
- t136 star bot 4 (seat 0)
- t174 star bot 4 (seat 0)
- t321 star bot 4 (seat 0)
- t359 died bot 1 (seat 1) lives left 2
- t359 kill bot 2 (seat 2) → bot 1 (seat 1)
- t362 star bot 2 (seat 2)
- t452 star bot 1 (seat 1)
- t551 star bot 2 (seat 2)
- t572 star bot 1 (seat 1)
- t593 star bot 3 (seat 3)
- t606 died bot 1 (seat 1) lives left 1
- t606 kill bot 2 (seat 2) → bot 1 (seat 1)
- t656 died bot 2 (seat 2) lives left 2
- t656 kill bot 1 (seat 1) → bot 2 (seat 2)
- t696 died bot 4 (seat 0) lives left 2
- t696 kill bot 2 (seat 2) → bot 4 (seat 0)
- t764 died bot 3 (seat 3) lives left 2
- t764 kill bot 4 (seat 0) → bot 3 (seat 3)
- t995 died bot 3 (seat 3) lives left 1 (own_shell)
- t1027 died bot 1 (seat 1) lives left 0
- t1027 kill bot 2 (seat 2) → bot 1 (seat 1)
- t1179 died bot 4 (seat 0) lives left 1
- t1179 kill bot 3 (seat 3) → bot 4 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 488187779  ended tick 1179

10/pierce P1 29 (k5 s7 L0 d3) | 11/cloak P3 14 (k2 s4 L0 d3) | 5/boost P2 16 (k2 s4 L1 d2) | 8/shield P4 6 (k0 s3 L0 d3)

m3 tally  kills=9 deaths=11 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P1 | 29 | 5 | 7 | 0 | 3 | 2 | 103 | 81 | 3 | 0 | False | 2 | 60.36 |
| 1 | 11 net 11 cloak | cloak | P3 | 14 | 2 | 4 | 0 | 3 | 0 | 77 | 68 | 0 | 0 | False | 2 | 15.24 |
| 2 | 5 net 5 boost | boost | P2 | 16 | 2 | 4 | 1 | 2 | 0 | 103 | 91 | 2 | 2 | True | 3 | 28.63 |
| 3 | 8 net 8 shield | shield | P4 | 6 | 0 | 3 | 0 | 3 | 0 | 58 | 51 | 1 | 0 | False | 3 | -12.81 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +56.00 | +15.00 | -4.50 | -9.54 | +9.00 | -1.00 | -0.55 | +0.00 | -4.05 | +60.36 |
| 1 | 11 | +32.00 | +6.00 | -4.50 | -10.16 | -3.00 | -1.00 | -0.70 | +0.00 | -3.40 | +15.24 |
| 2 | 5 | +32.00 | +6.00 | -4.00 | -7.12 | +3.00 | -1.50 | -0.70 | +5.50 | -4.55 | +28.63 |
| 3 | 8 | +24.00 | +0.00 | -4.50 | -18.76 | -9.00 | -1.50 | -0.50 | +0.00 | -2.55 | -12.81 |

Highlights:
- t195 star bot 11 (seat 1)
- t228 star bot 10 (seat 0)
- t261 star bot 10 (seat 0)
- t309 star bot 10 (seat 0)
- t323 died bot 8 (seat 3) lives left 2
- t323 kill bot 10 (seat 0) → bot 8 (seat 3)
- t407 died bot 10 (seat 0) lives left 2
- t407 kill bot 11 (seat 1) → bot 10 (seat 0)
- t430 star bot 11 (seat 1)
- t440 star bot 8 (seat 3)
- t454 died bot 11 (seat 1) lives left 2
- t454 kill bot 5 (seat 2) → bot 11 (seat 1)
- t461 star bot 5 (seat 2)
- t462 star bot 8 (seat 3)
- t465 died bot 8 (seat 3) lives left 1
- t465 kill bot 5 (seat 2) → bot 8 (seat 3)
- t511 died bot 5 (seat 2) lives left 2
- t511 kill bot 10 (seat 0) → bot 5 (seat 2)
- t718 died bot 8 (seat 3) lives left 0
- t718 kill bot 11 (seat 1) → bot 8 (seat 3)
- t728 died bot 10 (seat 0) lives left 1 (own_shell)
- t745 died bot 11 (seat 1) lives left 1
- t745 kill bot 10 (seat 0) → bot 11 (seat 1)
- t795 died bot 5 (seat 2) lives left 1
- t795 kill bot 10 (seat 0) → bot 5 (seat 2)
- t1148 died bot 11 (seat 1) lives left 0
- t1148 kill bot 10 (seat 0) → bot 11 (seat 1)
- t1179 died bot 10 (seat 0) lives left 0 (own_shell)
- later star pickups omitted (kept the first 8)
