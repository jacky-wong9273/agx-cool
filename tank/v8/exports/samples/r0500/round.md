# warm 500 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.000e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 6 11 1 0 / 3 9 10 8 / 7 4 2 5

PPO: 0:0.281 1:0.035 2:0.269 3:0.062 4:0.255 5:0.144 6:0.071 7:-0.011 8:0.102 9:0.131 10:0.083 11:0.036

Reward terms, mean per network seat: dense +71.46, taken_out -4.20, place +0.00, idle -1.88, star_denied -1.22, wasted -3.88, total +60.29, idle windows 3.8, shots 88.7, wasted 77.6, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 67492469  ended tick 1200

6/pierce P1 32 (k2 s11 L2 d1) | 11/cloak P4 14 (k2 s2 L2 d1) | 1/boost P2 23 (k1 s8 L2 d1) | 0/shield P3 16 (k0 s8 L0 d3)

m1 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P1 | 32 | 2 | 11 | 2 | 1 | 0 | 105 | 86 | 0 | 1 | True | 3 | 95.24 |
| 1 | 11 net 11 cloak | cloak | P4 | 14 | 2 | 2 | 2 | 1 | 0 | 99 | 84 | 0 | 2 | True | 5 | 3.89 |
| 2 | 1 net 1 boost | boost | P2 | 23 | 1 | 8 | 2 | 1 | 0 | 101 | 81 | 0 | 3 | True | 4 | 62.84 |
| 3 | 0 net 0 shield | shield | P3 | 16 | 0 | 8 | 0 | 3 | 1 | 53 | 46 | 1 | 0 | False | 2 | 40.81 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +88.00 | +6.00 | -2.50 | -3.56 | +9.00 | -1.50 | -0.90 | +5.00 | -4.30 | +95.24 |
| 1 | 11 | +16.00 | +6.00 | -2.00 | -3.56 | -9.00 | -2.50 | -1.35 | +4.50 | -4.20 | +3.89 |
| 2 | 1 | +64.00 | +3.00 | -1.50 | -3.56 | +3.00 | -2.00 | -1.05 | +5.00 | -4.05 | +62.84 |
| 3 | 0 | +64.00 | +0.00 | -4.50 | -11.44 | -3.00 | -1.00 | -0.95 | +0.00 | -2.30 | +40.81 |

Highlights:
- t182 star bot 0 (seat 3)
- t211 star bot 0 (seat 3)
- t231 star bot 0 (seat 3)
- t265 star bot 0 (seat 3)
- t299 star bot 0 (seat 3)
- t326 star bot 11 (seat 1)
- t348 died bot 0 (seat 3) lives left 2
- t348 kill bot 6 (seat 0) → bot 0 (seat 3)
- t355 star bot 6 (seat 0)
- t382 star bot 6 (seat 0)
- t433 died bot 6 (seat 0) lives left 2
- t433 kill bot 11 (seat 1) → bot 6 (seat 0)
- t564 died bot 0 (seat 3) lives left 1 (own_shell)
- t701 died bot 11 (seat 1) lives left 2
- t701 kill bot 1 (seat 2) → bot 11 (seat 1)
- t1060 died bot 1 (seat 2) lives left 2
- t1060 kill bot 6 (seat 0) → bot 1 (seat 2)
- t1084 died bot 0 (seat 3) lives left 0
- t1084 kill bot 11 (seat 1) → bot 0 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 842019137  ended tick 1200

3/cloak P3 19 (k1 s5 L3 d0) | 9/boost P1 44 (k2 s18 L1 d2) | 10/pierce P2 24 (k2 s8 L1 d2) | 8/shield P4 8 (k0 s2 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 cloak | cloak | P3 | 19 | 1 | 5 | 3 | 0 | 0 | 96 | 86 | 0 | 2 | True | 6 | 37.30 |
| 1 | 9 net 9 boost | boost | P1 | 44 | 2 | 18 | 1 | 2 | 0 | 95 | 79 | 1 | 2 | True | 4 | 148.68 |
| 2 | 10 net 10 pierce | pierce | P2 | 24 | 2 | 8 | 1 | 2 | 0 | 99 | 91 | 0 | 2 | True | 2 | 61.58 |
| 3 | 8 net 8 shield | shield | P4 | 8 | 0 | 2 | 2 | 1 | 0 | 94 | 86 | 0 | 2 | True | 4 | 0.09 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 3 | +40.00 | +3.00 | -0.50 | +0.00 | -3.00 | -3.00 | -1.40 | +6.50 | -4.30 | +37.30 |
| 1 | 9 | +144.00 | +6.00 | -3.50 | -7.12 | +9.00 | -2.00 | -0.75 | +7.00 | -3.95 | +148.68 |
| 2 | 10 | +64.00 | +6.00 | -4.00 | -7.12 | +3.00 | -1.00 | -1.25 | +6.50 | -4.55 | +61.58 |
| 3 | 8 | +16.00 | +0.00 | -2.00 | -3.56 | -9.00 | -2.00 | -1.55 | +6.50 | -4.30 | +0.09 |

Highlights:
- t187 star bot 10 (seat 2)
- t207 star bot 10 (seat 2)
- t209 star bot 9 (seat 1)
- t237 star bot 9 (seat 1)
- t272 star bot 9 (seat 1)
- t339 star bot 9 (seat 1)
- t349 star bot 9 (seat 1)
- t359 star bot 9 (seat 1)
- t419 died bot 9 (seat 1) lives left 2
- t419 kill bot 3 (seat 0) → bot 9 (seat 1)
- t579 died bot 10 (seat 2) lives left 2
- t579 kill bot 9 (seat 1) → bot 10 (seat 2)
- t749 died bot 9 (seat 1) lives left 1
- t749 kill bot 10 (seat 2) → bot 9 (seat 1)
- t943 died bot 8 (seat 3) lives left 2
- t943 kill bot 10 (seat 2) → bot 8 (seat 3)
- t1022 died bot 10 (seat 2) lives left 1
- t1022 kill bot 9 (seat 1) → bot 10 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 3  seed 547403693  ended tick 1200

7/cloak P3 23 (k1 s9 L1 d2) | 4/shield P1 35 (k1 s13 L3 d0) | 2/pierce P4 13 (k1 s3 L2 d1) | 5/boost P2 28 (k0 s11 L3 d0)

m3 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P3 | 23 | 1 | 9 | 1 | 2 | 0 | 89 | 83 | 0 | 2 | True | 5 | 59.88 |
| 1 | 4 net 4 shield | shield | P1 | 35 | 1 | 13 | 3 | 0 | 0 | 34 | 30 | 0 | 1 | True | 1 | 117.35 |
| 2 | 2 net 2 pierce | pierce | P4 | 13 | 1 | 3 | 2 | 1 | 0 | 101 | 90 | 0 | 3 | True | 3 | 8.53 |
| 3 | 5 net 5 boost | boost | P2 | 28 | 0 | 11 | 3 | 0 | 0 | 98 | 89 | 1 | 2 | True | 6 | 87.30 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +72.00 | +3.00 | -3.50 | -7.12 | -3.00 | -2.50 | -1.35 | +6.50 | -4.15 | +59.88 |
| 1 | 4 | +104.00 | +3.00 | -1.00 | +0.00 | +9.00 | -0.50 | -1.15 | +5.50 | -1.50 | +117.35 |
| 2 | 2 | +24.00 | +3.00 | -1.50 | -3.32 | -9.00 | -1.50 | -1.65 | +3.00 | -4.50 | +8.53 |
| 3 | 5 | +88.00 | +0.00 | -1.00 | +0.00 | +3.00 | -3.00 | -1.25 | +6.00 | -4.45 | +87.30 |

Highlights:
- t271 star bot 7 (seat 0)
- t285 star bot 2 (seat 2)
- t312 star bot 4 (seat 1)
- t328 star bot 2 (seat 2)
- t361 star bot 4 (seat 1)
- t364 star bot 7 (seat 0)
- t457 star bot 7 (seat 0)
- t517 star bot 4 (seat 1)
- t592 died bot 7 (seat 0) lives left 2
- t592 kill bot 4 (seat 1) → bot 7 (seat 0)
- t967 died bot 7 (seat 0) lives left 1
- t967 kill bot 2 (seat 2) → bot 7 (seat 0)
- t1134 died bot 2 (seat 2) lives left 2
- t1134 kill bot 7 (seat 0) → bot 2 (seat 2)
- later star pickups omitted (kept the first 8)
