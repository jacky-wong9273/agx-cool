# warm 1680 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 3.360e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 8 11 1 10 / 6 9 7 0 / 3 4 2 5

PPO: 0:0.096 1:0.063 2:-0.015 3:0.071 4:0.091 5:0.071 6:0.219 7:0.288 8:-0.009 9:0.119 10:-0.111 11:0.093

Reward terms, mean per network seat: dense +100.83, taken_out -8.78, place +0.00, idle -0.29, star_denied -1.65, wasted -3.21, total +86.90, idle windows 0.6, shots 77.6, wasted 64.2, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 196715355  ended tick 1200

8/shield P1 45 (k3 s18 L0 d3) | 11/cloak P3 24 (k0 s12 L0 d3) | 1/boost P2 43 (k3 s16 L1 d2) | 10/pierce P4 20 (k4 s3 L1 d2)

m1 tally  kills=10 deaths=10 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 8 net 8 shield | shield | P1 | 45 | 3 | 18 | 0 | 3 | 0 | 98 | 77 | 1 | 0 | False | 1 | 140.73 |
| 1 | 11 net 11 cloak | cloak | P3 | 24 | 0 | 12 | 0 | 3 | 0 | 36 | 30 | 0 | 0 | False | 0 | 70.46 |
| 2 | 1 net 1 boost | boost | P2 | 43 | 3 | 16 | 1 | 2 | 0 | 92 | 75 | 0 | 2 | True | 0 | 128.48 |
| 3 | 10 net 10 pierce | pierce | P4 | 20 | 4 | 3 | 1 | 2 | 0 | 80 | 61 | 0 | 2 | True | 0 | 15.03 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 8 | +144.00 | +9.00 | -5.00 | -10.42 | +9.00 | -0.50 | -1.50 | +0.00 | -3.85 | +140.73 |
| 1 | 11 | +96.00 | +0.00 | -6.50 | -13.04 | -3.00 | +0.00 | -1.50 | +0.00 | -1.50 | +70.46 |
| 2 | 1 | +128.00 | +9.00 | -4.50 | -7.12 | +3.00 | +0.00 | -1.65 | +5.50 | -3.75 | +128.48 |
| 3 | 10 | +24.00 | +12.00 | -4.00 | -7.12 | -9.00 | +0.00 | -2.30 | +4.50 | -3.05 | +15.03 |

Highlights:
- t88 star bot 8 (seat 0)
- t118 star bot 1 (seat 2)
- t122 died bot 8 (seat 0) lives left 2
- t122 kill bot 10 (seat 3) → bot 8 (seat 0)
- t134 star bot 1 (seat 2)
- t136 star bot 10 (seat 3)
- t153 star bot 1 (seat 2)
- t173 star bot 11 (seat 1)
- t193 star bot 11 (seat 1)
- t200 star bot 8 (seat 0)
- t300 died bot 1 (seat 2) lives left 2
- t300 kill bot 8 (seat 0) → bot 1 (seat 2)
- t414 died bot 11 (seat 1) lives left 2
- t414 kill bot 8 (seat 0) → bot 11 (seat 1)
- t467 died bot 10 (seat 3) lives left 2
- t467 kill bot 1 (seat 2) → bot 10 (seat 3)
- t700 died bot 11 (seat 1) lives left 1
- t700 kill bot 10 (seat 3) → bot 11 (seat 1)
- t761 died bot 1 (seat 2) lives left 1
- t761 kill bot 8 (seat 0) → bot 1 (seat 2)
- t873 died bot 10 (seat 3) lives left 1
- t873 kill bot 1 (seat 2) → bot 10 (seat 3)
- t916 died bot 8 (seat 0) lives left 1
- t916 kill bot 1 (seat 2) → bot 8 (seat 0)
- t1004 died bot 11 (seat 1) lives left 0
- t1004 kill bot 10 (seat 3) → bot 11 (seat 1)
- t1135 died bot 8 (seat 0) lives left 0
- t1135 kill bot 10 (seat 3) → bot 8 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 810885757  ended tick 1200

6/pierce P3 19 (k3 s5 L0 d3) | 9/boost P2 32 (k0 s13 L3 d0) | 7/cloak P4 17 (k1 s7 L0 d3) | 0/shield P1 55 (k3 s21 L2 d1)

m2 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P3 | 19 | 3 | 5 | 0 | 3 | 0 | 61 | 50 | 1 | 0 | False | 1 | 17.31 |
| 1 | 9 net 9 boost | boost | P2 | 32 | 0 | 13 | 3 | 0 | 0 | 106 | 97 | 0 | 2 | True | 1 | 104.50 |
| 2 | 7 net 7 cloak | cloak | P4 | 17 | 1 | 7 | 0 | 3 | 0 | 24 | 21 | 0 | 0 | False | 1 | 24.98 |
| 3 | 0 net 0 shield | shield | P1 | 55 | 3 | 21 | 2 | 1 | 0 | 102 | 88 | 0 | 3 | True | 0 | 178.29 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +40.00 | +9.00 | -5.00 | -19.44 | -3.00 | -0.50 | -1.25 | +0.00 | -2.50 | +17.31 |
| 1 | 9 | +104.00 | +0.00 | -1.50 | +0.00 | +3.00 | -0.50 | -1.65 | +6.00 | -4.85 | +104.50 |
| 2 | 7 | +56.00 | +3.00 | -5.00 | -17.02 | -9.00 | -0.50 | -1.45 | +0.00 | -1.05 | +24.98 |
| 3 | 0 | +168.00 | +9.00 | -3.50 | -3.56 | +9.00 | +0.00 | -1.25 | +5.00 | -4.40 | +178.29 |

Highlights:
- t57 star bot 0 (seat 3)
- t78 star bot 6 (seat 0)
- t119 star bot 0 (seat 3)
- t129 star bot 0 (seat 3)
- t150 star bot 0 (seat 3)
- t158 star bot 9 (seat 1)
- t164 star bot 7 (seat 2)
- t167 star bot 9 (seat 1)
- t233 died bot 7 (seat 2) lives left 2
- t233 kill bot 6 (seat 0) → bot 7 (seat 2)
- t270 died bot 6 (seat 0) lives left 2
- t270 kill bot 0 (seat 3) → bot 6 (seat 0)
- t404 died bot 0 (seat 3) lives left 2
- t404 kill bot 6 (seat 0) → bot 0 (seat 3)
- t536 died bot 6 (seat 0) lives left 1
- t536 kill bot 0 (seat 3) → bot 6 (seat 0)
- t613 died bot 7 (seat 2) lives left 1
- t613 kill bot 6 (seat 0) → bot 7 (seat 2)
- t684 died bot 6 (seat 0) lives left 0
- t684 kill bot 7 (seat 2) → bot 6 (seat 0)
- t805 died bot 7 (seat 2) lives left 0
- t805 kill bot 0 (seat 3) → bot 7 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 3  seed 3713902  ended tick 1200

3/cloak P4 19 (k1 s8 L0 d3) | 4/shield P1 45 (k1 s19 L2 d1) | 2/pierce P3 27 (k3 s8 L1 d2) | 5/boost P2 36 (k2 s14 L1 d2)

m3 tally  kills=7 deaths=8 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 cloak | cloak | P4 | 19 | 1 | 8 | 0 | 3 | 0 | 76 | 63 | 0 | 0 | False | 1 | 37.32 |
| 1 | 4 net 4 shield | shield | P1 | 45 | 1 | 19 | 2 | 1 | 0 | 52 | 37 | 0 | 1 | True | 1 | 160.59 |
| 2 | 2 net 2 pierce | pierce | P3 | 27 | 3 | 8 | 1 | 2 | 1 | 100 | 84 | 1 | 3 | True | 0 | 55.87 |
| 3 | 5 net 5 boost | boost | P2 | 36 | 2 | 14 | 1 | 2 | 0 | 104 | 88 | 0 | 2 | True | 1 | 109.23 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 3 | +64.00 | +3.00 | -4.50 | -10.58 | -9.00 | -0.50 | -1.95 | +0.00 | -3.15 | +37.32 |
| 1 | 4 | +152.00 | +3.00 | -2.50 | -3.56 | +9.00 | -0.50 | -1.50 | +6.50 | -1.85 | +160.59 |
| 2 | 2 | +64.00 | +9.00 | -3.00 | -6.38 | -3.00 | +0.00 | -2.05 | +1.50 | -4.20 | +55.87 |
| 3 | 5 | +112.00 | +6.00 | -3.50 | -7.12 | +3.00 | -0.50 | -1.75 | +5.50 | -4.40 | +109.23 |

Highlights:
- t59 star bot 2 (seat 2)
- t79 star bot 2 (seat 2)
- t85 star bot 5 (seat 3)
- t106 star bot 5 (seat 3)
- t109 star bot 3 (seat 0)
- t119 star bot 4 (seat 1)
- t158 star bot 4 (seat 1)
- t159 star bot 5 (seat 3)
- t305 died bot 3 (seat 0) lives left 2
- t305 kill bot 5 (seat 3) → bot 3 (seat 0)
- t452 died bot 5 (seat 3) lives left 2
- t452 kill bot 3 (seat 0) → bot 5 (seat 3)
- t635 died bot 3 (seat 0) lives left 1
- t635 kill bot 4 (seat 1) → bot 3 (seat 0)
- t650 died bot 4 (seat 1) lives left 2
- t650 kill bot 2 (seat 2) → bot 4 (seat 1)
- t754 died bot 2 (seat 2) lives left 2
- t754 kill bot 5 (seat 3) → bot 2 (seat 2)
- t889 died bot 5 (seat 3) lives left 1
- t889 kill bot 2 (seat 2) → bot 5 (seat 3)
- t1127 died bot 3 (seat 0) lives left 0
- t1127 kill bot 2 (seat 2) → bot 3 (seat 0)
- t1159 died bot 2 (seat 2) lives left 1 (own_shell)
- later star pickups omitted (kept the first 8)
