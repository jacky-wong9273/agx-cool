# warm 1560 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 3.120e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 5 8 11 6 / 4 3 2 9 / 1 0 7 10

PPO: 0:-0.001 1:0.085 2:0.214 3:0.141 4:0.140 5:0.122 6:0.151 7:0.178 8:0.265 9:0.098 10:0.142 11:0.125

Reward terms, mean per network seat: dense +105.62, taken_out -6.67, place +0.00, idle -1.21, star_denied -1.74, wasted -3.65, total +92.36, idle windows 2.4, shots 82.5, wasted 73.1, self hits 0.08.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 706081663  ended tick 1200

5/boost P1 53 (k1 s23 L2 d1) | 8/shield P2 30 (k2 s9 L3 d0) | 11/cloak P4 17 (k1 s7 L0 d3) | 6/pierce P3 23 (k1 s8 L2 d1)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 boost | boost | P1 | 53 | 1 | 23 | 2 | 1 | 0 | 104 | 95 | 0 | 1 | True | 1 | 190.49 |
| 1 | 8 net 8 shield | shield | P2 | 30 | 2 | 9 | 3 | 0 | 0 | 103 | 91 | 0 | 1 | True | 1 | 79.55 |
| 2 | 11 net 11 cloak | cloak | P4 | 17 | 1 | 7 | 0 | 3 | 0 | 76 | 69 | 1 | 0 | False | 1 | 27.20 |
| 3 | 6 net 6 pierce | pierce | P3 | 23 | 1 | 8 | 2 | 1 | 0 | 102 | 95 | 0 | 1 | True | 1 | 57.24 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +184.00 | +3.00 | -2.50 | -3.56 | +9.00 | -0.50 | -1.20 | +7.00 | -4.75 | +190.49 |
| 1 | 8 | +72.00 | +6.00 | -1.00 | +0.00 | +3.00 | -0.50 | -1.90 | +6.50 | -4.55 | +79.55 |
| 2 | 11 | +56.00 | +3.00 | -4.50 | -13.90 | -9.00 | -0.50 | -1.45 | +1.00 | -3.45 | +27.20 |
| 3 | 6 | +64.00 | +3.00 | -2.50 | -3.56 | -3.00 | -0.50 | -1.95 | +6.50 | -4.75 | +57.24 |

Highlights:
- t118 star bot 5 (seat 0)
- t167 star bot 8 (seat 1)
- t204 star bot 8 (seat 1)
- t232 star bot 5 (seat 0)
- t233 star bot 8 (seat 1)
- t252 star bot 5 (seat 0)
- t263 star bot 5 (seat 0)
- t316 star bot 5 (seat 0)
- t481 died bot 6 (seat 3) lives left 2
- t481 kill bot 11 (seat 2) → bot 6 (seat 3)
- t510 died bot 11 (seat 2) lives left 2
- t510 kill bot 8 (seat 1) → bot 11 (seat 2)
- t655 died bot 11 (seat 2) lives left 1
- t655 kill bot 5 (seat 0) → bot 11 (seat 2)
- t896 died bot 5 (seat 0) lives left 2
- t896 kill bot 8 (seat 1) → bot 5 (seat 0)
- t961 died bot 11 (seat 2) lives left 0
- t961 kill bot 6 (seat 3) → bot 11 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 979783021  ended tick 1200

4/shield P2 39 (k3 s13 L2 d1) | 3/cloak P1 39 (k3 s13 L2 d1) | 2/pierce P3 23 (k1 s10 L0 d3) | 9/boost P4 21 (k1 s9 L0 d3)

m2 tally  kills=8 deaths=8 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 shield | shield | P2 | 39 | 3 | 13 | 2 | 1 | 0 | 84 | 70 | 0 | 1 | True | 6 | 111.84 |
| 1 | 3 net 3 cloak | cloak | P1 | 39 | 3 | 13 | 2 | 1 | 0 | 97 | 82 | 0 | 1 | True | 5 | 111.74 |
| 2 | 2 net 2 pierce | pierce | P3 | 23 | 1 | 10 | 0 | 3 | 0 | 20 | 16 | 0 | 0 | False | 3 | 58.68 |
| 3 | 9 net 9 boost | boost | P4 | 21 | 1 | 9 | 0 | 3 | 0 | 97 | 90 | 0 | 0 | False | 9 | 41.23 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | +104.00 | +9.00 | -2.50 | -3.56 | +6.00 | -3.00 | -1.60 | +7.00 | -3.50 | +111.84 |
| 1 | 3 | +104.00 | +9.00 | -2.50 | -3.56 | +6.00 | -2.50 | -1.60 | +7.00 | -4.10 | +111.74 |
| 2 | 2 | +80.00 | +3.00 | -4.50 | -14.22 | -3.00 | -1.50 | -1.30 | +1.00 | -0.80 | +58.68 |
| 3 | 9 | +72.00 | +3.00 | -4.50 | -10.52 | -9.00 | -4.50 | -1.75 | +1.00 | -4.50 | +41.23 |

Highlights:
- t177 star bot 2 (seat 2)
- t221 star bot 2 (seat 2)
- t259 star bot 2 (seat 2)
- t283 star bot 3 (seat 1)
- t292 star bot 3 (seat 1)
- t307 star bot 2 (seat 2)
- t311 star bot 3 (seat 1)
- t343 star bot 4 (seat 0)
- t393 died bot 2 (seat 2) lives left 2
- t393 kill bot 3 (seat 1) → bot 2 (seat 2)
- t608 died bot 9 (seat 3) lives left 2
- t608 kill bot 2 (seat 2) → bot 9 (seat 3)
- t762 died bot 2 (seat 2) lives left 1
- t762 kill bot 4 (seat 0) → bot 2 (seat 2)
- t784 died bot 9 (seat 3) lives left 1
- t784 kill bot 3 (seat 1) → bot 9 (seat 3)
- t907 died bot 4 (seat 0) lives left 2
- t907 kill bot 3 (seat 1) → bot 4 (seat 0)
- t945 died bot 2 (seat 2) lives left 0
- t945 kill bot 9 (seat 3) → bot 2 (seat 2)
- t1067 died bot 3 (seat 1) lives left 2
- t1067 kill bot 4 (seat 0) → bot 3 (seat 1)
- t1130 died bot 9 (seat 3) lives left 0
- t1130 kill bot 4 (seat 0) → bot 9 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 3  seed 460670660  ended tick 1200

1/boost P1 48 (k4 s16 L2 d1) | 0/shield P3 32 (k2 s12 L1 d2) | 7/cloak P4 32 (k0 s16 L0 d3) | 10/pierce P2 33 (k1 s13 L2 d1)

m3 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 boost | boost | P1 | 48 | 4 | 16 | 2 | 1 | 0 | 85 | 69 | 0 | 1 | True | 1 | 142.44 |
| 1 | 0 net 0 shield | shield | P3 | 32 | 2 | 12 | 1 | 2 | 0 | 59 | 49 | 0 | 1 | True | 1 | 84.68 |
| 2 | 7 net 7 cloak | cloak | P4 | 32 | 0 | 16 | 0 | 3 | 0 | 71 | 69 | 0 | 0 | False | 0 | 99.59 |
| 3 | 10 net 10 pierce | pierce | P2 | 33 | 1 | 13 | 2 | 1 | 0 | 92 | 82 | 0 | 2 | True | 0 | 103.64 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | +128.00 | +12.00 | -2.50 | -3.56 | +9.00 | -0.50 | -2.05 | +5.50 | -3.45 | +142.44 |
| 1 | 0 | +96.00 | +6.00 | -4.00 | -7.12 | -6.00 | -0.50 | -2.25 | +5.00 | -2.45 | +84.68 |
| 2 | 7 | +128.00 | +0.00 | -4.50 | -12.86 | -6.00 | +0.00 | -1.60 | +0.00 | -3.45 | +99.59 |
| 3 | 10 | +104.00 | +3.00 | -2.50 | -3.56 | +3.00 | +0.00 | -2.20 | +6.00 | -4.10 | +103.64 |

Highlights:
- t64 star bot 7 (seat 2)
- t73 star bot 10 (seat 3)
- t109 star bot 0 (seat 1)
- t121 star bot 7 (seat 2)
- t130 star bot 10 (seat 3)
- t170 star bot 10 (seat 3)
- t187 star bot 0 (seat 1)
- t219 star bot 0 (seat 1)
- t382 died bot 7 (seat 2) lives left 2
- t382 kill bot 0 (seat 1) → bot 7 (seat 2)
- t390 died bot 0 (seat 1) lives left 2
- t390 kill bot 1 (seat 0) → bot 0 (seat 1)
- t521 died bot 10 (seat 3) lives left 2
- t521 kill bot 1 (seat 0) → bot 10 (seat 3)
- t628 died bot 0 (seat 1) lives left 1
- t628 kill bot 10 (seat 3) → bot 0 (seat 1)
- t701 died bot 1 (seat 0) lives left 2
- t701 kill bot 0 (seat 1) → bot 1 (seat 0)
- t933 died bot 7 (seat 2) lives left 1
- t933 kill bot 1 (seat 0) → bot 7 (seat 2)
- t1013 died bot 7 (seat 2) lives left 0
- t1013 kill bot 1 (seat 0) → bot 7 (seat 2)
- later star pickups omitted (kept the first 8)
