# warm 1840 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 3.680e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 10 3 4 1 / 6 5 11 0 / 9 8 2 7

PPO: 0:-0.112 1:0.223 2:0.072 3:0.119 4:0.015 5:0.182 6:0.199 7:0.085 8:-0.007 9:0.040 10:0.049 11:0.116

Reward terms, mean per network seat: dense +95.04, taken_out -8.59, place +0.00, idle -0.21, star_denied -1.58, wasted -3.49, total +81.17, idle windows 0.4, shots 79.3, wasted 69.8, self hits 0.17.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 414380202  ended tick 1200

10/pierce P2 35 (k1 s14 L2 d1) | 3/cloak P1 36 (k0 s16 L2 d1) | 4/shield P3 35 (k1 s14 L2 d1) | 1/boost P4 21 (k1 s7 L2 d1)

m1 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P2 | 35 | 1 | 14 | 2 | 1 | 0 | 100 | 95 | 0 | 1 | True | 1 | 108.84 |
| 1 | 3 net 3 cloak | cloak | P1 | 36 | 0 | 16 | 2 | 1 | 0 | 47 | 45 | 0 | 2 | True | 0 | 132.94 |
| 2 | 4 net 4 shield | shield | P3 | 35 | 1 | 14 | 2 | 1 | 0 | 40 | 38 | 0 | 1 | True | 0 | 111.69 |
| 3 | 1 net 1 boost | boost | P4 | 21 | 1 | 7 | 2 | 1 | 1 | 106 | 97 | 2 | 2 | True | 1 | 42.89 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +112.00 | +3.00 | -2.50 | -3.56 | +0.00 | -0.50 | -1.85 | +7.00 | -4.75 | +108.84 |
| 1 | 3 | +128.00 | +0.00 | -2.00 | -3.56 | +9.00 | +0.00 | -1.75 | +5.50 | -2.25 | +132.94 |
| 2 | 4 | +112.00 | +3.00 | -2.50 | -3.56 | +0.00 | +0.00 | -1.85 | +6.50 | -1.90 | +111.69 |
| 3 | 1 | +56.00 | +3.00 | -2.00 | -3.56 | -9.00 | -0.50 | -2.20 | +6.00 | -4.85 | +42.89 |

Highlights:
- t67 star bot 4 (seat 2)
- t90 star bot 3 (seat 1)
- t136 star bot 3 (seat 1)
- t174 star bot 3 (seat 1)
- t216 star bot 4 (seat 2)
- t237 star bot 3 (seat 1)
- t255 star bot 3 (seat 1)
- t269 star bot 4 (seat 2)
- t561 died bot 1 (seat 3) lives left 2 (own_shell)
- t660 died bot 4 (seat 2) lives left 2
- t660 kill bot 1 (seat 3) → bot 4 (seat 2)
- t662 died bot 10 (seat 0) lives left 2
- t662 kill bot 4 (seat 2) → bot 10 (seat 0)
- t745 died bot 3 (seat 1) lives left 2
- t745 kill bot 10 (seat 0) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 256129923  ended tick 1034

6/pierce P4 13 (k1 s5 L0 d3) | 5/boost P3 26 (k4 s7 L0 d3) | 11/cloak P1 42 (k2 s18 L0 d3) | 0/shield P2 40 (k4 s13 L1 d2)

m2 tally  kills=11 deaths=11 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P4 | 13 | 1 | 5 | 0 | 3 | 0 | 55 | 46 | 0 | 0 | False | 0 | 4.74 |
| 1 | 5 net 5 boost | boost | P3 | 26 | 4 | 7 | 0 | 3 | 0 | 91 | 73 | 0 | 0 | False | 1 | 41.61 |
| 2 | 11 net 11 cloak | cloak | P1 | 42 | 2 | 18 | 0 | 3 | 0 | 59 | 53 | 0 | 0 | False | 0 | 136.59 |
| 3 | 0 net 0 shield | shield | P2 | 40 | 4 | 13 | 1 | 2 | 0 | 83 | 61 | 0 | 3 | True | 1 | 109.33 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +40.00 | +3.00 | -5.00 | -20.66 | -9.00 | +0.00 | -1.30 | +0.00 | -2.30 | +4.74 |
| 1 | 5 | +56.00 | +12.00 | -5.00 | -12.44 | -3.00 | -0.50 | -1.80 | +0.00 | -3.65 | +41.61 |
| 2 | 11 | +144.00 | +6.00 | -4.50 | -14.06 | +9.00 | +0.00 | -1.20 | +0.00 | -2.65 | +136.59 |
| 3 | 0 | +104.00 | +12.00 | -3.00 | -7.12 | +3.00 | -0.50 | -1.50 | +5.50 | -3.05 | +109.33 |

Highlights:
- t60 star bot 11 (seat 2)
- t85 star bot 0 (seat 3)
- t95 star bot 0 (seat 3)
- t113 star bot 11 (seat 2)
- t120 star bot 6 (seat 0)
- t126 star bot 5 (seat 1)
- t139 star bot 0 (seat 3)
- t141 died bot 6 (seat 0) lives left 2
- t141 kill bot 5 (seat 1) → bot 6 (seat 0)
- t171 star bot 11 (seat 2)
- t269 died bot 11 (seat 2) lives left 2
- t269 kill bot 0 (seat 3) → bot 11 (seat 2)
- t343 died bot 6 (seat 0) lives left 1
- t343 kill bot 0 (seat 3) → bot 6 (seat 0)
- t377 died bot 5 (seat 1) lives left 2
- t377 kill bot 11 (seat 2) → bot 5 (seat 1)
- t519 died bot 0 (seat 3) lives left 2
- t519 kill bot 5 (seat 1) → bot 0 (seat 3)
- t623 died bot 6 (seat 0) lives left 0
- t623 kill bot 11 (seat 2) → bot 6 (seat 0)
- t630 died bot 11 (seat 2) lives left 1
- t630 kill bot 6 (seat 0) → bot 11 (seat 2)
- t709 died bot 5 (seat 1) lives left 1
- t709 kill bot 0 (seat 3) → bot 5 (seat 1)
- t910 died bot 0 (seat 3) lives left 1
- t910 kill bot 5 (seat 1) → bot 0 (seat 3)
- t953 died bot 11 (seat 2) lives left 0
- t953 kill bot 5 (seat 1) → bot 11 (seat 2)
- t1034 died bot 5 (seat 1) lives left 0
- t1034 kill bot 0 (seat 3) → bot 5 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 3  seed 693037456  ended tick 1200

9/boost P2 31 (k3 s11 L0 d3) | 8/shield P1 37 (k3 s12 L2 d1) | 2/pierce P4 19 (k1 s6 L2 d1) | 7/cloak P3 25 (k1 s11 L0 d3)

m3 tally  kills=8 deaths=8 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 net 9 boost | boost | P2 | 31 | 3 | 11 | 0 | 3 | 0 | 82 | 72 | 0 | 0 | False | 0 | 76.13 |
| 1 | 8 net 8 shield | shield | P1 | 37 | 3 | 12 | 2 | 1 | 0 | 103 | 92 | 0 | 2 | True | 0 | 107.94 |
| 2 | 2 net 2 pierce | pierce | P4 | 19 | 1 | 6 | 2 | 1 | 0 | 102 | 92 | 0 | 2 | True | 0 | 36.14 |
| 3 | 7 net 7 cloak | cloak | P3 | 25 | 1 | 11 | 0 | 3 | 0 | 84 | 74 | 0 | 0 | False | 1 | 65.21 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +88.00 | +9.00 | -4.50 | -14.62 | +3.00 | +0.00 | -1.15 | +0.00 | -3.60 | +76.13 |
| 1 | 8 | +96.00 | +9.00 | -2.00 | -3.56 | +9.00 | +0.00 | -1.40 | +5.50 | -4.60 | +107.94 |
| 2 | 2 | +48.00 | +3.00 | -2.00 | -3.56 | -9.00 | +0.00 | -1.70 | +6.00 | -4.60 | +36.14 |
| 3 | 7 | +88.00 | +3.00 | -4.50 | -12.84 | -3.00 | -0.50 | -1.25 | +0.00 | -3.70 | +65.21 |

Highlights:
- t62 star bot 9 (seat 0)
- t85 star bot 8 (seat 1)
- t101 star bot 2 (seat 2)
- t106 star bot 8 (seat 1)
- t124 star bot 9 (seat 0)
- t138 star bot 8 (seat 1)
- t162 star bot 7 (seat 3)
- t168 star bot 9 (seat 0)
- t223 died bot 9 (seat 0) lives left 2
- t223 kill bot 7 (seat 3) → bot 9 (seat 0)
- t439 died bot 2 (seat 2) lives left 2
- t439 kill bot 9 (seat 0) → bot 2 (seat 2)
- t499 died bot 7 (seat 3) lives left 2
- t499 kill bot 9 (seat 0) → bot 7 (seat 3)
- t533 died bot 8 (seat 1) lives left 2
- t533 kill bot 9 (seat 0) → bot 8 (seat 1)
- t630 died bot 9 (seat 0) lives left 1
- t630 kill bot 8 (seat 1) → bot 9 (seat 0)
- t780 died bot 7 (seat 3) lives left 1
- t780 kill bot 2 (seat 2) → bot 7 (seat 3)
- t925 died bot 9 (seat 0) lives left 0
- t925 kill bot 8 (seat 1) → bot 9 (seat 0)
- t1014 died bot 7 (seat 3) lives left 0
- t1014 kill bot 8 (seat 1) → bot 7 (seat 3)
- later star pickups omitted (kept the first 8)
