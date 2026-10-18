# warm 3080 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.160e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 8 9 10 7 / 11 6 0 1 / 2 4 5 3

PPO: 0:-0.024 1:0.323 2:0.196 3:-0.079 4:-0.008 5:0.114 6:0.037 7:-0.043 8:0.035 9:0.056 10:0.269 11:0.065

Reward terms, mean per network seat: dense +111.83, taken_out -6.21, place +0.00, idle -1.42, star_denied -1.87, wasted -3.83, total +98.52, idle windows 2.8, shots 85.8, wasted 76.5, self hits 0.08.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 849031651  ended tick 1200

8/shield P1 50 (k4 s18 L1 d2) | 9/boost P2 45 (k1 s20 L1 d2) | 10/pierce P4 26 (k2 s10 L0 d3) | 7/cloak P3 37 (k1 s16 L1 d2)

m1 tally  kills=8 deaths=9 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 8 net 8 shield | shield | P1 | 50 | 4 | 18 | 1 | 2 | 0 | 102 | 90 | 0 | 3 | True | 0 | 149.90 |
| 1 | 9 net 9 boost | boost | P2 | 45 | 1 | 20 | 1 | 2 | 0 | 106 | 95 | 0 | 1 | True | 0 | 153.43 |
| 2 | 10 net 10 pierce | pierce | P4 | 26 | 2 | 10 | 0 | 3 | 0 | 60 | 52 | 0 | 0 | False | 0 | 49.05 |
| 3 | 7 net 7 cloak | cloak | P3 | 37 | 1 | 16 | 1 | 2 | 1 | 91 | 82 | 1 | 0 | False | 1 | 112.22 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 8 | +144.00 | +12.00 | -3.00 | -6.30 | +9.00 | +0.00 | -2.30 | +1.00 | -4.50 | +149.90 |
| 1 | 9 | +160.00 | +3.00 | -4.00 | -7.12 | +3.00 | +0.00 | -2.20 | +5.50 | -4.75 | +153.43 |
| 2 | 10 | +80.00 | +6.00 | -4.50 | -19.30 | -9.00 | +0.00 | -1.55 | +0.00 | -2.60 | +49.05 |
| 3 | 7 | +128.00 | +3.00 | -3.00 | -5.78 | -3.00 | -0.50 | -2.40 | +0.00 | -4.10 | +112.22 |

Highlights:
- t91 star bot 8 (seat 0)
- t115 star bot 9 (seat 1)
- t134 star bot 7 (seat 3)
- t152 star bot 9 (seat 1)
- t153 died bot 10 (seat 2) lives left 2
- t153 kill bot 8 (seat 0) → bot 10 (seat 2)
- t170 star bot 8 (seat 0)
- t180 star bot 7 (seat 3)
- t207 star bot 9 (seat 1)
- t210 star bot 8 (seat 0)
- t334 died bot 9 (seat 1) lives left 2
- t334 kill bot 10 (seat 2) → bot 9 (seat 1)
- t525 died bot 10 (seat 2) lives left 1
- t525 kill bot 8 (seat 0) → bot 10 (seat 2)
- t593 died bot 8 (seat 0) lives left 2
- t593 kill bot 7 (seat 3) → bot 8 (seat 0)
- t606 died bot 7 (seat 3) lives left 2
- t606 kill bot 10 (seat 2) → bot 7 (seat 3)
- t691 died bot 10 (seat 2) lives left 0
- t691 kill bot 8 (seat 0) → bot 10 (seat 2)
- t713 died bot 9 (seat 1) lives left 1
- t713 kill bot 8 (seat 0) → bot 9 (seat 1)
- t1163 died bot 8 (seat 0) lives left 1
- t1163 kill bot 9 (seat 1) → bot 8 (seat 0)
- t1189 died bot 7 (seat 3) lives left 1 (own_shell)
- later star pickups omitted (kept the first 8)

## Match 2  seed 1006669693  ended tick 1200

11/cloak P1 45 (k3 s16 L2 d1) | 6/pierce P3 19 (k1 s8 L0 d3) | 0/shield P4 14 (k0 s5 L2 d1) | 1/boost P2 42 (k2 s16 L2 d1)

m2 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 11 net 11 cloak | cloak | P1 | 45 | 3 | 16 | 2 | 1 | 0 | 103 | 95 | 0 | 2 | True | 3 | 138.24 |
| 1 | 6 net 6 pierce | pierce | P3 | 19 | 1 | 8 | 0 | 3 | 0 | 81 | 71 | 0 | 0 | False | 1 | 40.39 |
| 2 | 0 net 0 shield | shield | P4 | 14 | 0 | 5 | 2 | 1 | 0 | 97 | 87 | 0 | 3 | True | 7 | 17.09 |
| 3 | 1 net 1 boost | boost | P2 | 42 | 2 | 16 | 2 | 1 | 0 | 71 | 59 | 0 | 3 | True | 7 | 130.54 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 11 | +128.00 | +9.00 | -2.00 | -3.56 | +9.00 | -1.50 | -1.45 | +5.50 | -4.75 | +138.24 |
| 1 | 6 | +64.00 | +3.00 | -4.50 | -14.66 | -3.00 | -0.50 | -1.40 | +1.00 | -3.55 | +40.39 |
| 2 | 0 | +40.00 | +0.00 | -1.50 | -3.56 | -9.00 | -3.50 | -2.00 | +1.00 | -4.35 | +17.09 |
| 3 | 1 | +128.00 | +6.00 | -1.50 | -3.56 | +3.00 | -3.50 | -1.45 | +6.50 | -2.95 | +130.54 |

Highlights:
- t108 star bot 11 (seat 0)
- t126 star bot 11 (seat 0)
- t204 star bot 11 (seat 0)
- t212 star bot 6 (seat 1)
- t268 died bot 6 (seat 1) lives left 2
- t268 kill bot 11 (seat 0) → bot 6 (seat 1)
- t297 star bot 11 (seat 0)
- t312 star bot 11 (seat 0)
- t342 star bot 6 (seat 1)
- t351 star bot 6 (seat 1)
- t664 died bot 11 (seat 0) lives left 2
- t664 kill bot 6 (seat 1) → bot 11 (seat 0)
- t763 died bot 6 (seat 1) lives left 1
- t763 kill bot 1 (seat 3) → bot 6 (seat 1)
- t923 died bot 6 (seat 1) lives left 0
- t923 kill bot 1 (seat 3) → bot 6 (seat 1)
- t1001 died bot 1 (seat 3) lives left 2
- t1001 kill bot 11 (seat 0) → bot 1 (seat 3)
- t1058 died bot 0 (seat 2) lives left 2
- t1058 kill bot 11 (seat 0) → bot 0 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 3  seed 1012007042  ended tick 1200

2/pierce P3 20 (k0 s8 L2 d1) | 4/shield P2 30 (k2 s9 L3 d0) | 5/boost P1 59 (k1 s25 L3 d0) | 3/cloak P4 20 (k0 s9 L1 d2)

m3 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 pierce | pierce | P3 | 20 | 0 | 8 | 2 | 1 | 0 | 48 | 42 | 0 | 2 | True | 13 | 43.19 |
| 1 | 4 net 4 shield | shield | P2 | 30 | 2 | 9 | 3 | 0 | 0 | 92 | 81 | 0 | 1 | True | 1 | 79.85 |
| 2 | 5 net 5 boost | boost | P1 | 59 | 1 | 25 | 3 | 0 | 0 | 94 | 86 | 0 | 2 | True | 0 | 212.90 |
| 3 | 3 net 3 cloak | cloak | P4 | 20 | 0 | 9 | 1 | 2 | 0 | 84 | 78 | 0 | 3 | True | 1 | 55.38 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | +64.00 | +0.00 | -2.00 | -3.56 | -6.00 | -6.50 | -2.15 | +1.50 | -2.10 | +43.19 |
| 1 | 4 | +72.00 | +6.00 | -1.00 | +0.00 | +3.00 | -0.50 | -2.10 | +6.50 | -4.05 | +79.85 |
| 2 | 5 | +200.00 | +3.00 | -0.50 | +0.00 | +9.00 | +0.00 | -1.30 | +7.00 | -4.30 | +212.90 |
| 3 | 3 | +72.00 | +0.00 | -3.00 | -7.12 | -6.00 | -0.50 | -2.10 | +6.00 | -3.90 | +55.38 |

Highlights:
- t87 star bot 5 (seat 2)
- t114 star bot 5 (seat 2)
- t134 star bot 5 (seat 2)
- t153 star bot 5 (seat 2)
- t167 star bot 3 (seat 3)
- t211 star bot 3 (seat 3)
- t224 star bot 4 (seat 1)
- t227 star bot 5 (seat 2)
- t398 died bot 3 (seat 3) lives left 2
- t398 kill bot 4 (seat 1) → bot 3 (seat 3)
- t712 died bot 2 (seat 0) lives left 2
- t712 kill bot 5 (seat 2) → bot 2 (seat 0)
- t1100 died bot 3 (seat 3) lives left 1
- t1100 kill bot 4 (seat 1) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)
