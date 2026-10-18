# warm 240 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.800e-05. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 4 6 3 5 / 10 8 11 1 / 9 7 0 2

PPO: 0:-0.049 1:0.024 2:0.034 3:0.070 4:-0.079 5:0.040 6:0.074 7:-0.064 8:-0.199 9:0.085 10:-0.037 11:0.010

Reward terms, mean per network seat: dense +12.58, taken_out -5.56, place +0.00, idle -5.33, star_denied -0.17, wasted -3.83, total -2.31, idle windows 10.7, shots 87.3, wasted 76.7, self hits 0.42.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 491237734  ended tick 1200

4/shield P4 4 (k0 s0 L2 d1) | 6/pierce P3 9 (k1 s3 L0 d3) | 3/cloak P1 13 (k3 s1 L1 d2) | 5/boost P2 12 (k2 s1 L2 d1)

m1 tally  kills=6 deaths=7 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 shield | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 91 | 79 | 0 | 3 | True | 17 | -24.76 |
| 1 | 6 net 6 pierce | pierce | P3 | 9 | 1 | 3 | 0 | 3 | 0 | 56 | 46 | 0 | 0 | False | 5 | -2.90 |
| 2 | 3 net 3 cloak | cloak | P1 | 13 | 3 | 1 | 1 | 2 | 0 | 86 | 63 | 0 | 3 | True | 4 | 13.53 |
| 3 | 5 net 5 boost | boost | P2 | 12 | 2 | 1 | 2 | 1 | 1 | 105 | 90 | 1 | 2 | True | 7 | 5.74 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | +0.00 | +0.00 | -1.50 | -3.56 | -9.00 | -8.50 | -0.25 | +2.00 | -3.95 | -24.76 |
| 1 | 6 | +24.00 | +3.00 | -4.50 | -17.50 | -3.00 | -2.50 | -0.10 | +0.00 | -2.30 | -2.90 |
| 2 | 3 | +8.00 | +9.00 | -3.50 | -7.12 | +9.00 | -2.00 | -0.20 | +3.50 | -3.15 | +13.53 |
| 3 | 5 | +8.00 | +6.00 | -2.50 | -3.56 | +3.00 | -3.50 | -0.20 | +3.00 | -4.50 | +5.74 |

Highlights:
- t295 died bot 6 (seat 1) lives left 2
- t295 kill bot 5 (seat 3) → bot 6 (seat 1)
- t405 died bot 3 (seat 2) lives left 2
- t405 kill bot 6 (seat 1) → bot 3 (seat 2)
- t426 star bot 5 (seat 3)
- t431 star bot 6 (seat 1)
- t457 star bot 6 (seat 1)
- t481 died bot 4 (seat 0) lives left 2
- t481 kill bot 3 (seat 2) → bot 4 (seat 0)
- t566 star bot 6 (seat 1)
- t570 died bot 6 (seat 1) lives left 1
- t570 kill bot 3 (seat 2) → bot 6 (seat 1)
- t745 star bot 3 (seat 2)
- t781 died bot 6 (seat 1) lives left 0
- t781 kill bot 3 (seat 2) → bot 6 (seat 1)
- t833 died bot 5 (seat 3) lives left 2 (own_shell)
- t943 died bot 3 (seat 2) lives left 1
- t943 kill bot 5 (seat 3) → bot 3 (seat 2)

## Match 2  seed 721867096  ended tick 1200

10/pierce P1 12 (k2 s1 L2 d1) | 8/shield P3 9 (k1 s0 L3 d0) | 11/cloak P4 4 (k0 s0 L2 d1) | 1/boost P2 12 (k0 s4 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P1 | 12 | 2 | 1 | 2 | 1 | 0 | 98 | 82 | 0 | 3 | True | 13 | 3.14 |
| 1 | 8 net 8 shield | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 87 | 78 | 1 | 1 | True | 22 | -13.15 |
| 2 | 11 net 11 cloak | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 87 | 79 | 0 | 2 | True | 15 | -22.26 |
| 3 | 1 net 1 boost | boost | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 100 | 93 | 0 | 1 | True | 4 | 28.74 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +8.00 | +6.00 | -2.00 | -3.56 | +6.00 | -6.50 | -0.20 | -0.50 | -4.10 | +3.14 |
| 1 | 8 | +0.00 | +3.00 | -1.00 | +0.00 | -3.00 | -11.00 | -0.25 | +3.00 | -3.90 | -13.15 |
| 2 | 11 | +0.00 | +0.00 | -2.00 | -3.56 | -9.00 | -7.50 | -0.25 | +4.00 | -3.95 | -22.26 |
| 3 | 1 | +32.00 | +0.00 | -2.50 | -3.56 | +6.00 | -2.00 | -0.05 | +3.50 | -4.65 | +28.74 |

Highlights:
- t259 star bot 1 (seat 3)
- t316 star bot 1 (seat 3)
- t511 star bot 1 (seat 3)
- t581 star bot 1 (seat 3)
- t625 died bot 11 (seat 2) lives left 2
- t625 kill bot 10 (seat 0) → bot 11 (seat 2)
- t806 died bot 1 (seat 3) lives left 2
- t806 kill bot 10 (seat 0) → bot 1 (seat 3)
- t960 star bot 10 (seat 0)
- t1012 died bot 10 (seat 0) lives left 2
- t1012 kill bot 8 (seat 1) → bot 10 (seat 0)

## Match 3  seed 218282239  ended tick 1200

9/boost P4 4 (k0 s2 L0 d3) | 7/cloak P2 7 (k1 s1 L1 d2) | 0/shield P3 4 (k0 s0 L2 d1) | 2/pierce P1 20 (k4 s1 L3 d0)

m3 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 net 9 boost | boost | P4 | 4 | 0 | 2 | 0 | 3 | 0 | 77 | 71 | 2 | 0 | False | 10 | -17.66 |
| 1 | 7 net 7 cloak | cloak | P2 | 7 | 1 | 1 | 1 | 2 | 1 | 85 | 79 | 1 | 3 | True | 8 | -3.26 |
| 2 | 0 net 0 shield | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 91 | 85 | 0 | 3 | True | 13 | -20.01 |
| 3 | 2 net 2 pierce | pierce | P1 | 20 | 4 | 1 | 3 | 0 | 0 | 85 | 75 | 0 | 2 | True | 10 | 25.10 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +16.00 | +0.00 | -4.50 | -14.56 | -6.00 | -5.00 | -0.05 | +0.00 | -3.55 | -17.66 |
| 1 | 7 | +8.00 | +3.00 | -3.00 | -6.16 | +3.00 | -4.00 | -0.15 | +0.00 | -3.95 | -3.26 |
| 2 | 0 | +0.00 | +0.00 | -1.50 | -3.56 | -6.00 | -6.50 | -0.20 | +2.00 | -4.25 | -20.01 |
| 3 | 2 | +8.00 | +12.00 | -0.50 | +0.00 | +9.00 | -5.00 | -0.15 | +5.50 | -3.75 | +25.10 |

Highlights:
- t322 died bot 9 (seat 0) lives left 2
- t322 kill bot 2 (seat 3) → bot 9 (seat 0)
- t438 star bot 9 (seat 0)
- t462 star bot 7 (seat 1)
- t571 died bot 7 (seat 1) lives left 2
- t571 kill bot 2 (seat 3) → bot 7 (seat 1)
- t595 star bot 9 (seat 0)
- t607 died bot 9 (seat 0) lives left 1
- t607 kill bot 2 (seat 3) → bot 9 (seat 0)
- t928 died bot 9 (seat 0) lives left 0
- t928 kill bot 2 (seat 3) → bot 9 (seat 0)
- t1067 star bot 2 (seat 3)
- t1095 died bot 0 (seat 2) lives left 2
- t1095 kill bot 7 (seat 1) → bot 0 (seat 2)
- t1170 died bot 7 (seat 1) lives left 1 (own_shell)
