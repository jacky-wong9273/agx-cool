# warm 3700 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 7.400e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 11 8 5 10 / 6 3 4 9 / 7 2 1 0

PPO: 0:0.164 1:0.014 2:0.191 3:0.119 4:0.120 5:0.217 6:0.073 7:-0.076 8:0.160 9:0.344 10:0.158 11:0.051

Reward terms, mean per network seat: dense +103.50, taken_out -10.44, place +0.00, idle -0.42, star_denied -1.58, wasted -3.18, total +87.89, idle windows 0.8, shots 76.4, wasted 63.6, self hits 0.83.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 223269356  ended tick 1200

11/cloak P1 54 (k4 s20 L1 d2) | 8/shield P2 41 (k3 s15 L1 d2) | 5/boost P4 21 (k1 s9 L0 d3) | 10/pierce P3 29 (k1 s13 L0 d3)

m1 tally  kills=9 deaths=10 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 11 net 11 cloak | cloak | P1 | 54 | 4 | 20 | 1 | 2 | 0 | 89 | 68 | 2 | 2 | True | 1 | 170.63 |
| 1 | 8 net 8 shield | shield | P2 | 41 | 3 | 15 | 1 | 2 | 1 | 103 | 90 | 3 | 2 | True | 0 | 120.78 |
| 2 | 5 net 5 boost | boost | P4 | 21 | 1 | 9 | 0 | 3 | 0 | 52 | 42 | 0 | 0 | False | 0 | 39.96 |
| 3 | 10 net 10 pierce | pierce | P3 | 29 | 1 | 13 | 0 | 3 | 0 | 78 | 70 | 0 | 0 | False | 0 | 79.63 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 11 | +160.00 | +12.00 | -3.50 | -7.12 | +9.00 | -0.50 | -1.85 | +6.00 | -3.40 | +170.63 |
| 1 | 8 | +120.00 | +9.00 | -3.50 | -7.12 | +3.00 | +0.00 | -2.10 | +6.00 | -4.50 | +120.78 |
| 2 | 5 | +72.00 | +3.00 | -4.50 | -17.84 | -9.00 | +0.00 | -1.60 | +0.00 | -2.10 | +39.96 |
| 3 | 10 | +104.00 | +3.00 | -4.50 | -14.72 | -3.00 | +0.00 | -1.65 | +0.00 | -3.50 | +79.63 |

Highlights:
- t65 star bot 8 (seat 1)
- t67 star bot 5 (seat 2)
- t104 star bot 8 (seat 1)
- t117 star bot 11 (seat 0)
- t118 star bot 5 (seat 2)
- t164 star bot 11 (seat 0)
- t167 star bot 5 (seat 2)
- t171 star bot 10 (seat 3)
- t262 died bot 5 (seat 2) lives left 2
- t262 kill bot 8 (seat 1) → bot 5 (seat 2)
- t303 died bot 10 (seat 3) lives left 2
- t303 kill bot 11 (seat 0) → bot 10 (seat 3)
- t351 died bot 11 (seat 0) lives left 2
- t351 kill bot 5 (seat 2) → bot 11 (seat 0)
- t479 died bot 5 (seat 2) lives left 1
- t479 kill bot 8 (seat 1) → bot 5 (seat 2)
- t520 died bot 8 (seat 1) lives left 2
- t520 kill bot 11 (seat 0) → bot 8 (seat 1)
- t593 died bot 10 (seat 3) lives left 1
- t593 kill bot 11 (seat 0) → bot 10 (seat 3)
- t764 died bot 5 (seat 2) lives left 0
- t764 kill bot 10 (seat 3) → bot 5 (seat 2)
- t872 died bot 8 (seat 1) lives left 1 (own_shell)
- t920 died bot 10 (seat 3) lives left 0
- t920 kill bot 11 (seat 0) → bot 10 (seat 3)
- t1066 died bot 11 (seat 0) lives left 1
- t1066 kill bot 8 (seat 1) → bot 11 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 625955468  ended tick 1200

6/pierce P3 27 (k1 s11 L1 d2) | 3/cloak P1 42 (k6 s11 L1 d2) | 4/shield P2 28 (k2 s11 L0 d3) | 9/boost P4 26 (k0 s13 L0 d3)

m2 tally  kills=9 deaths=10 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P3 | 27 | 1 | 11 | 1 | 2 | 0 | 100 | 78 | 0 | 3 | True | 0 | 76.81 |
| 1 | 3 net 3 cloak | cloak | P1 | 42 | 6 | 11 | 1 | 2 | 1 | 79 | 57 | 2 | 2 | True | 1 | 104.28 |
| 2 | 4 net 4 shield | shield | P2 | 28 | 2 | 11 | 0 | 3 | 0 | 99 | 87 | 1 | 0 | False | 2 | 75.22 |
| 3 | 9 net 9 boost | boost | P4 | 26 | 0 | 13 | 0 | 3 | 0 | 6 | 5 | 0 | 0 | False | 0 | 73.57 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +88.00 | +3.00 | -3.00 | -7.04 | -3.00 | +0.00 | -1.75 | +4.50 | -3.90 | +76.81 |
| 1 | 3 | +88.00 | +18.00 | -3.50 | -7.12 | +9.00 | -0.50 | -1.75 | +5.00 | -2.85 | +104.28 |
| 2 | 4 | +88.00 | +6.00 | -4.50 | -10.28 | +3.00 | -1.00 | -1.65 | +0.00 | -4.35 | +75.22 |
| 3 | 9 | +104.00 | +0.00 | -5.00 | -14.98 | -9.00 | +0.00 | -1.20 | +0.00 | -0.25 | +73.57 |

Highlights:
- t62 star bot 9 (seat 3)
- t105 star bot 9 (seat 3)
- t119 star bot 6 (seat 0)
- t163 star bot 3 (seat 1)
- t178 star bot 9 (seat 3)
- t194 star bot 3 (seat 1)
- t213 star bot 3 (seat 1)
- t218 star bot 4 (seat 2)
- t370 died bot 9 (seat 3) lives left 2
- t370 kill bot 3 (seat 1) → bot 9 (seat 3)
- t526 died bot 4 (seat 2) lives left 2
- t526 kill bot 3 (seat 1) → bot 4 (seat 2)
- t595 died bot 3 (seat 1) lives left 2
- t595 kill bot 6 (seat 0) → bot 3 (seat 1)
- t644 died bot 9 (seat 3) lives left 1
- t644 kill bot 3 (seat 1) → bot 9 (seat 3)
- t659 died bot 6 (seat 0) lives left 2
- t659 kill bot 3 (seat 1) → bot 6 (seat 0)
- t837 died bot 4 (seat 2) lives left 1
- t837 kill bot 3 (seat 1) → bot 4 (seat 2)
- t875 died bot 3 (seat 1) lives left 1 (own_shell)
- t907 died bot 9 (seat 3) lives left 0
- t907 kill bot 4 (seat 2) → bot 9 (seat 3)
- t1126 died bot 6 (seat 0) lives left 1
- t1126 kill bot 4 (seat 2) → bot 6 (seat 0)
- t1142 died bot 4 (seat 2) lives left 0
- t1142 kill bot 3 (seat 1) → bot 4 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 3  seed 466374192  ended tick 1200

7/cloak P3 32 (k2 s12 L1 d2) | 2/pierce P4 8 (k0 s4 L0 d3) | 1/boost P1 44 (k2 s17 L2 d1) | 0/shield P2 34 (k4 s10 L1 d2)

m3 tally  kills=8 deaths=8 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P3 | 32 | 2 | 12 | 1 | 2 | 0 | 69 | 62 | 0 | 2 | True | 1 | 89.73 |
| 1 | 2 net 2 pierce | pierce | P4 | 8 | 0 | 4 | 0 | 3 | 0 | 47 | 43 | 1 | 0 | False | 1 | -5.25 |
| 2 | 1 net 1 boost | boost | P1 | 44 | 2 | 17 | 2 | 1 | 0 | 102 | 88 | 0 | 1 | True | 1 | 144.74 |
| 3 | 0 net 0 shield | shield | P2 | 34 | 4 | 10 | 1 | 2 | 0 | 93 | 73 | 1 | 2 | True | 3 | 84.58 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +96.00 | +6.00 | -3.50 | -7.12 | -3.00 | -0.50 | -1.55 | +6.50 | -3.10 | +89.73 |
| 1 | 2 | +32.00 | +0.00 | -4.50 | -21.20 | -9.00 | -0.50 | -0.90 | +1.00 | -2.15 | -5.25 |
| 2 | 1 | +136.00 | +6.00 | -2.50 | -3.56 | +9.00 | -0.50 | -1.30 | +6.00 | -4.40 | +144.74 |
| 3 | 0 | +80.00 | +12.00 | -4.00 | -7.12 | +3.00 | -1.50 | -1.65 | +7.50 | -3.65 | +84.58 |

Highlights:
- t73 star bot 1 (seat 2)
- t83 star bot 7 (seat 0)
- t106 star bot 7 (seat 0)
- t149 star bot 2 (seat 1)
- t163 star bot 0 (seat 3)
- t163 died bot 7 (seat 0) lives left 2
- t163 kill bot 1 (seat 2) → bot 7 (seat 0)
- t166 star bot 1 (seat 2)
- t191 star bot 0 (seat 3)
- t191 died bot 2 (seat 1) lives left 2
- t191 kill bot 0 (seat 3) → bot 2 (seat 1)
- t215 star bot 1 (seat 2)
- t338 died bot 0 (seat 3) lives left 2
- t338 kill bot 1 (seat 2) → bot 0 (seat 3)
- t473 died bot 2 (seat 1) lives left 1
- t473 kill bot 7 (seat 0) → bot 2 (seat 1)
- t596 died bot 2 (seat 1) lives left 0
- t596 kill bot 0 (seat 3) → bot 2 (seat 1)
- t779 died bot 1 (seat 2) lives left 2
- t779 kill bot 0 (seat 3) → bot 1 (seat 2)
- t831 died bot 7 (seat 0) lives left 1
- t831 kill bot 0 (seat 3) → bot 7 (seat 0)
- t906 died bot 0 (seat 3) lives left 1
- t906 kill bot 7 (seat 0) → bot 0 (seat 3)
- later star pickups omitted (kept the first 8)
