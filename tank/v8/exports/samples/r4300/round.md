# warm 4300 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 8.600e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 2 8 9 3 / 11 6 4 1 / 0 5 7 10

PPO: 0:0.027 1:0.081 2:0.121 3:0.232 4:0.138 5:0.146 6:-0.003 7:0.187 8:0.079 9:0.139 10:0.306 11:0.013

Reward terms, mean per network seat: dense +106.75, taken_out -8.15, place +0.00, idle -0.58, star_denied -1.80, wasted -3.75, total +92.47, idle windows 1.2, shots 87.8, wasted 74.9, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 149007104  ended tick 1200

2/pierce P1 57 (k5 s21 L0 d3) | 8/shield P4 16 (k0 s7 L1 d2) | 9/boost P2 46 (k2 s19 L1 d2) | 3/cloak P3 29 (k3 s10 L0 d3)

m1 tally  kills=10 deaths=10 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 pierce | pierce | P1 | 57 | 5 | 21 | 0 | 3 | 0 | 96 | 81 | 0 | 0 | False | 1 | 170.50 |
| 1 | 8 net 8 shield | shield | P4 | 16 | 0 | 7 | 1 | 2 | 0 | 102 | 92 | 2 | 1 | True | 1 | 33.78 |
| 2 | 9 net 9 boost | boost | P2 | 46 | 2 | 19 | 1 | 2 | 0 | 100 | 86 | 0 | 3 | True | 1 | 149.68 |
| 3 | 3 net 3 cloak | cloak | P3 | 29 | 3 | 10 | 0 | 3 | 0 | 75 | 65 | 0 | 0 | False | 0 | 63.47 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | +168.00 | +15.00 | -4.50 | -10.70 | +9.00 | -0.50 | -1.75 | +0.00 | -4.05 | +170.50 |
| 1 | 8 | +56.00 | +0.00 | -4.00 | -7.12 | -9.00 | -0.50 | -2.50 | +5.50 | -4.60 | +33.78 |
| 2 | 9 | +152.00 | +6.00 | -3.00 | -7.12 | +3.00 | -0.50 | -1.90 | +5.50 | -4.30 | +149.68 |
| 3 | 3 | +80.00 | +9.00 | -4.50 | -12.68 | -3.00 | +0.00 | -2.10 | +0.00 | -3.25 | +63.47 |

Highlights:
- t70 star bot 8 (seat 1)
- t79 star bot 8 (seat 1)
- t88 star bot 8 (seat 1)
- t104 star bot 3 (seat 3)
- t127 star bot 2 (seat 0)
- t133 star bot 3 (seat 3)
- t169 star bot 9 (seat 2)
- t186 died bot 3 (seat 3) lives left 2
- t186 kill bot 9 (seat 2) → bot 3 (seat 3)
- t200 died bot 8 (seat 1) lives left 2
- t200 kill bot 2 (seat 0) → bot 8 (seat 1)
- t225 star bot 9 (seat 2)
- t305 died bot 3 (seat 3) lives left 1
- t305 kill bot 2 (seat 0) → bot 3 (seat 3)
- t501 died bot 9 (seat 2) lives left 2
- t501 kill bot 3 (seat 3) → bot 9 (seat 2)
- t544 died bot 2 (seat 0) lives left 2
- t544 kill bot 3 (seat 3) → bot 2 (seat 0)
- t635 died bot 8 (seat 1) lives left 1
- t635 kill bot 2 (seat 0) → bot 8 (seat 1)
- t795 died bot 2 (seat 0) lives left 1
- t795 kill bot 3 (seat 3) → bot 2 (seat 0)
- t979 died bot 9 (seat 2) lives left 1
- t979 kill bot 2 (seat 0) → bot 9 (seat 2)
- t1022 died bot 3 (seat 3) lives left 0
- t1022 kill bot 2 (seat 0) → bot 3 (seat 3)
- t1121 died bot 2 (seat 0) lives left 0
- t1121 kill bot 9 (seat 2) → bot 2 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 837914359  ended tick 1200

11/cloak P4 19 (k1 s8 L0 d3) | 6/pierce P2 40 (k4 s13 L1 d2) | 4/shield P3 31 (k1 s13 L1 d2) | 1/boost P1 45 (k3 s17 L1 d2)

m2 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 11 net 11 cloak | cloak | P4 | 19 | 1 | 8 | 0 | 3 | 0 | 87 | 76 | 0 | 0 | False | 1 | 35.52 |
| 1 | 6 net 6 pierce | pierce | P2 | 40 | 4 | 13 | 1 | 2 | 0 | 105 | 84 | 0 | 3 | True | 0 | 108.78 |
| 2 | 4 net 4 shield | shield | P3 | 31 | 1 | 13 | 1 | 2 | 0 | 56 | 47 | 0 | 3 | True | 1 | 93.41 |
| 3 | 1 net 1 boost | boost | P1 | 45 | 3 | 17 | 1 | 2 | 0 | 76 | 62 | 0 | 1 | True | 1 | 141.58 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 11 | +64.00 | +3.00 | -5.00 | -11.18 | -9.00 | -0.50 | -2.00 | +0.00 | -3.80 | +35.52 |
| 1 | 6 | +104.00 | +12.00 | -3.00 | -7.12 | +3.00 | +0.00 | -1.90 | +6.00 | -4.20 | +108.78 |
| 2 | 4 | +104.00 | +3.00 | -3.50 | -6.84 | -3.00 | -0.50 | -1.90 | +4.50 | -2.35 | +93.41 |
| 3 | 1 | +136.00 | +9.00 | -5.00 | -7.12 | +9.00 | -0.50 | -1.70 | +5.00 | -3.10 | +141.58 |

Highlights:
- t72 star bot 1 (seat 3)
- t77 star bot 6 (seat 1)
- t84 star bot 11 (seat 0)
- t100 star bot 4 (seat 2)
- t110 star bot 4 (seat 2)
- t150 star bot 4 (seat 2)
- t165 star bot 1 (seat 3)
- t184 died bot 1 (seat 3) lives left 2
- t184 kill bot 4 (seat 2) → bot 1 (seat 3)
- t250 star bot 6 (seat 1)
- t299 died bot 4 (seat 2) lives left 2
- t299 kill bot 1 (seat 3) → bot 4 (seat 2)
- t518 died bot 6 (seat 1) lives left 2
- t518 kill bot 1 (seat 3) → bot 6 (seat 1)
- t622 died bot 1 (seat 3) lives left 1
- t622 kill bot 6 (seat 1) → bot 1 (seat 3)
- t639 died bot 11 (seat 0) lives left 2
- t639 kill bot 6 (seat 1) → bot 11 (seat 0)
- t805 died bot 11 (seat 0) lives left 1
- t805 kill bot 6 (seat 1) → bot 11 (seat 0)
- t982 died bot 6 (seat 1) lives left 1
- t982 kill bot 11 (seat 0) → bot 6 (seat 1)
- t1097 died bot 11 (seat 0) lives left 0
- t1097 kill bot 6 (seat 1) → bot 11 (seat 0)
- t1136 died bot 4 (seat 2) lives left 1
- t1136 kill bot 1 (seat 3) → bot 4 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 3  seed 932433962  ended tick 1200

0/shield P3 20 (k2 s5 L2 d1) | 5/boost P1 44 (k2 s17 L2 d1) | 7/cloak P2 39 (k3 s14 L1 d2) | 10/pierce P4 14 (k0 s7 L0 d3)

m3 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P3 | 20 | 2 | 5 | 2 | 1 | 0 | 106 | 91 | 0 | 1 | True | 1 | 34.49 |
| 1 | 5 net 5 boost | boost | P1 | 44 | 2 | 17 | 2 | 1 | 0 | 104 | 88 | 1 | 0 | False | 1 | 141.66 |
| 2 | 7 net 7 cloak | cloak | P2 | 39 | 3 | 14 | 1 | 2 | 0 | 80 | 63 | 0 | 2 | True | 4 | 113.78 |
| 3 | 10 net 10 pierce | pierce | P4 | 14 | 0 | 7 | 0 | 3 | 0 | 67 | 64 | 0 | 0 | False | 2 | 22.98 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +40.00 | +6.00 | -3.00 | -3.56 | -3.00 | -0.50 | -1.90 | +5.00 | -4.55 | +34.49 |
| 1 | 5 | +136.00 | +6.00 | -2.00 | -2.14 | +9.00 | -0.50 | -1.30 | +1.00 | -4.40 | +141.66 |
| 2 | 7 | +112.00 | +9.00 | -3.50 | -7.12 | +3.00 | -2.00 | -1.45 | +7.00 | -3.15 | +113.78 |
| 3 | 10 | +56.00 | +0.00 | -4.50 | -15.12 | -9.00 | -1.00 | -1.20 | +1.00 | -3.20 | +22.98 |

Highlights:
- t103 star bot 0 (seat 0)
- t152 star bot 0 (seat 0)
- t192 star bot 10 (seat 3)
- t221 star bot 10 (seat 3)
- t262 star bot 5 (seat 1)
- t265 star bot 10 (seat 3)
- t318 star bot 10 (seat 3)
- t328 star bot 7 (seat 2)
- t388 died bot 10 (seat 3) lives left 2
- t388 kill bot 7 (seat 2) → bot 10 (seat 3)
- t632 died bot 10 (seat 3) lives left 1
- t632 kill bot 0 (seat 0) → bot 10 (seat 3)
- t709 died bot 7 (seat 2) lives left 2
- t709 kill bot 0 (seat 0) → bot 7 (seat 2)
- t839 died bot 0 (seat 0) lives left 2
- t839 kill bot 7 (seat 2) → bot 0 (seat 0)
- t900 died bot 10 (seat 3) lives left 0
- t900 kill bot 5 (seat 1) → bot 10 (seat 3)
- t985 died bot 7 (seat 2) lives left 1
- t985 kill bot 5 (seat 1) → bot 7 (seat 2)
- t1193 died bot 5 (seat 1) lives left 2
- t1193 kill bot 7 (seat 2) → bot 5 (seat 1)
- later star pickups omitted (kept the first 8)
