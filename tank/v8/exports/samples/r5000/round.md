# warm 5000 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.000e-03. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 0 7 2 5 / 10 8 11 9 / 1 6 4 3

PPO: 0:-0.015 1:0.130 2:-0.006 3:0.004 4:0.071 5:0.096 6:0.059 7:-0.016 8:0.095 9:0.047 10:0.169 11:0.240

Reward terms, mean per network seat: dense +106.92, taken_out -7.82, place +0.00, idle -0.71, star_denied -1.84, wasted -3.66, total +92.88, idle windows 1.4, shots 85.8, wasted 73.2, self hits 0.17.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 153819217  ended tick 1200

0/shield P2 45 (k1 s20 L1 d2) | 7/cloak P3 27 (k3 s9 L0 d3) | 2/pierce P4 13 (k1 s5 L0 d3) | 5/boost P1 61 (k5 s22 L1 d2)

m1 tally  kills=10 deaths=10 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 45 | 1 | 20 | 1 | 2 | 0 | 108 | 88 | 0 | 3 | True | 1 | 151.50 |
| 1 | 7 net 7 cloak | cloak | P3 | 27 | 3 | 9 | 0 | 3 | 0 | 98 | 88 | 0 | 0 | False | 3 | 54.59 |
| 2 | 2 net 2 pierce | pierce | P4 | 13 | 1 | 5 | 0 | 3 | 0 | 21 | 17 | 0 | 0 | False | 7 | 12.03 |
| 3 | 5 net 5 boost | boost | P1 | 61 | 5 | 22 | 1 | 2 | 0 | 108 | 87 | 2 | 1 | True | 0 | 189.83 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +160.00 | +3.00 | -3.50 | -6.30 | +3.00 | -0.50 | -1.80 | +2.00 | -4.40 | +151.50 |
| 1 | 7 | +72.00 | +9.00 | -4.50 | -11.86 | -3.00 | -1.50 | -2.15 | +1.00 | -4.40 | +54.59 |
| 2 | 2 | +40.00 | +3.00 | -4.50 | -11.72 | -9.00 | -3.50 | -2.40 | +1.00 | -0.85 | +12.03 |
| 3 | 5 | +176.00 | +15.00 | -4.00 | -7.12 | +9.00 | +0.00 | -1.70 | +7.00 | -4.35 | +189.83 |

Highlights:
- t64 star bot 5 (seat 3)
- t102 star bot 5 (seat 3)
- t160 star bot 5 (seat 3)
- t183 star bot 0 (seat 0)
- t193 star bot 5 (seat 3)
- t211 star bot 5 (seat 3)
- t222 star bot 0 (seat 0)
- t233 star bot 5 (seat 3)
- t328 died bot 2 (seat 2) lives left 2
- t328 kill bot 5 (seat 3) → bot 2 (seat 2)
- t365 died bot 5 (seat 3) lives left 2
- t365 kill bot 7 (seat 1) → bot 5 (seat 3)
- t625 died bot 7 (seat 1) lives left 2
- t625 kill bot 5 (seat 3) → bot 7 (seat 1)
- t721 died bot 5 (seat 3) lives left 1
- t721 kill bot 7 (seat 1) → bot 5 (seat 3)
- t797 died bot 0 (seat 0) lives left 2
- t797 kill bot 7 (seat 1) → bot 0 (seat 0)
- t863 died bot 7 (seat 1) lives left 1
- t863 kill bot 2 (seat 2) → bot 7 (seat 1)
- t909 died bot 2 (seat 2) lives left 1
- t909 kill bot 0 (seat 0) → bot 2 (seat 2)
- t1063 died bot 7 (seat 1) lives left 0
- t1063 kill bot 5 (seat 3) → bot 7 (seat 1)
- t1070 died bot 2 (seat 2) lives left 0
- t1070 kill bot 5 (seat 3) → bot 2 (seat 2)
- t1163 died bot 0 (seat 0) lives left 1
- t1163 kill bot 5 (seat 3) → bot 0 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 1064884600  ended tick 1200

10/pierce P1 46 (k4 s15 L2 d1) | 8/shield P4 19 (k1 s7 L1 d2) | 11/cloak P2 35 (k1 s15 L1 d2) | 9/boost P3 25 (k1 s10 L1 d2)

m2 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P1 | 46 | 4 | 15 | 2 | 1 | 0 | 101 | 82 | 0 | 3 | True | 1 | 134.24 |
| 1 | 8 net 8 shield | shield | P4 | 19 | 1 | 7 | 1 | 2 | 0 | 91 | 78 | 0 | 1 | True | 1 | 37.48 |
| 2 | 11 net 11 cloak | cloak | P2 | 35 | 1 | 15 | 1 | 2 | 0 | 50 | 44 | 0 | 0 | False | 1 | 112.98 |
| 3 | 9 net 9 boost | boost | P3 | 25 | 1 | 10 | 1 | 2 | 0 | 105 | 102 | 0 | 3 | True | 1 | 67.93 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +120.00 | +12.00 | -3.50 | -3.56 | +9.00 | -0.50 | -1.60 | +6.50 | -4.10 | +134.24 |
| 1 | 8 | +56.00 | +3.00 | -5.00 | -7.12 | -9.00 | -0.50 | -2.00 | +6.00 | -3.90 | +37.48 |
| 2 | 11 | +120.00 | +3.00 | -4.00 | -5.72 | +3.00 | -0.50 | -1.60 | +1.00 | -2.20 | +112.98 |
| 3 | 9 | +80.00 | +3.00 | -4.50 | -7.12 | -3.00 | -0.50 | -1.85 | +7.00 | -5.10 | +67.93 |

Highlights:
- t108 star bot 10 (seat 0)
- t117 star bot 10 (seat 0)
- t123 star bot 11 (seat 2)
- t152 star bot 11 (seat 2)
- t156 star bot 10 (seat 0)
- t188 star bot 10 (seat 0)
- t198 star bot 9 (seat 3)
- t209 star bot 10 (seat 0)
- t230 died bot 11 (seat 2) lives left 2
- t230 kill bot 10 (seat 0) → bot 11 (seat 2)
- t317 died bot 8 (seat 1) lives left 2
- t317 kill bot 9 (seat 3) → bot 8 (seat 1)
- t524 died bot 9 (seat 3) lives left 2
- t524 kill bot 11 (seat 2) → bot 9 (seat 3)
- t632 died bot 10 (seat 0) lives left 2
- t632 kill bot 8 (seat 1) → bot 10 (seat 0)
- t824 died bot 9 (seat 3) lives left 1
- t824 kill bot 10 (seat 0) → bot 9 (seat 3)
- t971 died bot 8 (seat 1) lives left 1
- t971 kill bot 10 (seat 0) → bot 8 (seat 1)
- t1192 died bot 11 (seat 2) lives left 1
- t1192 kill bot 10 (seat 0) → bot 11 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 3  seed 631914071  ended tick 1200

1/boost P2 34 (k2 s13 L1 d2) | 6/pierce P4 19 (k3 s5 L0 d3) | 4/shield P3 30 (k2 s11 L1 d2) | 3/cloak P1 46 (k2 s19 L1 d2)

m3 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 boost | boost | P2 | 34 | 2 | 13 | 1 | 2 | 0 | 103 | 84 | 0 | 2 | True | 0 | 101.43 |
| 1 | 6 net 6 pierce | pierce | P4 | 19 | 3 | 5 | 0 | 3 | 0 | 93 | 82 | 0 | 0 | False | 0 | 17.47 |
| 2 | 4 net 4 shield | shield | P3 | 30 | 2 | 11 | 1 | 2 | 0 | 58 | 48 | 0 | 1 | True | 1 | 79.13 |
| 3 | 3 net 3 cloak | cloak | P1 | 46 | 2 | 19 | 1 | 2 | 0 | 94 | 79 | 0 | 1 | True | 1 | 155.98 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | +104.00 | +6.00 | -3.50 | -7.12 | +3.00 | +0.00 | -1.75 | +5.00 | -4.20 | +101.43 |
| 1 | 6 | +40.00 | +9.00 | -4.50 | -11.98 | -9.00 | +0.00 | -1.95 | +0.00 | -4.10 | +17.47 |
| 2 | 4 | +88.00 | +6.00 | -4.00 | -7.12 | -3.00 | -0.50 | -1.85 | +4.00 | -2.40 | +79.13 |
| 3 | 3 | +152.00 | +6.00 | -4.00 | -7.12 | +9.00 | -0.50 | -1.45 | +6.00 | -3.95 | +155.98 |

Highlights:
- t66 star bot 1 (seat 0)
- t96 star bot 4 (seat 2)
- t105 star bot 4 (seat 2)
- t109 star bot 6 (seat 1)
- t117 star bot 3 (seat 3)
- t152 star bot 4 (seat 2)
- t163 star bot 3 (seat 3)
- t206 star bot 1 (seat 0)
- t277 died bot 4 (seat 2) lives left 2
- t277 kill bot 3 (seat 3) → bot 4 (seat 2)
- t406 died bot 6 (seat 1) lives left 2
- t406 kill bot 1 (seat 0) → bot 6 (seat 1)
- t597 died bot 4 (seat 2) lives left 1
- t597 kill bot 6 (seat 1) → bot 4 (seat 2)
- t683 died bot 1 (seat 0) lives left 2
- t683 kill bot 6 (seat 1) → bot 1 (seat 0)
- t683 died bot 3 (seat 3) lives left 2
- t683 kill bot 4 (seat 2) → bot 3 (seat 3)
- t724 died bot 6 (seat 1) lives left 1
- t724 kill bot 1 (seat 0) → bot 6 (seat 1)
- t860 died bot 3 (seat 3) lives left 1
- t860 kill bot 6 (seat 1) → bot 3 (seat 3)
- t980 died bot 1 (seat 0) lives left 1
- t980 kill bot 3 (seat 3) → bot 1 (seat 0)
- t1057 died bot 6 (seat 1) lives left 0
- t1057 kill bot 4 (seat 2) → bot 6 (seat 1)
- later star pickups omitted (kept the first 8)
