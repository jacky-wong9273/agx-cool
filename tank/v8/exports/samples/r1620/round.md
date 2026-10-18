# warm 1620 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 3.240e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 5 6 7 4 / 9 8 10 3 / 1 0 2 11

PPO: 0:0.065 1:0.041 2:0.034 3:0.106 4:0.120 5:0.098 6:0.008 7:0.104 8:0.049 9:0.401 10:0.034 11:-0.006

Reward terms, mean per network seat: dense +105.17, taken_out -8.54, place +0.00, idle -0.33, star_denied -1.75, wasted -3.36, total +91.18, idle windows 0.7, shots 77.6, wasted 67.2, self hits 0.50.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 490573649  ended tick 1200

5/boost P1 57 (k5 s20 L1 d2) | 6/pierce P2 40 (k4 s14 L0 d3) | 7/cloak P4 19 (k1 s8 L0 d3) | 4/shield P3 26 (k0 s12 L1 d2)

m1 tally  kills=10 deaths=10 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 boost | boost | P1 | 57 | 5 | 20 | 1 | 2 | 0 | 102 | 86 | 1 | 3 | True | 1 | 172.88 |
| 1 | 6 net 6 pierce | pierce | P2 | 40 | 4 | 14 | 0 | 3 | 0 | 104 | 84 | 1 | 0 | False | 0 | 106.96 |
| 2 | 7 net 7 cloak | cloak | P4 | 19 | 1 | 8 | 0 | 3 | 0 | 32 | 29 | 0 | 0 | False | 1 | 32.81 |
| 3 | 4 net 4 shield | shield | P3 | 26 | 0 | 12 | 1 | 2 | 0 | 66 | 54 | 1 | 1 | True | 0 | 81.58 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +160.00 | +15.00 | -3.00 | -7.12 | +9.00 | -0.50 | -1.70 | +5.50 | -4.30 | +172.88 |
| 1 | 6 | +112.00 | +12.00 | -4.50 | -9.34 | +3.00 | +0.00 | -2.00 | +0.00 | -4.20 | +106.96 |
| 2 | 7 | +64.00 | +3.00 | -4.50 | -17.44 | -9.00 | -0.50 | -1.30 | +0.00 | -1.45 | +32.81 |
| 3 | 4 | +96.00 | +0.00 | -4.00 | -7.12 | -3.00 | +0.00 | -2.10 | +4.50 | -2.70 | +81.58 |

Highlights:
- t61 star bot 4 (seat 3)
- t65 star bot 6 (seat 1)
- t83 star bot 5 (seat 0)
- t87 star bot 4 (seat 3)
- t105 star bot 4 (seat 3)
- t120 star bot 6 (seat 1)
- t156 star bot 7 (seat 2)
- t157 star bot 6 (seat 1)
- t216 died bot 7 (seat 2) lives left 2
- t216 kill bot 6 (seat 1) → bot 7 (seat 2)
- t281 died bot 6 (seat 1) lives left 2
- t281 kill bot 5 (seat 0) → bot 6 (seat 1)
- t334 died bot 4 (seat 3) lives left 2
- t334 kill bot 7 (seat 2) → bot 4 (seat 3)
- t433 died bot 7 (seat 2) lives left 1
- t433 kill bot 6 (seat 1) → bot 7 (seat 2)
- t617 died bot 5 (seat 0) lives left 2
- t617 kill bot 6 (seat 1) → bot 5 (seat 0)
- t784 died bot 7 (seat 2) lives left 0
- t784 kill bot 5 (seat 0) → bot 7 (seat 2)
- t843 died bot 4 (seat 3) lives left 1
- t843 kill bot 5 (seat 0) → bot 4 (seat 3)
- t993 died bot 6 (seat 1) lives left 1
- t993 kill bot 5 (seat 0) → bot 6 (seat 1)
- t1046 died bot 5 (seat 0) lives left 1
- t1046 kill bot 6 (seat 1) → bot 5 (seat 0)
- t1189 died bot 6 (seat 1) lives left 0
- t1189 kill bot 5 (seat 0) → bot 6 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 795254541  ended tick 1200

9/boost P3 32 (k2 s12 L1 d2) | 8/shield P2 41 (k1 s18 L1 d2) | 10/pierce P4 17 (k1 s6 L1 d2) | 3/cloak P1 41 (k3 s15 L1 d2)

m2 tally  kills=7 deaths=8 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 net 9 boost | boost | P3 | 32 | 2 | 12 | 1 | 2 | 0 | 101 | 91 | 0 | 0 | False | 0 | 83.70 |
| 1 | 8 net 8 shield | shield | P2 | 41 | 1 | 18 | 1 | 2 | 0 | 104 | 90 | 0 | 1 | True | 0 | 140.23 |
| 2 | 10 net 10 pierce | pierce | P4 | 17 | 1 | 6 | 1 | 2 | 1 | 69 | 63 | 1 | 1 | True | 0 | 28.48 |
| 3 | 3 net 3 cloak | cloak | P1 | 41 | 3 | 15 | 1 | 2 | 0 | 70 | 58 | 1 | 3 | True | 1 | 125.68 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +96.00 | +6.00 | -3.00 | -5.80 | -3.00 | +0.00 | -1.95 | +0.00 | -4.55 | +83.70 |
| 1 | 8 | +144.00 | +3.00 | -4.00 | -7.12 | +6.00 | +0.00 | -1.65 | +4.50 | -4.50 | +140.23 |
| 2 | 10 | +48.00 | +3.00 | -4.00 | -7.12 | -9.00 | +0.00 | -2.25 | +3.00 | -3.15 | +28.48 |
| 3 | 3 | +120.00 | +9.00 | -3.00 | -7.12 | +6.00 | -0.50 | -1.80 | +6.00 | -2.90 | +125.68 |

Highlights:
- t71 star bot 9 (seat 0)
- t75 star bot 8 (seat 1)
- t107 star bot 3 (seat 3)
- t131 star bot 8 (seat 1)
- t135 star bot 10 (seat 2)
- t156 star bot 8 (seat 1)
- t170 star bot 9 (seat 0)
- t185 star bot 8 (seat 1)
- t465 died bot 9 (seat 0) lives left 2
- t465 kill bot 3 (seat 3) → bot 9 (seat 0)
- t547 died bot 3 (seat 3) lives left 2
- t547 kill bot 8 (seat 1) → bot 3 (seat 3)
- t649 died bot 8 (seat 1) lives left 2
- t649 kill bot 9 (seat 0) → bot 8 (seat 1)
- t759 died bot 10 (seat 2) lives left 2
- t759 kill bot 3 (seat 3) → bot 10 (seat 2)
- t948 died bot 3 (seat 3) lives left 1
- t948 kill bot 9 (seat 0) → bot 3 (seat 3)
- t1044 died bot 8 (seat 1) lives left 1
- t1044 kill bot 10 (seat 2) → bot 8 (seat 1)
- t1103 died bot 10 (seat 2) lives left 1 (own_shell)
- t1188 died bot 9 (seat 0) lives left 1
- t1188 kill bot 3 (seat 3) → bot 9 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 392150153  ended tick 1200

1/boost P2 31 (k1 s13 L1 d2) | 0/shield P1 35 (k5 s9 L1 d2) | 2/pierce P4 24 (k0 s11 L1 d2) | 11/cloak P3 29 (k3 s10 L0 d3)

m3 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 boost | boost | P2 | 31 | 1 | 13 | 1 | 2 | 0 | 81 | 77 | 0 | 3 | True | 1 | 100.53 |
| 1 | 0 net 0 shield | shield | P1 | 35 | 5 | 9 | 1 | 2 | 0 | 91 | 77 | 0 | 3 | True | 2 | 85.83 |
| 2 | 2 net 2 pierce | pierce | P4 | 24 | 0 | 11 | 1 | 2 | 0 | 48 | 42 | 1 | 1 | True | 1 | 70.68 |
| 3 | 11 net 11 cloak | cloak | P3 | 29 | 3 | 10 | 0 | 3 | 0 | 63 | 56 | 0 | 0 | False | 1 | 64.80 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | +104.00 | +3.00 | -3.00 | -7.12 | +3.00 | -0.50 | -1.50 | +6.50 | -3.85 | +100.53 |
| 1 | 0 | +72.00 | +15.00 | -3.00 | -7.12 | +9.00 | -1.00 | -1.70 | +6.50 | -3.85 | +85.83 |
| 2 | 2 | +88.00 | +0.00 | -4.00 | -7.12 | -9.00 | -0.50 | -1.60 | +7.00 | -2.10 | +70.68 |
| 3 | 11 | +80.00 | +9.00 | -4.50 | -13.00 | -3.00 | -0.50 | -1.40 | +1.00 | -2.80 | +64.80 |

Highlights:
- t99 star bot 1 (seat 0)
- t109 star bot 11 (seat 3)
- t120 star bot 2 (seat 2)
- t197 star bot 1 (seat 0)
- t227 star bot 2 (seat 2)
- t265 star bot 11 (seat 3)
- t289 died bot 11 (seat 3) lives left 2
- t289 kill bot 0 (seat 1) → bot 11 (seat 3)
- t296 star bot 0 (seat 1)
- t305 star bot 0 (seat 1)
- t424 died bot 2 (seat 2) lives left 2
- t424 kill bot 0 (seat 1) → bot 2 (seat 2)
- t500 died bot 1 (seat 0) lives left 2
- t500 kill bot 0 (seat 1) → bot 1 (seat 0)
- t547 died bot 0 (seat 1) lives left 2
- t547 kill bot 11 (seat 3) → bot 0 (seat 1)
- t675 died bot 11 (seat 3) lives left 1
- t675 kill bot 0 (seat 1) → bot 11 (seat 3)
- t856 died bot 1 (seat 0) lives left 1
- t856 kill bot 0 (seat 1) → bot 1 (seat 0)
- t879 died bot 2 (seat 2) lives left 1
- t879 kill bot 11 (seat 3) → bot 2 (seat 2)
- t892 died bot 0 (seat 1) lives left 1
- t892 kill bot 11 (seat 3) → bot 0 (seat 1)
- t1006 died bot 11 (seat 3) lives left 0
- t1006 kill bot 1 (seat 0) → bot 11 (seat 3)
- later star pickups omitted (kept the first 8)
