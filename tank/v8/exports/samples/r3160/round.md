# warm 3160 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.320e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 3 4 10 1 / 0 11 9 2 / 7 6 8 5

PPO: 0:0.138 1:0.106 2:0.034 3:0.113 4:-0.005 5:0.064 6:0.018 7:0.097 8:0.149 9:0.200 10:0.051 11:0.102

Reward terms, mean per network seat: dense +103.75, taken_out -4.51, place +0.00, idle -1.50, star_denied -1.78, wasted -3.25, total +92.72, idle windows 3.0, shots 72.8, wasted 64.9, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 560669673  ended tick 1200

3/cloak P4 6 (k0 s0 L3 d0) | 4/shield P2 33 (k1 s12 L3 d0) | 10/pierce P3 22 (k0 s9 L2 d1) | 1/boost P1 49 (k1 s21 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 cloak | cloak | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 39 | 39 | 0 | 3 | True | 23 | -17.55 |
| 1 | 4 net 4 shield | shield | P2 | 33 | 1 | 12 | 3 | 0 | 0 | 38 | 32 | 0 | 1 | True | 8 | 100.90 |
| 2 | 10 net 10 pierce | pierce | P3 | 22 | 0 | 9 | 2 | 1 | 0 | 100 | 92 | 0 | 2 | True | 2 | 61.69 |
| 3 | 1 net 1 boost | boost | P1 | 49 | 1 | 21 | 2 | 1 | 0 | 90 | 81 | 0 | 3 | True | 1 | 174.34 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 3 | +0.00 | +0.00 | +0.00 | +0.00 | -9.00 | -11.50 | -2.10 | +7.00 | -1.95 | -17.55 |
| 1 | 4 | +96.00 | +3.00 | -1.00 | +0.00 | +3.00 | -4.00 | -1.50 | +7.00 | -1.60 | +100.90 |
| 2 | 10 | +72.00 | +0.00 | -2.00 | -3.56 | -3.00 | -1.00 | -1.65 | +5.50 | -4.60 | +61.69 |
| 3 | 1 | +168.00 | +3.00 | -1.50 | -3.56 | +9.00 | -0.50 | -1.05 | +5.00 | -4.05 | +174.34 |

Highlights:
- t118 star bot 1 (seat 3)
- t182 star bot 1 (seat 3)
- t276 star bot 10 (seat 2)
- t312 star bot 10 (seat 2)
- t317 star bot 1 (seat 3)
- t328 star bot 1 (seat 3)
- t370 star bot 10 (seat 2)
- t378 star bot 1 (seat 3)
- t697 died bot 10 (seat 2) lives left 2
- t697 kill bot 1 (seat 3) → bot 10 (seat 2)
- t1057 died bot 1 (seat 3) lives left 2
- t1057 kill bot 4 (seat 1) → bot 1 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 816691993  ended tick 1200

0/shield P2 32 (k2 s11 L2 d1) | 11/cloak P1 52 (k0 s23 L3 d0) | 9/boost P3 32 (k0 s14 L2 d1) | 2/pierce P4 27 (k1 s10 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 32 | 2 | 11 | 2 | 1 | 0 | 80 | 69 | 0 | 1 | True | 1 | 87.14 |
| 1 | 11 net 11 cloak | cloak | P1 | 52 | 0 | 23 | 3 | 0 | 0 | 38 | 34 | 0 | 1 | True | 0 | 194.05 |
| 2 | 9 net 9 boost | boost | P3 | 32 | 0 | 14 | 2 | 1 | 0 | 94 | 87 | 0 | 1 | True | 0 | 104.39 |
| 3 | 2 net 2 pierce | pierce | P4 | 27 | 1 | 10 | 2 | 1 | 0 | 56 | 53 | 0 | 3 | True | 0 | 69.39 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +88.00 | +6.00 | -2.50 | -3.56 | +0.00 | -0.50 | -2.35 | +5.50 | -3.45 | +87.14 |
| 1 | 11 | +184.00 | +0.00 | -1.00 | +0.00 | +9.00 | +0.00 | -1.75 | +5.50 | -1.70 | +194.05 |
| 2 | 9 | +112.00 | +0.00 | -2.50 | -3.56 | +0.00 | +0.00 | -2.20 | +5.00 | -4.35 | +104.39 |
| 3 | 2 | +80.00 | +3.00 | -1.50 | -3.56 | -9.00 | +0.00 | -2.40 | +5.50 | -2.65 | +69.39 |

Highlights:
- t66 star bot 2 (seat 3)
- t80 star bot 11 (seat 1)
- t112 star bot 11 (seat 1)
- t116 star bot 2 (seat 3)
- t137 star bot 0 (seat 0)
- t158 star bot 11 (seat 1)
- t202 star bot 11 (seat 1)
- t237 died bot 0 (seat 0) lives left 2
- t237 kill bot 2 (seat 3) → bot 0 (seat 0)
- t293 star bot 9 (seat 2)
- t499 died bot 9 (seat 2) lives left 2
- t499 kill bot 0 (seat 0) → bot 9 (seat 2)
- t933 died bot 2 (seat 3) lives left 2
- t933 kill bot 0 (seat 0) → bot 2 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 3  seed 467559646  ended tick 1200

7/cloak P2 35 (k3 s13 L0 d3) | 6/pierce P4 23 (k1 s10 L0 d3) | 8/shield P1 40 (k2 s15 L2 d1) | 5/boost P3 28 (k2 s9 L2 d1)

m3 tally  kills=8 deaths=8 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P2 | 35 | 3 | 13 | 0 | 3 | 0 | 81 | 67 | 0 | 0 | False | 0 | 94.05 |
| 1 | 6 net 6 pierce | pierce | P4 | 23 | 1 | 10 | 0 | 3 | 0 | 73 | 65 | 0 | 0 | False | 0 | 48.30 |
| 2 | 8 net 8 shield | shield | P1 | 40 | 2 | 15 | 2 | 1 | 0 | 103 | 93 | 0 | 3 | True | 0 | 128.69 |
| 3 | 5 net 5 boost | boost | P3 | 28 | 2 | 9 | 2 | 1 | 0 | 82 | 67 | 0 | 2 | True | 1 | 67.19 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +104.00 | +9.00 | -4.50 | -12.60 | +3.00 | +0.00 | -1.50 | +0.00 | -3.35 | +94.05 |
| 1 | 6 | +80.00 | +3.00 | -4.50 | -16.60 | -9.00 | +0.00 | -1.35 | +0.00 | -3.25 | +48.30 |
| 2 | 8 | +120.00 | +6.00 | -1.50 | -3.56 | +9.00 | +0.00 | -1.60 | +5.00 | -4.65 | +128.69 |
| 3 | 5 | +72.00 | +6.00 | -2.50 | -3.56 | -3.00 | -0.50 | -1.90 | +4.00 | -3.35 | +67.19 |

Highlights:
- t67 star bot 6 (seat 1)
- t87 star bot 7 (seat 0)
- t103 star bot 7 (seat 0)
- t109 star bot 6 (seat 1)
- t138 star bot 5 (seat 3)
- t152 star bot 6 (seat 1)
- t155 star bot 7 (seat 0)
- t204 star bot 8 (seat 2)
- t258 died bot 6 (seat 1) lives left 2
- t258 kill bot 8 (seat 2) → bot 6 (seat 1)
- t271 died bot 5 (seat 3) lives left 2
- t271 kill bot 7 (seat 0) → bot 5 (seat 3)
- t420 died bot 7 (seat 0) lives left 2
- t420 kill bot 5 (seat 3) → bot 7 (seat 0)
- t565 died bot 6 (seat 1) lives left 1
- t565 kill bot 7 (seat 0) → bot 6 (seat 1)
- t671 died bot 8 (seat 2) lives left 2
- t671 kill bot 7 (seat 0) → bot 8 (seat 2)
- t697 died bot 7 (seat 0) lives left 1
- t697 kill bot 6 (seat 1) → bot 7 (seat 0)
- t826 died bot 6 (seat 1) lives left 0
- t826 kill bot 8 (seat 2) → bot 6 (seat 1)
- t1026 died bot 7 (seat 0) lives left 0
- t1026 kill bot 5 (seat 3) → bot 7 (seat 0)
- later star pickups omitted (kept the first 8)
