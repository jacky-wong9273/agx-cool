# warm 1220 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 2.440e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 6 11 0 5 / 2 4 1 3 / 8 10 7 9

PPO: 0:0.044 1:0.078 2:0.044 3:0.116 4:0.003 5:0.089 6:0.205 7:0.047 8:-0.019 9:0.130 10:0.523 11:-0.093

Reward terms, mean per network seat: dense +95.54, taken_out -9.76, place +0.00, idle -0.42, star_denied -1.52, wasted -3.56, total +80.30, idle windows 0.8, shots 81.2, wasted 71.2, self hits 0.17.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 142493827  ended tick 1200

6/pierce P1 32 (k2 s12 L1 d2) | 11/cloak P2 29 (k3 s10 L0 d3) | 0/shield P4 26 (k2 s9 L1 d2) | 5/boost P3 29 (k3 s10 L0 d3)

m1 tally  kills=10 deaths=10 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P1 | 32 | 2 | 12 | 1 | 2 | 0 | 50 | 45 | 1 | 1 | True | 1 | 102.18 |
| 1 | 11 net 11 cloak | cloak | P2 | 29 | 3 | 10 | 0 | 3 | 0 | 66 | 55 | 0 | 0 | False | 1 | 64.69 |
| 2 | 0 net 0 shield | shield | P4 | 26 | 2 | 9 | 1 | 2 | 0 | 72 | 65 | 0 | 3 | True | 1 | 60.53 |
| 3 | 5 net 5 boost | boost | P3 | 29 | 3 | 10 | 0 | 3 | 0 | 84 | 75 | 0 | 0 | False | 1 | 68.42 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +96.00 | +6.00 | -4.00 | -7.12 | +9.00 | -0.50 | -1.45 | +6.50 | -2.25 | +102.18 |
| 1 | 11 | +80.00 | +9.00 | -4.50 | -16.66 | +0.00 | -0.50 | -0.90 | +1.00 | -2.75 | +64.69 |
| 2 | 0 | +72.00 | +6.00 | -3.00 | -7.12 | -9.00 | -0.50 | -1.60 | +7.00 | -3.25 | +60.53 |
| 3 | 5 | +80.00 | +9.00 | -4.50 | -11.38 | +0.00 | -0.50 | -1.45 | +1.00 | -3.75 | +68.42 |

Highlights:
- t105 star bot 0 (seat 2)
- t120 star bot 11 (seat 1)
- t150 died bot 5 (seat 3) lives left 2
- t150 kill bot 11 (seat 1) → bot 5 (seat 3)
- t154 star bot 11 (seat 1)
- t223 star bot 11 (seat 1)
- t239 star bot 0 (seat 2)
- t267 star bot 11 (seat 1)
- t269 died bot 11 (seat 1) lives left 2
- t269 kill bot 5 (seat 3) → bot 11 (seat 1)
- t326 star bot 5 (seat 3)
- t327 died bot 6 (seat 0) lives left 2
- t327 kill bot 5 (seat 3) → bot 6 (seat 0)
- t360 star bot 0 (seat 2)
- t489 died bot 0 (seat 2) lives left 2
- t489 kill bot 11 (seat 1) → bot 0 (seat 2)
- t498 died bot 11 (seat 1) lives left 1
- t498 kill bot 6 (seat 0) → bot 11 (seat 1)
- t586 died bot 6 (seat 0) lives left 1
- t586 kill bot 11 (seat 1) → bot 6 (seat 0)
- t604 died bot 5 (seat 3) lives left 1
- t604 kill bot 0 (seat 2) → bot 5 (seat 3)
- t711 died bot 0 (seat 2) lives left 1
- t711 kill bot 6 (seat 0) → bot 0 (seat 2)
- t823 died bot 11 (seat 1) lives left 0
- t823 kill bot 5 (seat 3) → bot 11 (seat 1)
- t1087 died bot 5 (seat 3) lives left 0
- t1087 kill bot 0 (seat 2) → bot 5 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 597706939  ended tick 1200

2/pierce P1 41 (k5 s11 L2 d1) | 4/shield P2 34 (k0 s16 L1 d2) | 1/boost P3 32 (k2 s12 L1 d2) | 3/cloak P4 19 (k1 s8 L0 d3)

m2 tally  kills=8 deaths=8 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 pierce | pierce | P1 | 41 | 5 | 11 | 2 | 1 | 0 | 106 | 95 | 0 | 2 | True | 1 | 101.89 |
| 1 | 4 net 4 shield | shield | P2 | 34 | 0 | 16 | 1 | 2 | 0 | 98 | 84 | 0 | 3 | True | 0 | 120.13 |
| 2 | 1 net 1 boost | boost | P3 | 32 | 2 | 12 | 1 | 2 | 0 | 113 | 94 | 0 | 3 | True | 1 | 86.25 |
| 3 | 3 net 3 cloak | cloak | P4 | 19 | 1 | 8 | 0 | 3 | 0 | 95 | 87 | 1 | 0 | False | 1 | 35.76 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | +88.00 | +15.00 | -3.50 | -3.56 | +9.00 | -0.50 | -1.80 | +4.00 | -4.75 | +101.89 |
| 1 | 4 | +128.00 | +0.00 | -3.00 | -7.12 | +3.00 | +0.00 | -1.55 | +5.00 | -4.20 | +120.13 |
| 2 | 1 | +96.00 | +6.00 | -3.50 | -6.80 | -3.00 | -0.50 | -1.75 | +4.50 | -4.70 | +86.25 |
| 3 | 3 | +64.00 | +3.00 | -4.50 | -11.14 | -9.00 | -0.50 | -1.75 | +0.00 | -4.35 | +35.76 |

Highlights:
- t74 star bot 1 (seat 2)
- t85 star bot 4 (seat 1)
- t119 star bot 1 (seat 2)
- t161 star bot 2 (seat 0)
- t170 star bot 1 (seat 2)
- t174 star bot 4 (seat 1)
- t208 star bot 4 (seat 1)
- t219 star bot 3 (seat 3)
- t430 died bot 2 (seat 0) lives left 2
- t430 kill bot 1 (seat 2) → bot 2 (seat 0)
- t635 died bot 3 (seat 3) lives left 2
- t635 kill bot 2 (seat 0) → bot 3 (seat 3)
- t688 died bot 4 (seat 1) lives left 2
- t688 kill bot 2 (seat 0) → bot 4 (seat 1)
- t822 died bot 3 (seat 3) lives left 1
- t822 kill bot 1 (seat 2) → bot 3 (seat 3)
- t859 died bot 1 (seat 2) lives left 2
- t859 kill bot 2 (seat 0) → bot 1 (seat 2)
- t1084 died bot 4 (seat 1) lives left 1
- t1084 kill bot 3 (seat 3) → bot 4 (seat 1)
- t1099 died bot 3 (seat 3) lives left 0
- t1099 kill bot 2 (seat 0) → bot 3 (seat 3)
- t1138 died bot 1 (seat 2) lives left 1
- t1138 kill bot 2 (seat 0) → bot 1 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 3  seed 919552047  ended tick 1200

8/shield P2 41 (k5 s11 L2 d1) | 10/pierce P4 4 (k0 s2 L0 d3) | 7/cloak P1 43 (k3 s16 L1 d2) | 9/boost P3 37 (k1 s17 L0 d3)

m3 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 8 net 8 shield | shield | P2 | 41 | 5 | 11 | 2 | 1 | 0 | 111 | 97 | 0 | 1 | True | 0 | 98.34 |
| 1 | 10 net 10 pierce | pierce | P4 | 4 | 0 | 2 | 0 | 3 | 0 | 13 | 12 | 0 | 0 | False | 1 | -21.34 |
| 2 | 7 net 7 cloak | cloak | P1 | 43 | 3 | 16 | 1 | 2 | 0 | 102 | 91 | 0 | 3 | True | 1 | 133.83 |
| 3 | 9 net 9 boost | boost | P3 | 37 | 1 | 17 | 0 | 3 | 0 | 65 | 54 | 0 | 0 | False | 1 | 112.86 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 8 | +88.00 | +15.00 | -2.50 | -3.56 | +3.00 | +0.00 | -1.75 | +5.00 | -4.85 | +98.34 |
| 1 | 10 | +16.00 | +0.00 | -4.50 | -21.34 | -9.00 | -0.50 | -1.40 | +0.00 | -0.60 | -21.34 |
| 2 | 7 | +128.00 | +9.00 | -3.00 | -7.12 | +9.00 | -0.50 | -1.50 | +4.50 | -4.55 | +133.83 |
| 3 | 9 | +136.00 | +3.00 | -4.50 | -14.14 | -3.00 | -0.50 | -1.30 | +0.00 | -2.70 | +112.86 |

Highlights:
- t67 star bot 8 (seat 0)
- t90 star bot 7 (seat 2)
- t91 star bot 9 (seat 3)
- t102 star bot 7 (seat 2)
- t106 star bot 10 (seat 1)
- t115 star bot 8 (seat 0)
- t146 star bot 7 (seat 2)
- t152 star bot 9 (seat 3)
- t275 died bot 10 (seat 1) lives left 2
- t275 kill bot 7 (seat 2) → bot 10 (seat 1)
- t311 died bot 7 (seat 2) lives left 2
- t311 kill bot 8 (seat 0) → bot 7 (seat 2)
- t373 died bot 9 (seat 3) lives left 2
- t373 kill bot 8 (seat 0) → bot 9 (seat 3)
- t409 died bot 10 (seat 1) lives left 1
- t409 kill bot 8 (seat 0) → bot 10 (seat 1)
- t589 died bot 10 (seat 1) lives left 0
- t589 kill bot 7 (seat 2) → bot 10 (seat 1)
- t638 died bot 9 (seat 3) lives left 1
- t638 kill bot 8 (seat 0) → bot 9 (seat 3)
- t731 died bot 8 (seat 0) lives left 2
- t731 kill bot 9 (seat 3) → bot 8 (seat 0)
- t949 died bot 9 (seat 3) lives left 0
- t949 kill bot 7 (seat 2) → bot 9 (seat 3)
- t1116 died bot 7 (seat 2) lives left 1
- t1116 kill bot 8 (seat 0) → bot 7 (seat 2)
- later star pickups omitted (kept the first 8)
