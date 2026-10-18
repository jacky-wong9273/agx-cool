# warm 3540 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 7.080e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 2 1 3 8 / 11 4 9 6 / 10 0 5 7

PPO: 0:0.030 1:0.081 2:0.136 3:0.202 4:0.266 5:0.093 6:0.106 7:0.122 8:0.065 9:0.050 10:-0.016 11:0.243

Reward terms, mean per network seat: dense +107.38, taken_out -6.62, place +0.00, idle -1.88, star_denied -1.86, wasted -3.28, total +93.74, idle windows 3.8, shots 75.2, wasted 65.7, self hits 0.33.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 863386148  ended tick 1200

2/pierce P2 36 (k2 s13 L2 d1) | 1/boost P4 17 (k1 s5 L2 d1) | 3/cloak P3 30 (k2 s11 L1 d2) | 8/shield P1 40 (k0 s18 L2 d1)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 pierce | pierce | P2 | 36 | 2 | 13 | 2 | 1 | 0 | 72 | 66 | 0 | 3 | True | 3 | 103.70 |
| 1 | 1 net 1 boost | boost | P4 | 17 | 1 | 5 | 2 | 1 | 0 | 53 | 48 | 0 | 2 | True | 14 | 22.94 |
| 2 | 3 net 3 cloak | cloak | P3 | 30 | 2 | 11 | 1 | 2 | 0 | 42 | 33 | 0 | 1 | True | 6 | 79.43 |
| 3 | 8 net 8 shield | shield | P1 | 40 | 0 | 18 | 2 | 1 | 0 | 99 | 92 | 0 | 2 | True | 1 | 147.39 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | +104.00 | +6.00 | -1.50 | -2.80 | +3.00 | -1.50 | -1.70 | +1.50 | -3.30 | +103.70 |
| 1 | 1 | +40.00 | +3.00 | -2.00 | -3.56 | -9.00 | -7.00 | -2.10 | +6.00 | -2.40 | +22.94 |
| 2 | 3 | +88.00 | +6.00 | -4.00 | -7.12 | -3.00 | -3.00 | -1.80 | +6.00 | -1.65 | +79.43 |
| 3 | 8 | +144.00 | +0.00 | -2.00 | -3.56 | +9.00 | -0.50 | -1.45 | +6.50 | -4.60 | +147.39 |

Highlights:
- t97 star bot 8 (seat 3)
- t135 star bot 8 (seat 3)
- t170 star bot 8 (seat 3)
- t218 star bot 8 (seat 3)
- t244 star bot 2 (seat 0)
- t252 star bot 8 (seat 3)
- t254 star bot 2 (seat 0)
- t289 star bot 2 (seat 0)
- t474 died bot 3 (seat 2) lives left 2
- t474 kill bot 2 (seat 0) → bot 3 (seat 2)
- t875 died bot 3 (seat 2) lives left 1
- t875 kill bot 2 (seat 0) → bot 3 (seat 2)
- t1066 died bot 8 (seat 3) lives left 2
- t1066 kill bot 1 (seat 1) → bot 8 (seat 3)
- t1087 died bot 1 (seat 1) lives left 2
- t1087 kill bot 3 (seat 2) → bot 1 (seat 1)
- t1160 died bot 2 (seat 0) lives left 2
- t1160 kill bot 3 (seat 2) → bot 2 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 57929917  ended tick 1200

11/cloak P4 10 (k0 s4 L1 d2) | 4/shield P1 66 (k4 s24 L3 d0) | 9/boost P3 27 (k1 s11 L1 d2) | 6/pierce P2 31 (k1 s13 L1 d2)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 11 net 11 cloak | cloak | P4 | 10 | 0 | 4 | 1 | 2 | 0 | 49 | 46 | 0 | 0 | False | 13 | 3.14 |
| 1 | 4 net 4 shield | shield | P1 | 66 | 4 | 24 | 3 | 0 | 0 | 106 | 88 | 0 | 1 | True | 1 | 211.20 |
| 2 | 9 net 9 boost | boost | P3 | 27 | 1 | 11 | 1 | 2 | 0 | 16 | 11 | 1 | 1 | True | 7 | 74.78 |
| 3 | 6 net 6 pierce | pierce | P2 | 31 | 1 | 13 | 1 | 2 | 0 | 113 | 103 | 0 | 1 | True | 0 | 97.28 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 11 | +32.00 | +0.00 | -3.00 | -5.66 | -9.00 | -6.50 | -2.40 | +0.00 | -2.30 | +3.14 |
| 1 | 4 | +192.00 | +12.00 | -1.00 | +0.00 | +9.00 | -0.50 | -1.40 | +5.50 | -4.40 | +211.20 |
| 2 | 9 | +88.00 | +3.00 | -4.00 | -7.12 | -3.00 | -3.50 | -2.05 | +4.00 | -0.55 | +74.78 |
| 3 | 6 | +104.00 | +3.00 | -4.00 | -7.12 | +3.00 | +0.00 | -1.95 | +5.50 | -5.15 | +97.28 |

Highlights:
- t71 star bot 9 (seat 2)
- t130 star bot 4 (seat 1)
- t144 star bot 6 (seat 3)
- t163 star bot 6 (seat 3)
- t173 star bot 4 (seat 1)
- t203 star bot 9 (seat 2)
- t229 star bot 9 (seat 2)
- t233 star bot 4 (seat 1)
- t361 died bot 9 (seat 2) lives left 2
- t361 kill bot 4 (seat 1) → bot 9 (seat 2)
- t544 died bot 6 (seat 3) lives left 2
- t544 kill bot 4 (seat 1) → bot 6 (seat 3)
- t941 died bot 11 (seat 0) lives left 2
- t941 kill bot 9 (seat 2) → bot 11 (seat 0)
- t1013 died bot 6 (seat 3) lives left 1
- t1013 kill bot 4 (seat 1) → bot 6 (seat 3)
- t1057 died bot 9 (seat 2) lives left 1
- t1057 kill bot 4 (seat 1) → bot 9 (seat 2)
- t1195 died bot 11 (seat 0) lives left 1
- t1195 kill bot 6 (seat 3) → bot 11 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 214885614  ended tick 1166

10/pierce P1 45 (k5 s14 L1 d2) | 0/shield P2 36 (k2 s15 L0 d3) | 5/boost P4 28 (k2 s11 L0 d3) | 7/cloak P3 31 (k1 s14 L0 d3)

m3 tally  kills=10 deaths=11 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P1 | 45 | 5 | 14 | 1 | 2 | 0 | 98 | 75 | 1 | 1 | True | 0 | 125.13 |
| 1 | 0 net 0 shield | shield | P2 | 36 | 2 | 15 | 0 | 3 | 0 | 95 | 82 | 1 | 0 | False | 0 | 107.26 |
| 2 | 5 net 5 boost | boost | P4 | 28 | 2 | 11 | 0 | 3 | 0 | 82 | 76 | 0 | 0 | False | 0 | 60.28 |
| 3 | 7 net 7 cloak | cloak | P3 | 31 | 1 | 14 | 0 | 3 | 1 | 78 | 68 | 1 | 0 | False | 0 | 92.30 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +112.00 | +15.00 | -4.00 | -7.12 | +9.00 | +0.00 | -2.00 | +6.00 | -3.75 | +125.13 |
| 1 | 0 | +120.00 | +6.00 | -4.50 | -11.34 | +3.00 | +0.00 | -1.80 | +0.00 | -4.10 | +107.26 |
| 2 | 5 | +88.00 | +6.00 | -5.00 | -14.22 | -9.00 | +0.00 | -1.70 | +0.00 | -3.80 | +60.28 |
| 3 | 7 | +112.00 | +3.00 | -4.50 | -9.80 | -3.00 | +0.00 | -2.00 | +0.00 | -3.40 | +92.30 |

Highlights:
- t54 star bot 5 (seat 2)
- t62 star bot 0 (seat 1)
- t105 star bot 5 (seat 2)
- t111 star bot 5 (seat 2)
- t117 star bot 10 (seat 0)
- t126 star bot 7 (seat 3)
- t155 star bot 10 (seat 0)
- t162 star bot 0 (seat 1)
- t223 died bot 10 (seat 0) lives left 2
- t223 kill bot 0 (seat 1) → bot 10 (seat 0)
- t302 died bot 7 (seat 3) lives left 2
- t302 kill bot 10 (seat 0) → bot 7 (seat 3)
- t405 died bot 0 (seat 1) lives left 2
- t405 kill bot 5 (seat 2) → bot 0 (seat 1)
- t443 died bot 5 (seat 2) lives left 2
- t443 kill bot 10 (seat 0) → bot 5 (seat 2)
- t660 died bot 5 (seat 2) lives left 1
- t660 kill bot 10 (seat 0) → bot 5 (seat 2)
- t679 died bot 0 (seat 1) lives left 1
- t679 kill bot 7 (seat 3) → bot 0 (seat 1)
- t792 died bot 10 (seat 0) lives left 1
- t792 kill bot 5 (seat 2) → bot 10 (seat 0)
- t811 died bot 7 (seat 3) lives left 1 (own_shell)
- t945 died bot 5 (seat 2) lives left 0
- t945 kill bot 0 (seat 1) → bot 5 (seat 2)
- t1089 died bot 0 (seat 1) lives left 0
- t1089 kill bot 10 (seat 0) → bot 0 (seat 1)
- t1166 died bot 7 (seat 3) lives left 0
- t1166 kill bot 10 (seat 0) → bot 7 (seat 3)
- later star pickups omitted (kept the first 8)
