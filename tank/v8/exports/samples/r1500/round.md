# warm 1500 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 3.000e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 0 3 2 5 / 9 7 4 6 / 10 11 1 8

PPO: 0:0.063 1:0.117 2:0.239 3:0.013 4:0.301 5:0.691 6:0.113 7:0.006 8:0.064 9:0.150 10:-0.044 11:0.032

Reward terms, mean per network seat: dense +92.71, taken_out -10.85, place +0.00, idle -0.25, star_denied -1.45, wasted -3.11, total +77.05, idle windows 0.5, shots 76.0, wasted 62.2, self hits 0.58.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 372577862  ended tick 1025

0/shield P1 44 (k6 s12 L1 d2) | 3/cloak P3 22 (k2 s8 L0 d3) | 2/pierce P2 26 (k2 s10 L0 d3) | 5/boost P4 21 (k1 s9 L0 d3)

m1 tally  kills=11 deaths=11 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 44 | 6 | 12 | 1 | 2 | 0 | 75 | 58 | 1 | 3 | True | 1 | 113.63 |
| 1 | 3 net 3 cloak | cloak | P3 | 22 | 2 | 8 | 0 | 3 | 0 | 81 | 64 | 0 | 0 | False | 1 | 44.63 |
| 2 | 2 net 2 pierce | pierce | P2 | 26 | 2 | 10 | 0 | 3 | 0 | 69 | 58 | 0 | 0 | False | 0 | 67.23 |
| 3 | 5 net 5 boost | boost | P4 | 21 | 1 | 9 | 0 | 3 | 0 | 58 | 48 | 1 | 0 | False | 0 | 37.65 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +96.00 | +18.00 | -3.00 | -7.12 | +9.00 | -0.50 | -1.35 | +5.50 | -2.90 | +113.63 |
| 1 | 3 | +64.00 | +6.00 | -4.50 | -12.62 | -3.00 | -0.50 | -1.55 | +0.00 | -3.20 | +44.63 |
| 2 | 2 | +80.00 | +6.00 | -4.50 | -12.92 | +3.00 | +0.00 | -1.45 | +0.00 | -2.90 | +67.23 |
| 3 | 5 | +72.00 | +3.00 | -4.50 | -20.60 | -9.00 | +0.00 | -0.85 | +0.00 | -2.40 | +37.65 |

Highlights:
- t64 star bot 2 (seat 2)
- t78 star bot 5 (seat 3)
- t81 star bot 3 (seat 1)
- t99 star bot 2 (seat 2)
- t108 star bot 5 (seat 3)
- t114 star bot 3 (seat 1)
- t154 star bot 5 (seat 3)
- t180 died bot 5 (seat 3) lives left 2
- t180 kill bot 0 (seat 0) → bot 5 (seat 3)
- t216 star bot 0 (seat 0)
- t228 died bot 2 (seat 2) lives left 2
- t228 kill bot 0 (seat 0) → bot 2 (seat 2)
- t294 died bot 0 (seat 0) lives left 2
- t294 kill bot 3 (seat 1) → bot 0 (seat 0)
- t375 died bot 3 (seat 1) lives left 2
- t375 kill bot 0 (seat 0) → bot 3 (seat 1)
- t427 died bot 5 (seat 3) lives left 1
- t427 kill bot 0 (seat 0) → bot 5 (seat 3)
- t518 died bot 2 (seat 2) lives left 1
- t518 kill bot 5 (seat 3) → bot 2 (seat 2)
- t622 died bot 3 (seat 1) lives left 1
- t622 kill bot 0 (seat 0) → bot 3 (seat 1)
- t626 died bot 5 (seat 3) lives left 0
- t626 kill bot 2 (seat 2) → bot 5 (seat 3)
- t947 died bot 0 (seat 0) lives left 1
- t947 kill bot 2 (seat 2) → bot 0 (seat 0)
- t1010 died bot 2 (seat 2) lives left 0
- t1010 kill bot 3 (seat 1) → bot 2 (seat 2)
- t1025 died bot 3 (seat 1) lives left 0
- t1025 kill bot 0 (seat 0) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 827127043  ended tick 1200

9/boost P1 44 (k4 s15 L1 d2) | 7/cloak P2 33 (k1 s13 L2 d1) | 4/shield P4 17 (k1 s7 L0 d3) | 6/pierce P3 27 (k1 s11 L1 d2)

m2 tally  kills=7 deaths=8 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 net 9 boost | boost | P1 | 44 | 4 | 15 | 1 | 2 | 0 | 102 | 82 | 1 | 2 | True | 0 | 131.23 |
| 1 | 7 net 7 cloak | cloak | P2 | 33 | 1 | 13 | 2 | 1 | 0 | 96 | 75 | 0 | 2 | True | 0 | 106.04 |
| 2 | 4 net 4 shield | shield | P4 | 17 | 1 | 7 | 0 | 3 | 0 | 26 | 22 | 0 | 0 | False | 1 | 26.90 |
| 3 | 6 net 6 pierce | pierce | P3 | 27 | 1 | 11 | 1 | 2 | 1 | 101 | 82 | 1 | 2 | True | 0 | 78.03 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +120.00 | +12.00 | -3.50 | -7.12 | +9.00 | +0.00 | -1.55 | +6.50 | -4.10 | +131.23 |
| 1 | 7 | +104.00 | +3.00 | -2.00 | -3.56 | +3.00 | +0.00 | -1.65 | +7.00 | -3.75 | +106.04 |
| 2 | 4 | +56.00 | +3.00 | -4.50 | -16.60 | -9.00 | -0.50 | -1.40 | +1.00 | -1.10 | +26.90 |
| 3 | 6 | +88.00 | +3.00 | -3.50 | -7.12 | -3.00 | +0.00 | -1.75 | +6.50 | -4.10 | +78.03 |

Highlights:
- t86 star bot 7 (seat 1)
- t104 star bot 7 (seat 1)
- t110 star bot 4 (seat 2)
- t114 star bot 9 (seat 0)
- t141 star bot 4 (seat 2)
- t165 star bot 7 (seat 1)
- t170 star bot 4 (seat 2)
- t196 died bot 9 (seat 0) lives left 2
- t196 kill bot 4 (seat 2) → bot 9 (seat 0)
- t197 died bot 6 (seat 3) lives left 2
- t197 kill bot 7 (seat 1) → bot 6 (seat 3)
- t205 star bot 7 (seat 1)
- t349 died bot 4 (seat 2) lives left 2
- t349 kill bot 9 (seat 0) → bot 4 (seat 2)
- t612 died bot 4 (seat 2) lives left 1
- t612 kill bot 9 (seat 0) → bot 4 (seat 2)
- t739 died bot 7 (seat 1) lives left 2
- t739 kill bot 9 (seat 0) → bot 7 (seat 1)
- t784 died bot 6 (seat 3) lives left 1 (own_shell)
- t826 died bot 4 (seat 2) lives left 0
- t826 kill bot 9 (seat 0) → bot 4 (seat 2)
- t887 died bot 9 (seat 0) lives left 1
- t887 kill bot 6 (seat 3) → bot 9 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 7026316  ended tick 1200

10/pierce P4 12 (k0 s6 L0 d3) | 11/cloak P3 30 (k4 s9 L0 d3) | 1/boost P2 34 (k4 s10 L1 d2) | 8/shield P1 47 (k1 s20 L2 d1)

m3 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P4 | 12 | 0 | 6 | 0 | 3 | 0 | 17 | 14 | 1 | 0 | False | 1 | 12.40 |
| 1 | 11 net 11 cloak | cloak | P3 | 30 | 4 | 9 | 0 | 3 | 0 | 79 | 66 | 2 | 0 | False | 0 | 59.43 |
| 2 | 1 net 1 boost | boost | P2 | 34 | 4 | 10 | 1 | 2 | 0 | 104 | 88 | 0 | 2 | True | 1 | 83.23 |
| 3 | 8 net 8 shield | shield | P1 | 47 | 1 | 20 | 2 | 1 | 0 | 104 | 90 | 0 | 3 | True | 1 | 164.19 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +48.00 | +0.00 | -4.50 | -19.70 | -9.00 | -0.50 | -1.20 | +0.00 | -0.70 | +12.40 |
| 1 | 11 | +72.00 | +12.00 | -4.50 | -12.12 | -3.00 | +0.00 | -1.65 | +0.00 | -3.30 | +59.43 |
| 2 | 1 | +80.00 | +12.00 | -3.50 | -7.12 | +3.00 | -0.50 | -1.75 | +5.50 | -4.40 | +83.23 |
| 3 | 8 | +160.00 | +3.00 | -1.50 | -3.56 | +9.00 | -0.50 | -1.25 | +3.50 | -4.50 | +164.19 |

Highlights:
- t85 star bot 8 (seat 3)
- t94 star bot 8 (seat 3)
- t123 star bot 8 (seat 3)
- t124 star bot 10 (seat 0)
- t134 star bot 10 (seat 0)
- t139 star bot 11 (seat 1)
- t144 star bot 1 (seat 2)
- t153 star bot 1 (seat 2)
- t276 died bot 10 (seat 0) lives left 2
- t276 kill bot 11 (seat 1) → bot 10 (seat 0)
- t500 died bot 10 (seat 0) lives left 1
- t500 kill bot 11 (seat 1) → bot 10 (seat 0)
- t534 died bot 8 (seat 3) lives left 2
- t534 kill bot 1 (seat 2) → bot 8 (seat 3)
- t606 died bot 1 (seat 2) lives left 2
- t606 kill bot 11 (seat 1) → bot 1 (seat 2)
- t671 died bot 10 (seat 0) lives left 0
- t671 kill bot 1 (seat 2) → bot 10 (seat 0)
- t703 died bot 11 (seat 1) lives left 2
- t703 kill bot 1 (seat 2) → bot 11 (seat 1)
- t869 died bot 1 (seat 2) lives left 1
- t869 kill bot 11 (seat 1) → bot 1 (seat 2)
- t887 died bot 11 (seat 1) lives left 1
- t887 kill bot 8 (seat 3) → bot 11 (seat 1)
- t1050 died bot 11 (seat 1) lives left 0
- t1050 kill bot 1 (seat 2) → bot 11 (seat 1)
- later star pickups omitted (kept the first 8)
