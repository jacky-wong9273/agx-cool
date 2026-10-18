# warm 1860 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 3.720e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 3 2 0 1 / 7 5 4 10 / 9 8 6 11

PPO: 0:0.071 1:-0.043 2:0.018 3:-0.093 4:0.060 5:0.127 6:-0.024 7:0.074 8:0.095 9:0.036 10:0.223 11:0.080

Reward terms, mean per network seat: dense +88.62, taken_out -11.50, place +0.00, idle -0.25, star_denied -1.33, wasted -3.39, total +72.16, idle windows 0.5, shots 80.2, wasted 67.8, self hits 0.42.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 686809289  ended tick 1190

3/cloak P4 15 (k1 s6 L0 d3) | 2/pierce P3 37 (k3 s13 L1 d2) | 0/shield P2 38 (k2 s16 L0 d3) | 1/boost P1 44 (k4 s16 L0 d3)

m1 tally  kills=10 deaths=11 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 cloak | cloak | P4 | 15 | 1 | 6 | 0 | 3 | 0 | 52 | 47 | 0 | 0 | False | 1 | 15.87 |
| 1 | 2 net 2 pierce | pierce | P3 | 37 | 3 | 13 | 1 | 2 | 0 | 99 | 77 | 0 | 3 | True | 0 | 100.63 |
| 2 | 0 net 0 shield | shield | P2 | 38 | 2 | 16 | 0 | 3 | 0 | 88 | 79 | 0 | 0 | False | 1 | 115.98 |
| 3 | 1 net 1 boost | boost | P1 | 44 | 4 | 16 | 0 | 3 | 1 | 95 | 82 | 2 | 0 | False | 0 | 127.06 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 3 | +48.00 | +3.00 | -4.50 | -17.38 | -9.00 | -0.50 | -1.40 | +0.00 | -2.35 | +15.87 |
| 1 | 2 | +104.00 | +9.00 | -3.00 | -7.12 | -3.00 | +0.00 | -1.90 | +6.50 | -3.85 | +100.63 |
| 2 | 0 | +128.00 | +6.00 | -5.50 | -9.32 | +3.00 | -0.50 | -1.75 | +0.00 | -3.95 | +115.98 |
| 3 | 1 | +128.00 | +12.00 | -4.50 | -11.84 | +9.00 | +0.00 | -1.50 | +0.00 | -4.10 | +127.06 |

Highlights:
- t63 star bot 2 (seat 1)
- t73 star bot 1 (seat 3)
- t106 star bot 1 (seat 3)
- t136 star bot 3 (seat 0)
- t157 star bot 3 (seat 0)
- t179 star bot 2 (seat 1)
- t209 star bot 0 (seat 2)
- t210 star bot 2 (seat 1)
- t258 died bot 3 (seat 0) lives left 2
- t258 kill bot 2 (seat 1) → bot 3 (seat 0)
- t293 died bot 1 (seat 3) lives left 2 (own_shell)
- t377 died bot 3 (seat 0) lives left 1
- t377 kill bot 1 (seat 3) → bot 3 (seat 0)
- t450 died bot 0 (seat 2) lives left 2
- t450 kill bot 2 (seat 1) → bot 0 (seat 2)
- t567 died bot 2 (seat 1) lives left 2
- t567 kill bot 0 (seat 2) → bot 2 (seat 1)
- t786 died bot 1 (seat 3) lives left 1
- t786 kill bot 3 (seat 0) → bot 1 (seat 3)
- t787 died bot 3 (seat 0) lives left 0
- t787 kill bot 1 (seat 3) → bot 3 (seat 0)
- t848 died bot 0 (seat 2) lives left 1
- t848 kill bot 1 (seat 3) → bot 0 (seat 2)
- t1001 died bot 2 (seat 1) lives left 1
- t1001 kill bot 1 (seat 3) → bot 2 (seat 1)
- t1064 died bot 1 (seat 3) lives left 0
- t1064 kill bot 0 (seat 2) → bot 1 (seat 3)
- t1190 died bot 0 (seat 2) lives left 0
- t1190 kill bot 2 (seat 1) → bot 0 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 171967659  ended tick 1200

7/cloak P3 16 (k2 s5 L0 d3) | 5/boost P2 37 (k3 s13 L1 d2) | 4/shield P1 37 (k3 s12 L2 d1) | 10/pierce P4 11 (k1 s4 L0 d3)

m2 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P3 | 16 | 2 | 5 | 0 | 3 | 0 | 53 | 43 | 0 | 0 | False | 0 | 17.22 |
| 1 | 5 net 5 boost | boost | P2 | 37 | 3 | 13 | 1 | 2 | 0 | 100 | 84 | 0 | 3 | True | 1 | 108.01 |
| 2 | 4 net 4 shield | shield | P1 | 37 | 3 | 12 | 2 | 1 | 0 | 89 | 79 | 1 | 3 | True | 1 | 106.39 |
| 3 | 10 net 10 pierce | pierce | P4 | 11 | 1 | 4 | 0 | 3 | 0 | 55 | 51 | 0 | 0 | False | 0 | -2.73 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +40.00 | +6.00 | -4.50 | -18.28 | -3.00 | +0.00 | -0.85 | +0.00 | -2.15 | +17.22 |
| 1 | 5 | +104.00 | +9.00 | -3.00 | -6.74 | +6.00 | -0.50 | -1.05 | +4.50 | -4.20 | +108.01 |
| 2 | 4 | +96.00 | +9.00 | -1.50 | -3.56 | +6.00 | -0.50 | -1.10 | +6.00 | -3.95 | +106.39 |
| 3 | 10 | +32.00 | +3.00 | -4.50 | -20.98 | -9.00 | +0.00 | -0.70 | +0.00 | -2.55 | -2.73 |

Highlights:
- t98 star bot 10 (seat 3)
- t129 star bot 7 (seat 0)
- t131 star bot 5 (seat 1)
- t150 star bot 10 (seat 3)
- t181 died bot 10 (seat 3) lives left 2
- t181 kill bot 7 (seat 0) → bot 10 (seat 3)
- t203 star bot 7 (seat 0)
- t231 star bot 7 (seat 0)
- t235 star bot 5 (seat 1)
- t253 star bot 4 (seat 2)
- t264 died bot 7 (seat 0) lives left 2
- t264 kill bot 5 (seat 1) → bot 7 (seat 0)
- t327 died bot 10 (seat 3) lives left 1
- t327 kill bot 5 (seat 1) → bot 10 (seat 3)
- t406 died bot 4 (seat 2) lives left 2
- t406 kill bot 5 (seat 1) → bot 4 (seat 2)
- t508 died bot 7 (seat 0) lives left 1
- t508 kill bot 10 (seat 3) → bot 7 (seat 0)
- t530 died bot 5 (seat 1) lives left 2
- t530 kill bot 4 (seat 2) → bot 5 (seat 1)
- t607 died bot 10 (seat 3) lives left 0
- t607 kill bot 7 (seat 0) → bot 10 (seat 3)
- t742 died bot 7 (seat 0) lives left 0
- t742 kill bot 4 (seat 2) → bot 7 (seat 0)
- t1141 died bot 5 (seat 1) lives left 1
- t1141 kill bot 4 (seat 2) → bot 5 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 3  seed 540206363  ended tick 1200

9/boost P1 41 (k3 s15 L1 d2) | 8/shield P4 12 (k0 s5 L1 d2) | 6/pierce P2 30 (k4 s9 L0 d3) | 11/cloak P3 28 (k2 s11 L0 d3)

m3 tally  kills=9 deaths=10 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 net 9 boost | boost | P1 | 41 | 3 | 15 | 1 | 2 | 0 | 103 | 88 | 0 | 1 | True | 0 | 125.73 |
| 1 | 8 net 8 shield | shield | P4 | 12 | 0 | 5 | 1 | 2 | 0 | 103 | 88 | 1 | 2 | True | 1 | 19.23 |
| 2 | 6 net 6 pierce | pierce | P2 | 30 | 4 | 9 | 0 | 3 | 1 | 68 | 54 | 1 | 0 | False | 1 | 62.10 |
| 3 | 11 net 11 cloak | cloak | P3 | 28 | 2 | 11 | 0 | 3 | 0 | 57 | 42 | 0 | 0 | False | 0 | 70.40 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +120.00 | +9.00 | -4.50 | -7.12 | +9.00 | +0.00 | -1.25 | +5.00 | -4.40 | +125.73 |
| 1 | 8 | +40.00 | +0.00 | -3.50 | -7.12 | -9.00 | -0.50 | -1.75 | +5.50 | -4.40 | +19.23 |
| 2 | 6 | +72.00 | +12.00 | -4.50 | -15.90 | +3.00 | -0.50 | -1.30 | +0.00 | -2.70 | +62.10 |
| 3 | 11 | +88.00 | +6.00 | -4.50 | -12.60 | -3.00 | +0.00 | -1.40 | +0.00 | -2.10 | +70.40 |

Highlights:
- t110 star bot 9 (seat 0)
- t120 star bot 9 (seat 0)
- t134 star bot 6 (seat 2)
- t163 star bot 9 (seat 0)
- t164 star bot 11 (seat 3)
- t209 star bot 6 (seat 2)
- t266 star bot 8 (seat 1)
- t273 star bot 9 (seat 0)
- t284 died bot 8 (seat 1) lives left 2
- t284 kill bot 6 (seat 2) → bot 8 (seat 1)
- t325 died bot 6 (seat 2) lives left 2 (own_shell)
- t403 died bot 11 (seat 3) lives left 2
- t403 kill bot 6 (seat 2) → bot 11 (seat 3)
- t447 died bot 9 (seat 0) lives left 2
- t447 kill bot 6 (seat 2) → bot 9 (seat 0)
- t662 died bot 6 (seat 2) lives left 1
- t662 kill bot 11 (seat 3) → bot 6 (seat 2)
- t663 died bot 9 (seat 0) lives left 1
- t663 kill bot 6 (seat 2) → bot 9 (seat 0)
- t725 died bot 11 (seat 3) lives left 1
- t725 kill bot 9 (seat 0) → bot 11 (seat 3)
- t861 died bot 6 (seat 2) lives left 0
- t861 kill bot 9 (seat 0) → bot 6 (seat 2)
- t946 died bot 8 (seat 1) lives left 1
- t946 kill bot 11 (seat 3) → bot 8 (seat 1)
- t1026 died bot 11 (seat 3) lives left 0
- t1026 kill bot 9 (seat 0) → bot 11 (seat 3)
- later star pickups omitted (kept the first 8)
