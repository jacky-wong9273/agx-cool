# warm 1640 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 3.280e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 4 5 10 7 / 9 2 3 8 / 1 0 6 11

PPO: 0:0.141 1:0.270 2:0.159 3:0.109 4:0.263 5:0.126 6:0.199 7:0.077 8:0.130 9:0.847 10:0.073 11:0.147

Reward terms, mean per network seat: dense +86.29, taken_out -12.81, place +0.00, idle -0.29, star_denied -1.37, wasted -2.57, total +69.25, idle windows 0.6, shots 63.2, wasted 51.4, self hits 0.50.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 249115739  ended tick 1066

4/shield P2 31 (k3 s11 L0 d3) | 5/boost P1 45 (k3 s18 L0 d3) | 10/pierce P3 19 (k3 s4 L1 d2) | 7/cloak P4 16 (k0 s8 L0 d3)

m1 tally  kills=9 deaths=11 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 shield | shield | P2 | 31 | 3 | 11 | 0 | 3 | 1 | 65 | 50 | 3 | 0 | False | 0 | 78.93 |
| 1 | 5 net 5 boost | boost | P1 | 45 | 3 | 18 | 0 | 3 | 1 | 97 | 85 | 2 | 0 | False | 0 | 140.30 |
| 2 | 10 net 10 pierce | pierce | P3 | 19 | 3 | 4 | 1 | 2 | 0 | 72 | 57 | 0 | 2 | True | 1 | 27.68 |
| 3 | 7 net 7 cloak | cloak | P4 | 16 | 0 | 8 | 0 | 3 | 0 | 17 | 15 | 0 | 0 | False | 1 | 33.77 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | +88.00 | +9.00 | -4.50 | -12.62 | +3.00 | +0.00 | -1.45 | +0.00 | -2.50 | +78.93 |
| 1 | 5 | +144.00 | +9.00 | -4.50 | -11.80 | +9.00 | +0.00 | -1.15 | +0.00 | -4.25 | +140.30 |
| 2 | 10 | +32.00 | +9.00 | -3.50 | -7.12 | -3.00 | -0.50 | -1.85 | +5.50 | -2.85 | +27.68 |
| 3 | 7 | +64.00 | +0.00 | -4.50 | -13.98 | -9.00 | -0.50 | -1.50 | +0.00 | -0.75 | +33.77 |

Highlights:
- t72 star bot 5 (seat 1)
- t108 star bot 7 (seat 3)
- t137 star bot 7 (seat 3)
- t168 star bot 7 (seat 3)
- t169 star bot 5 (seat 1)
- t200 star bot 7 (seat 3)
- t205 star bot 5 (seat 1)
- t211 star bot 5 (seat 1)
- t259 died bot 10 (seat 2) lives left 2
- t259 kill bot 5 (seat 1) → bot 10 (seat 2)
- t432 died bot 7 (seat 3) lives left 2
- t432 kill bot 5 (seat 1) → bot 7 (seat 3)
- t515 died bot 5 (seat 1) lives left 2
- t515 kill bot 10 (seat 2) → bot 5 (seat 1)
- t558 died bot 4 (seat 0) lives left 2 (own_shell)
- t735 died bot 7 (seat 3) lives left 1
- t735 kill bot 4 (seat 0) → bot 7 (seat 3)
- t798 died bot 5 (seat 1) lives left 1
- t798 kill bot 4 (seat 0) → bot 5 (seat 1)
- t844 died bot 10 (seat 2) lives left 1
- t844 kill bot 4 (seat 0) → bot 10 (seat 2)
- t895 died bot 4 (seat 0) lives left 1
- t895 kill bot 10 (seat 2) → bot 4 (seat 0)
- t957 died bot 7 (seat 3) lives left 0
- t957 kill bot 10 (seat 2) → bot 7 (seat 3)
- t1025 died bot 4 (seat 0) lives left 0
- t1025 kill bot 5 (seat 1) → bot 4 (seat 0)
- t1066 died bot 5 (seat 1) lives left 0 (own_shell)
- later star pickups omitted (kept the first 8)

## Match 2  seed 969216621  ended tick 1200

9/boost P4 19 (k3 s5 L0 d3) | 2/pierce P3 24 (k2 s9 L0 d3) | 3/cloak P2 27 (k1 s11 L1 d2) | 8/shield P1 56 (k4 s21 L1 d2)

m2 tally  kills=10 deaths=10 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 net 9 boost | boost | P4 | 19 | 3 | 5 | 0 | 3 | 0 | 54 | 40 | 0 | 0 | False | 0 | 11.49 |
| 1 | 2 net 2 pierce | pierce | P3 | 24 | 2 | 9 | 0 | 3 | 0 | 42 | 31 | 0 | 0 | False | 1 | 54.26 |
| 2 | 3 net 3 cloak | cloak | P2 | 27 | 1 | 11 | 1 | 2 | 0 | 90 | 80 | 0 | 3 | True | 1 | 82.13 |
| 3 | 8 net 8 shield | shield | P1 | 56 | 4 | 21 | 1 | 2 | 0 | 104 | 85 | 0 | 3 | True | 1 | 178.38 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +40.00 | +9.00 | -4.50 | -21.06 | -9.00 | +0.00 | -0.95 | +0.00 | -2.00 | +11.49 |
| 1 | 2 | +72.00 | +6.00 | -5.00 | -11.94 | -3.00 | -0.50 | -1.75 | +0.00 | -1.55 | +54.26 |
| 2 | 3 | +88.00 | +3.00 | -3.00 | -7.12 | +3.00 | -0.50 | -1.75 | +4.50 | -4.00 | +82.13 |
| 3 | 8 | +168.00 | +12.00 | -3.00 | -7.12 | +9.00 | -0.50 | -1.25 | +5.50 | -4.25 | +178.38 |

Highlights:
- t61 star bot 9 (seat 0)
- t94 star bot 8 (seat 3)
- t106 star bot 9 (seat 0)
- t116 died bot 2 (seat 1) lives left 2
- t116 kill bot 9 (seat 0) → bot 2 (seat 1)
- t127 star bot 3 (seat 2)
- t128 star bot 9 (seat 0)
- t153 star bot 8 (seat 3)
- t166 star bot 8 (seat 3)
- t173 star bot 9 (seat 0)
- t195 died bot 3 (seat 2) lives left 2
- t195 kill bot 2 (seat 1) → bot 3 (seat 2)
- t258 died bot 9 (seat 0) lives left 2
- t258 kill bot 8 (seat 3) → bot 9 (seat 0)
- t427 died bot 9 (seat 0) lives left 1
- t427 kill bot 8 (seat 3) → bot 9 (seat 0)
- t489 died bot 8 (seat 3) lives left 2
- t489 kill bot 3 (seat 2) → bot 8 (seat 3)
- t492 died bot 2 (seat 1) lives left 1
- t492 kill bot 9 (seat 0) → bot 2 (seat 1)
- t548 died bot 3 (seat 2) lives left 1
- t548 kill bot 9 (seat 0) → bot 3 (seat 2)
- t603 died bot 9 (seat 0) lives left 0
- t603 kill bot 8 (seat 3) → bot 9 (seat 0)
- t986 died bot 8 (seat 3) lives left 1
- t986 kill bot 2 (seat 1) → bot 8 (seat 3)
- t1059 died bot 2 (seat 1) lives left 0
- t1059 kill bot 8 (seat 3) → bot 2 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 3  seed 942888684  ended tick 873

1/boost P4 14 (k2 s4 L0 d3) | 0/shield P1 42 (k4 s15 L0 d3) | 6/pierce P3 15 (k3 s3 L0 d3) | 11/cloak P2 34 (k2 s13 L1 d2)

m3 tally  kills=11 deaths=11 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 boost | boost | P4 | 14 | 2 | 4 | 0 | 3 | 0 | 39 | 31 | 0 | 0 | False | 0 | 2.13 |
| 1 | 0 net 0 shield | shield | P1 | 42 | 4 | 15 | 0 | 3 | 0 | 79 | 64 | 1 | 0 | False | 1 | 116.14 |
| 2 | 6 net 6 pierce | pierce | P3 | 15 | 3 | 3 | 0 | 3 | 0 | 66 | 52 | 0 | 0 | False | 1 | 2.38 |
| 3 | 11 net 11 cloak | cloak | P2 | 34 | 2 | 13 | 1 | 2 | 0 | 34 | 27 | 0 | 2 | True | 0 | 103.43 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | +32.00 | +6.00 | -4.50 | -19.52 | -9.00 | +0.00 | -1.30 | +0.00 | -1.55 | +2.13 |
| 1 | 0 | +120.00 | +12.00 | -4.50 | -15.66 | +9.00 | -0.50 | -1.00 | +0.00 | -3.20 | +116.14 |
| 2 | 6 | +24.00 | +9.00 | -4.50 | -18.62 | -3.00 | -0.50 | -1.40 | +0.00 | -2.60 | +2.38 |
| 3 | 11 | +104.00 | +6.00 | -3.50 | -7.12 | +3.00 | +0.00 | -1.10 | +3.50 | -1.35 | +103.43 |

Highlights:
- t71 star bot 11 (seat 3)
- t80 star bot 11 (seat 3)
- t125 star bot 1 (seat 0)
- t128 star bot 6 (seat 2)
- t136 star bot 0 (seat 1)
- t156 star bot 1 (seat 0)
- t168 star bot 0 (seat 1)
- t186 star bot 0 (seat 1)
- t198 died bot 1 (seat 0) lives left 2
- t198 kill bot 6 (seat 2) → bot 1 (seat 0)
- t314 died bot 6 (seat 2) lives left 2
- t314 kill bot 0 (seat 1) → bot 6 (seat 2)
- t404 died bot 0 (seat 1) lives left 2
- t404 kill bot 11 (seat 3) → bot 0 (seat 1)
- t467 died bot 6 (seat 2) lives left 1
- t467 kill bot 0 (seat 1) → bot 6 (seat 2)
- t476 died bot 11 (seat 3) lives left 2
- t476 kill bot 1 (seat 0) → bot 11 (seat 3)
- t508 died bot 1 (seat 0) lives left 1
- t508 kill bot 6 (seat 2) → bot 1 (seat 0)
- t607 died bot 0 (seat 1) lives left 1
- t607 kill bot 1 (seat 0) → bot 0 (seat 1)
- t680 died bot 1 (seat 0) lives left 0
- t680 kill bot 6 (seat 2) → bot 1 (seat 0)
- t693 died bot 11 (seat 3) lives left 1
- t693 kill bot 0 (seat 1) → bot 11 (seat 3)
- t725 died bot 6 (seat 2) lives left 0
- t725 kill bot 0 (seat 1) → bot 6 (seat 2)
- t873 died bot 0 (seat 1) lives left 0
- t873 kill bot 11 (seat 3) → bot 0 (seat 1)
- later star pickups omitted (kept the first 8)
