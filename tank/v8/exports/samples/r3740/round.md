# warm 3740 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 7.480e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 3 4 9 6 / 0 10 1 11 / 7 2 8 5

PPO: 0:0.049 1:0.438 2:-0.043 3:-0.001 4:0.218 5:1.102 6:-0.061 7:0.310 8:0.030 9:0.227 10:0.499 11:0.140

Reward terms, mean per network seat: dense +87.38, taken_out -10.18, place +0.00, idle -0.33, star_denied -1.31, wasted -3.09, total +72.46, idle windows 0.7, shots 71.9, wasted 61.8, self hits 0.67.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 211857060  ended tick 1200

3/cloak P2 34 (k2 s13 L1 d2) | 4/shield P1 39 (k3 s14 L1 d2) | 9/boost P4 22 (k0 s9 L2 d1) | 6/pierce P3 23 (k1 s9 L1 d2)

m1 tally  kills=6 deaths=7 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 cloak | cloak | P2 | 34 | 2 | 13 | 1 | 2 | 1 | 86 | 76 | 1 | 3 | True | 1 | 102.48 |
| 1 | 4 net 4 shield | shield | P1 | 39 | 3 | 14 | 1 | 2 | 0 | 92 | 81 | 1 | 0 | False | 0 | 115.50 |
| 2 | 9 net 9 boost | boost | P4 | 22 | 0 | 9 | 2 | 1 | 0 | 4 | 4 | 0 | 2 | True | 1 | 59.44 |
| 3 | 6 net 6 pierce | pierce | P3 | 23 | 1 | 9 | 1 | 2 | 0 | 103 | 90 | 0 | 3 | True | 1 | 60.08 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 3 | +104.00 | +6.00 | -3.00 | -7.12 | +3.00 | -0.50 | -1.60 | +5.50 | -3.80 | +102.48 |
| 1 | 4 | +112.00 | +9.00 | -3.00 | -5.90 | +9.00 | +0.00 | -1.55 | +0.00 | -4.05 | +115.50 |
| 2 | 9 | +72.00 | +0.00 | -2.00 | -3.56 | -9.00 | -0.50 | -1.80 | +4.50 | -0.20 | +59.44 |
| 3 | 6 | +72.00 | +3.00 | -3.00 | -7.12 | -3.00 | -0.50 | -1.80 | +5.00 | -4.50 | +60.08 |

Highlights:
- t66 star bot 4 (seat 1)
- t96 star bot 4 (seat 1)
- t106 star bot 4 (seat 1)
- t158 star bot 6 (seat 3)
- t202 star bot 6 (seat 3)
- t222 star bot 9 (seat 2)
- t279 star bot 3 (seat 0)
- t281 star bot 4 (seat 1)
- t364 died bot 4 (seat 1) lives left 2
- t364 kill bot 6 (seat 3) → bot 4 (seat 1)
- t443 died bot 3 (seat 0) lives left 2 (own_shell)
- t586 died bot 6 (seat 3) lives left 2
- t586 kill bot 4 (seat 1) → bot 6 (seat 3)
- t709 died bot 9 (seat 2) lives left 2
- t709 kill bot 4 (seat 1) → bot 9 (seat 2)
- t978 died bot 6 (seat 3) lives left 1
- t978 kill bot 3 (seat 0) → bot 6 (seat 3)
- t1002 died bot 3 (seat 0) lives left 1
- t1002 kill bot 4 (seat 1) → bot 3 (seat 0)
- t1183 died bot 4 (seat 1) lives left 1
- t1183 kill bot 3 (seat 0) → bot 4 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 416728060  ended tick 1200

0/shield P2 37 (k1 s15 L2 d1) | 10/pierce P4 9 (k1 s3 L0 d3) | 1/boost P3 18 (k2 s6 L0 d3) | 11/cloak P1 54 (k4 s20 L1 d2)

m2 tally  kills=8 deaths=9 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 37 | 1 | 15 | 2 | 1 | 0 | 106 | 92 | 1 | 1 | True | 2 | 115.39 |
| 1 | 10 net 10 pierce | pierce | P4 | 9 | 1 | 3 | 0 | 3 | 0 | 52 | 42 | 1 | 0 | False | 1 | -11.95 |
| 2 | 1 net 1 boost | boost | P3 | 18 | 2 | 6 | 0 | 3 | 0 | 66 | 55 | 1 | 0 | False | 0 | 23.91 |
| 3 | 11 net 11 cloak | cloak | P1 | 54 | 4 | 20 | 1 | 2 | 1 | 74 | 59 | 1 | 1 | True | 0 | 170.23 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +120.00 | +3.00 | -2.50 | -3.56 | +3.00 | -1.00 | -1.45 | +2.50 | -4.60 | +115.39 |
| 1 | 10 | +24.00 | +3.00 | -4.50 | -21.70 | -9.00 | -0.50 | -1.15 | +0.00 | -2.10 | -11.95 |
| 2 | 1 | +48.00 | +6.00 | -4.50 | -18.54 | -3.00 | +0.00 | -1.30 | +0.00 | -2.75 | +23.91 |
| 3 | 11 | +160.00 | +12.00 | -4.00 | -7.12 | +9.00 | +0.00 | -1.20 | +4.50 | -2.95 | +170.23 |

Highlights:
- t78 star bot 0 (seat 0)
- t104 star bot 0 (seat 0)
- t111 star bot 11 (seat 3)
- t114 star bot 0 (seat 0)
- t133 star bot 1 (seat 2)
- t152 star bot 11 (seat 3)
- t159 star bot 0 (seat 0)
- t163 died bot 0 (seat 0) lives left 2
- t163 kill bot 11 (seat 3) → bot 0 (seat 0)
- t174 died bot 10 (seat 1) lives left 2
- t174 kill bot 1 (seat 2) → bot 10 (seat 1)
- t190 star bot 11 (seat 3)
- t219 died bot 11 (seat 3) lives left 2 (own_shell)
- t268 died bot 1 (seat 2) lives left 2
- t268 kill bot 11 (seat 3) → bot 1 (seat 2)
- t429 died bot 10 (seat 1) lives left 1
- t429 kill bot 11 (seat 3) → bot 10 (seat 1)
- t571 died bot 10 (seat 1) lives left 0
- t571 kill bot 1 (seat 2) → bot 10 (seat 1)
- t574 died bot 1 (seat 2) lives left 1
- t574 kill bot 10 (seat 1) → bot 1 (seat 2)
- t596 died bot 11 (seat 3) lives left 1
- t596 kill bot 0 (seat 0) → bot 11 (seat 3)
- t729 died bot 1 (seat 2) lives left 0
- t729 kill bot 11 (seat 3) → bot 1 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 3  seed 981642494  ended tick 1200

7/cloak P4 12 (k0 s6 L0 d3) | 2/pierce P1 42 (k4 s13 L2 d1) | 8/shield P2 35 (k3 s10 L3 d0) | 5/boost P3 12 (k0 s6 L0 d3)

m3 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P4 | 12 | 0 | 6 | 0 | 3 | 0 | 28 | 25 | 0 | 0 | False | 0 | 13.36 |
| 1 | 2 net 2 pierce | pierce | P1 | 42 | 4 | 13 | 2 | 1 | 0 | 103 | 83 | 2 | 1 | True | 0 | 118.69 |
| 2 | 8 net 8 shield | shield | P2 | 35 | 3 | 10 | 3 | 0 | 0 | 103 | 93 | 0 | 1 | True | 1 | 90.10 |
| 3 | 5 net 5 boost | boost | P3 | 12 | 0 | 6 | 0 | 3 | 0 | 46 | 42 | 0 | 0 | False | 1 | 12.24 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +48.00 | +0.00 | -4.50 | -22.14 | -6.00 | +0.00 | -0.75 | +0.00 | -1.25 | +13.36 |
| 1 | 2 | +104.00 | +12.00 | -2.50 | -3.56 | +9.00 | +0.00 | -1.10 | +5.00 | -4.15 | +118.69 |
| 2 | 8 | +80.00 | +9.00 | -1.00 | +0.00 | +3.00 | -0.50 | -1.25 | +5.50 | -4.65 | +90.10 |
| 3 | 5 | +48.00 | +0.00 | -4.50 | -21.86 | -6.00 | -0.50 | -0.80 | +0.00 | -2.10 | +12.24 |

Highlights:
- t62 star bot 2 (seat 1)
- t74 star bot 7 (seat 0)
- t110 star bot 5 (seat 3)
- t143 star bot 7 (seat 0)
- t156 died bot 7 (seat 0) lives left 2
- t156 kill bot 2 (seat 1) → bot 7 (seat 0)
- t158 star bot 5 (seat 3)
- t163 star bot 2 (seat 1)
- t203 star bot 2 (seat 1)
- t217 star bot 5 (seat 3)
- t281 died bot 5 (seat 3) lives left 2
- t281 kill bot 2 (seat 1) → bot 5 (seat 3)
- t369 died bot 7 (seat 0) lives left 1
- t369 kill bot 2 (seat 1) → bot 7 (seat 0)
- t457 died bot 5 (seat 3) lives left 1
- t457 kill bot 2 (seat 1) → bot 5 (seat 3)
- t549 died bot 7 (seat 0) lives left 0
- t549 kill bot 8 (seat 2) → bot 7 (seat 0)
- t563 died bot 5 (seat 3) lives left 0
- t563 kill bot 8 (seat 2) → bot 5 (seat 3)
- t687 died bot 2 (seat 1) lives left 2
- t687 kill bot 8 (seat 2) → bot 2 (seat 1)
- later star pickups omitted (kept the first 8)
