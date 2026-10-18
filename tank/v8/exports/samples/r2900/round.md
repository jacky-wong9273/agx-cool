# warm 2900 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 5.800e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 7 9 6 0 / 1 11 4 2 / 10 3 5 8

PPO: 0:0.050 1:0.327 2:0.444 3:-0.025 4:0.150 5:0.069 6:-0.010 7:0.567 8:-0.015 9:0.193 10:0.017 11:0.048

Reward terms, mean per network seat: dense +93.75, taken_out -13.21, place +0.00, idle -0.12, star_denied -1.34, wasted -3.18, total +75.91, idle windows 0.2, shots 78.8, wasted 63.5, self hits 0.42.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 310799709  ended tick 941

7/cloak P4 22 (k4 s5 L0 d3) | 9/boost P2 40 (k2 s17 L0 d3) | 6/pierce P1 42 (k4 s14 L1 d2) | 0/shield P3 30 (k2 s12 L0 d3)

m1 tally  kills=12 deaths=11 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P4 | 22 | 4 | 5 | 0 | 3 | 0 | 58 | 47 | 0 | 0 | False | 1 | 13.81 |
| 1 | 9 net 9 boost | boost | P2 | 40 | 2 | 17 | 0 | 3 | 0 | 78 | 60 | 0 | 0 | False | 0 | 119.69 |
| 2 | 6 net 6 pierce | pierce | P1 | 42 | 4 | 14 | 1 | 2 | 0 | 89 | 69 | 0 | 2 | True | 0 | 121.73 |
| 3 | 0 net 0 shield | shield | P3 | 30 | 2 | 12 | 0 | 3 | 0 | 90 | 73 | 1 | 0 | False | 0 | 74.75 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +40.00 | +12.00 | -4.50 | -20.54 | -9.00 | -0.50 | -1.30 | +0.00 | -2.35 | +13.81 |
| 1 | 9 | +136.00 | +6.00 | -4.50 | -16.46 | +3.00 | +0.00 | -1.35 | +0.00 | -3.00 | +119.69 |
| 2 | 6 | +112.00 | +12.00 | -3.50 | -7.12 | +9.00 | +0.00 | -1.70 | +4.50 | -3.45 | +121.73 |
| 3 | 0 | +96.00 | +6.00 | -4.50 | -14.30 | -3.00 | +0.00 | -1.80 | +0.00 | -3.65 | +74.75 |

Highlights:
- t100 star bot 6 (seat 2)
- t111 star bot 9 (seat 1)
- t121 star bot 9 (seat 1)
- t123 star bot 7 (seat 0)
- t153 star bot 6 (seat 2)
- t163 died bot 7 (seat 0) lives left 2
- t163 kill bot 6 (seat 2) → bot 7 (seat 0)
- t182 star bot 0 (seat 3)
- t208 star bot 9 (seat 1)
- t241 star bot 6 (seat 2)
- t303 died bot 9 (seat 1) lives left 2
- t303 kill bot 7 (seat 0) → bot 9 (seat 1)
- t337 died bot 0 (seat 3) lives left 2
- t337 kill bot 7 (seat 0) → bot 0 (seat 3)
- t398 died bot 9 (seat 1) lives left 1
- t398 kill bot 7 (seat 0) → bot 9 (seat 1)
- t398 kill bot 6 (seat 2) → bot 9 (seat 1)
- t409 died bot 7 (seat 0) lives left 1
- t409 kill bot 9 (seat 1) → bot 7 (seat 0)
- t512 died bot 6 (seat 2) lives left 2
- t512 kill bot 9 (seat 1) → bot 6 (seat 2)
- t566 died bot 0 (seat 3) lives left 1
- t566 kill bot 7 (seat 0) → bot 0 (seat 3)
- t629 died bot 7 (seat 0) lives left 0
- t629 kill bot 6 (seat 2) → bot 7 (seat 0)
- t715 died bot 6 (seat 2) lives left 1
- t715 kill bot 0 (seat 3) → bot 6 (seat 2)
- t833 died bot 9 (seat 1) lives left 0
- t833 kill bot 0 (seat 3) → bot 9 (seat 1)
- t941 died bot 0 (seat 3) lives left 0
- t941 kill bot 6 (seat 2) → bot 0 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 285036198  ended tick 1200

1/boost P4 10 (k0 s5 L0 d3) | 11/cloak P2 28 (k2 s10 L1 d2) | 4/shield P1 51 (k5 s17 L1 d2) | 2/pierce P3 23 (k3 s7 L0 d3)

m2 tally  kills=10 deaths=10 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 boost | boost | P4 | 10 | 0 | 5 | 0 | 3 | 0 | 27 | 24 | 0 | 0 | False | 1 | 0.80 |
| 1 | 11 net 11 cloak | cloak | P2 | 28 | 2 | 10 | 1 | 2 | 0 | 105 | 83 | 0 | 3 | True | 0 | 79.28 |
| 2 | 4 net 4 shield | shield | P1 | 51 | 5 | 17 | 1 | 2 | 0 | 95 | 70 | 1 | 2 | True | 0 | 149.78 |
| 3 | 2 net 2 pierce | pierce | P3 | 23 | 3 | 7 | 0 | 3 | 0 | 62 | 52 | 0 | 0 | False | 1 | 34.15 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | +40.00 | +0.00 | -4.50 | -23.30 | -9.00 | -0.50 | -0.70 | +0.00 | -1.20 | +0.80 |
| 1 | 11 | +80.00 | +6.00 | -3.00 | -7.12 | +3.00 | +0.00 | -1.45 | +6.00 | -4.15 | +79.28 |
| 2 | 4 | +136.00 | +15.00 | -3.50 | -7.12 | +9.00 | +0.00 | -1.10 | +5.00 | -3.50 | +149.78 |
| 3 | 2 | +56.00 | +9.00 | -4.50 | -19.20 | -3.00 | -0.50 | -1.05 | +0.00 | -2.60 | +34.15 |

Highlights:
- t53 star bot 4 (seat 2)
- t87 star bot 4 (seat 2)
- t91 star bot 1 (seat 0)
- t93 star bot 2 (seat 3)
- t103 star bot 2 (seat 3)
- t104 died bot 1 (seat 0) lives left 2
- t104 kill bot 4 (seat 2) → bot 1 (seat 0)
- t109 star bot 11 (seat 1)
- t131 died bot 2 (seat 3) lives left 2
- t131 kill bot 4 (seat 2) → bot 2 (seat 3)
- t170 star bot 4 (seat 2)
- t188 star bot 1 (seat 0)
- t252 died bot 1 (seat 0) lives left 1
- t252 kill bot 2 (seat 3) → bot 1 (seat 0)
- t305 died bot 4 (seat 2) lives left 2
- t305 kill bot 2 (seat 3) → bot 4 (seat 2)
- t491 died bot 1 (seat 0) lives left 0
- t491 kill bot 4 (seat 2) → bot 1 (seat 0)
- t581 died bot 11 (seat 1) lives left 2
- t581 kill bot 2 (seat 3) → bot 11 (seat 1)
- t597 died bot 2 (seat 3) lives left 1
- t597 kill bot 11 (seat 1) → bot 2 (seat 3)
- t696 died bot 2 (seat 3) lives left 0
- t696 kill bot 4 (seat 2) → bot 2 (seat 3)
- t938 died bot 4 (seat 2) lives left 1
- t938 kill bot 11 (seat 1) → bot 4 (seat 2)
- t1015 died bot 11 (seat 1) lives left 1
- t1015 kill bot 4 (seat 2) → bot 11 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 3  seed 11261059  ended tick 1200

10/pierce P1 42 (k4 s14 L1 d2) | 3/cloak P2 40 (k2 s16 L1 d2) | 5/boost P4 12 (k0 s6 L0 d3) | 8/shield P3 24 (k2 s9 L0 d3)

m3 tally  kills=8 deaths=10 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P1 | 42 | 4 | 14 | 1 | 2 | 1 | 102 | 83 | 1 | 3 | True | 0 | 122.68 |
| 1 | 3 net 3 cloak | cloak | P2 | 40 | 2 | 16 | 1 | 2 | 0 | 107 | 91 | 0 | 2 | True | 0 | 126.38 |
| 2 | 5 net 5 boost | boost | P4 | 12 | 0 | 6 | 0 | 3 | 1 | 52 | 44 | 1 | 0 | False | 0 | 16.31 |
| 3 | 8 net 8 shield | shield | P3 | 24 | 2 | 9 | 0 | 3 | 0 | 80 | 66 | 1 | 0 | False | 0 | 51.51 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +112.00 | +12.00 | -3.00 | -7.12 | +9.00 | +0.00 | -1.55 | +5.50 | -4.15 | +122.68 |
| 1 | 3 | +128.00 | +6.00 | -3.50 | -7.12 | +3.00 | +0.00 | -1.45 | +6.00 | -4.55 | +126.38 |
| 2 | 5 | +48.00 | +0.00 | -4.50 | -14.64 | -9.00 | +0.00 | -1.35 | +0.00 | -2.20 | +16.31 |
| 3 | 8 | +72.00 | +6.00 | -4.50 | -14.44 | -3.00 | +0.00 | -1.25 | +0.00 | -3.30 | +51.51 |

Highlights:
- t56 star bot 5 (seat 2)
- t59 star bot 8 (seat 3)
- t74 star bot 5 (seat 2)
- t113 star bot 5 (seat 2)
- t119 star bot 10 (seat 0)
- t162 star bot 8 (seat 3)
- t174 star bot 10 (seat 0)
- t200 star bot 8 (seat 3)
- t245 died bot 10 (seat 0) lives left 2
- t245 kill bot 3 (seat 1) → bot 10 (seat 0)
- t289 died bot 5 (seat 2) lives left 2
- t289 kill bot 10 (seat 0) → bot 5 (seat 2)
- t405 died bot 8 (seat 3) lives left 2
- t405 kill bot 3 (seat 1) → bot 8 (seat 3)
- t481 died bot 3 (seat 1) lives left 2
- t481 kill bot 8 (seat 3) → bot 3 (seat 1)
- t631 died bot 5 (seat 2) lives left 1
- t631 kill bot 10 (seat 0) → bot 5 (seat 2)
- t658 died bot 8 (seat 3) lives left 1
- t658 kill bot 10 (seat 0) → bot 8 (seat 3)
- t732 died bot 3 (seat 1) lives left 1
- t732 kill bot 8 (seat 3) → bot 3 (seat 1)
- t924 died bot 5 (seat 2) lives left 0 (own_shell)
- t934 died bot 8 (seat 3) lives left 0
- t934 kill bot 10 (seat 0) → bot 8 (seat 3)
- t1002 died bot 10 (seat 0) lives left 1 (own_shell)
- later star pickups omitted (kept the first 8)
