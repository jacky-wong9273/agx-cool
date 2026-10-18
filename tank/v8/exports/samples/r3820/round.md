# warm 3820 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 7.640e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 1 3 0 6 / 4 2 5 11 / 7 10 8 9

PPO: 0:0.335 1:0.060 2:0.106 3:0.185 4:0.044 5:0.042 6:0.301 7:0.078 8:0.001 9:0.017 10:0.002 11:0.095

Reward terms, mean per network seat: dense +87.96, taken_out -13.26, place +0.00, idle -0.21, star_denied -1.40, wasted -3.07, total +70.02, idle windows 0.4, shots 71.2, wasted 61.3, self hits 0.58.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 494334124  ended tick 638

1/boost P3 25 (k1 s10 L1 d2) | 3/cloak P1 33 (k5 s9 L0 d3) | 0/shield P2 30 (k2 s12 L0 d3) | 6/pierce P4 8 (k2 s1 L0 d3)

m1 tally  kills=10 deaths=11 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 boost | boost | P3 | 25 | 1 | 10 | 1 | 2 | 0 | 57 | 42 | 0 | 3 | True | 0 | 72.68 |
| 1 | 3 net 3 cloak | cloak | P1 | 33 | 5 | 9 | 0 | 3 | 1 | 56 | 45 | 2 | 0 | False | 1 | 67.24 |
| 2 | 0 net 0 shield | shield | P2 | 30 | 2 | 12 | 0 | 3 | 0 | 57 | 50 | 0 | 0 | False | 1 | 75.38 |
| 3 | 6 net 6 pierce | pierce | P4 | 8 | 2 | 1 | 0 | 3 | 0 | 47 | 34 | 1 | 0 | False | 0 | -24.37 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | +80.00 | +3.00 | -3.00 | -7.12 | -3.00 | +0.00 | -1.10 | +6.00 | -2.10 | +72.68 |
| 1 | 3 | +72.00 | +15.00 | -4.50 | -20.36 | +9.00 | -0.50 | -1.15 | +0.00 | -2.25 | +67.24 |
| 2 | 0 | +96.00 | +6.00 | -4.50 | -21.12 | +3.00 | -0.50 | -1.00 | +0.00 | -2.50 | +75.38 |
| 3 | 6 | +8.00 | +6.00 | -4.50 | -21.72 | -9.00 | +0.00 | -1.45 | +0.00 | -1.70 | -24.37 |

Highlights:
- t72 star bot 3 (seat 1)
- t81 star bot 1 (seat 0)
- t99 star bot 0 (seat 2)
- t103 star bot 3 (seat 1)
- t106 died bot 0 (seat 2) lives left 2
- t106 kill bot 3 (seat 1) → bot 0 (seat 2)
- t122 star bot 3 (seat 1)
- t144 star bot 1 (seat 0)
- t164 star bot 6 (seat 3)
- t178 star bot 1 (seat 0)
- t205 died bot 6 (seat 3) lives left 2
- t205 kill bot 0 (seat 2) → bot 6 (seat 3)
- t247 died bot 3 (seat 1) lives left 2 (own_shell)
- t334 died bot 1 (seat 0) lives left 2
- t334 kill bot 6 (seat 3) → bot 1 (seat 0)
- t402 died bot 6 (seat 3) lives left 1
- t402 kill bot 3 (seat 1) → bot 6 (seat 3)
- t410 died bot 0 (seat 2) lives left 1
- t410 kill bot 3 (seat 1) → bot 0 (seat 2)
- t477 died bot 3 (seat 1) lives left 1
- t477 kill bot 6 (seat 3) → bot 3 (seat 1)
- t487 died bot 1 (seat 0) lives left 1
- t487 kill bot 0 (seat 2) → bot 1 (seat 0)
- t570 died bot 6 (seat 3) lives left 0
- t570 kill bot 3 (seat 1) → bot 6 (seat 3)
- t600 died bot 0 (seat 2) lives left 0
- t600 kill bot 3 (seat 1) → bot 0 (seat 2)
- t638 died bot 3 (seat 1) lives left 0
- t638 kill bot 1 (seat 0) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 379618578  ended tick 1141

4/shield P2 38 (k4 s13 L0 d3) | 2/pierce P4 12 (k0 s6 L0 d3) | 5/boost P1 40 (k4 s13 L1 d2) | 11/cloak P3 24 (k2 s9 L0 d3)

m2 tally  kills=10 deaths=11 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 shield | shield | P2 | 38 | 4 | 13 | 0 | 3 | 0 | 106 | 94 | 1 | 0 | False | 1 | 97.60 |
| 1 | 2 net 2 pierce | pierce | P4 | 12 | 0 | 6 | 0 | 3 | 1 | 57 | 56 | 2 | 0 | False | 0 | 9.36 |
| 2 | 5 net 5 boost | boost | P1 | 40 | 4 | 13 | 1 | 2 | 0 | 102 | 81 | 0 | 2 | True | 0 | 114.43 |
| 3 | 11 net 11 cloak | cloak | P3 | 24 | 2 | 9 | 0 | 3 | 0 | 55 | 49 | 1 | 0 | False | 0 | 50.16 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | +104.00 | +12.00 | -4.50 | -10.30 | +3.00 | -0.50 | -1.40 | +0.00 | -4.70 | +97.60 |
| 1 | 2 | +48.00 | +0.00 | -4.50 | -21.54 | -9.00 | +0.00 | -0.80 | +0.00 | -2.80 | +9.36 |
| 2 | 5 | +104.00 | +12.00 | -3.50 | -7.12 | +9.00 | +0.00 | -1.40 | +5.50 | -4.05 | +114.43 |
| 3 | 11 | +72.00 | +6.00 | -4.50 | -16.64 | -3.00 | +0.00 | -1.25 | +0.00 | -2.45 | +50.16 |

Highlights:
- t56 star bot 5 (seat 2)
- t59 star bot 2 (seat 1)
- t59 star bot 11 (seat 3)
- t110 star bot 5 (seat 2)
- t118 star bot 2 (seat 1)
- t151 star bot 11 (seat 3)
- t162 died bot 11 (seat 3) lives left 2
- t162 kill bot 4 (seat 0) → bot 11 (seat 3)
- t176 star bot 5 (seat 2)
- t178 star bot 4 (seat 0)
- t232 died bot 2 (seat 1) lives left 2
- t232 kill bot 4 (seat 0) → bot 2 (seat 1)
- t241 died bot 5 (seat 2) lives left 2
- t241 kill bot 11 (seat 3) → bot 5 (seat 2)
- t377 died bot 11 (seat 3) lives left 1
- t377 kill bot 4 (seat 0) → bot 11 (seat 3)
- t413 died bot 4 (seat 0) lives left 2
- t413 kill bot 5 (seat 2) → bot 4 (seat 0)
- t440 died bot 2 (seat 1) lives left 1
- t440 kill bot 5 (seat 2) → bot 2 (seat 1)
- t469 died bot 5 (seat 2) lives left 1
- t469 kill bot 11 (seat 3) → bot 5 (seat 2)
- t579 died bot 2 (seat 1) lives left 0 (own_shell)
- t824 died bot 11 (seat 3) lives left 0
- t824 kill bot 4 (seat 0) → bot 11 (seat 3)
- t903 died bot 4 (seat 0) lives left 1
- t903 kill bot 5 (seat 2) → bot 4 (seat 0)
- t1141 died bot 4 (seat 0) lives left 0
- t1141 kill bot 5 (seat 2) → bot 4 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 637708388  ended tick 1200

7/cloak P3 31 (k1 s13 L1 d2) | 10/pierce P4 26 (k0 s12 L1 d2) | 8/shield P2 34 (k4 s11 L0 d3) | 9/boost P1 42 (k4 s14 L1 d2)

m3 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P3 | 31 | 1 | 13 | 1 | 2 | 0 | 50 | 45 | 0 | 2 | True | 1 | 95.78 |
| 1 | 10 net 10 pierce | pierce | P4 | 26 | 0 | 12 | 1 | 2 | 0 | 100 | 96 | 0 | 1 | True | 0 | 76.18 |
| 2 | 8 net 8 shield | shield | P2 | 34 | 4 | 11 | 0 | 3 | 0 | 88 | 75 | 0 | 0 | False | 0 | 82.17 |
| 3 | 9 net 9 boost | boost | P1 | 42 | 4 | 14 | 1 | 2 | 0 | 80 | 69 | 0 | 3 | True | 1 | 123.63 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +104.00 | +3.00 | -3.50 | -7.12 | -3.00 | -0.50 | -1.85 | +7.00 | -2.25 | +95.78 |
| 1 | 10 | +96.00 | +0.00 | -4.00 | -7.12 | -9.00 | +0.00 | -1.90 | +7.00 | -4.80 | +76.18 |
| 2 | 8 | +88.00 | +12.00 | -4.50 | -11.88 | +3.00 | +0.00 | -1.70 | +1.00 | -3.75 | +82.17 |
| 3 | 9 | +112.00 | +12.00 | -3.00 | -7.12 | +9.00 | -0.50 | -1.80 | +6.50 | -3.45 | +123.63 |

Highlights:
- t80 star bot 10 (seat 1)
- t83 star bot 8 (seat 2)
- t102 star bot 10 (seat 1)
- t109 star bot 8 (seat 2)
- t156 star bot 8 (seat 2)
- t158 star bot 9 (seat 3)
- t199 star bot 10 (seat 1)
- t219 star bot 7 (seat 0)
- t225 died bot 10 (seat 1) lives left 2
- t225 kill bot 8 (seat 2) → bot 10 (seat 1)
- t242 died bot 7 (seat 0) lives left 2
- t242 kill bot 8 (seat 2) → bot 7 (seat 0)
- t263 died bot 8 (seat 2) lives left 2
- t263 kill bot 9 (seat 3) → bot 8 (seat 2)
- t388 died bot 9 (seat 3) lives left 2
- t388 kill bot 7 (seat 0) → bot 9 (seat 3)
- t454 died bot 10 (seat 1) lives left 1
- t454 kill bot 8 (seat 2) → bot 10 (seat 1)
- t671 died bot 8 (seat 2) lives left 1
- t671 kill bot 9 (seat 3) → bot 8 (seat 2)
- t769 died bot 7 (seat 0) lives left 1
- t769 kill bot 9 (seat 3) → bot 7 (seat 0)
- t854 died bot 9 (seat 3) lives left 1
- t854 kill bot 8 (seat 2) → bot 9 (seat 3)
- t1062 died bot 8 (seat 2) lives left 0
- t1062 kill bot 9 (seat 3) → bot 8 (seat 2)
- later star pickups omitted (kept the first 8)
