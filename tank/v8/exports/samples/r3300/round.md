# warm 3300 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.600e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 1 10 0 3 / 4 7 5 6 / 9 2 11 8

PPO: 0:0.056 1:0.077 2:0.151 3:0.151 4:-0.125 5:0.072 6:0.087 7:-0.038 8:0.090 9:0.263 10:0.109 11:0.046

Reward terms, mean per network seat: dense +93.54, taken_out -8.39, place +0.00, idle -1.46, star_denied -1.53, wasted -3.63, total +78.55, idle windows 2.9, shots 84.3, wasted 72.5, self hits 0.08.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 76607606  ended tick 1200

1/boost P1 44 (k2 s17 L2 d1) | 10/pierce P4 4 (k0 s0 L2 d1) | 0/shield P2 36 (k2 s12 L3 d0) | 3/cloak P3 33 (k1 s15 L0 d3)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 boost | boost | P1 | 44 | 2 | 17 | 2 | 1 | 0 | 97 | 90 | 0 | 1 | True | 2 | 144.59 |
| 1 | 10 net 10 pierce | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 103 | 100 | 0 | 3 | True | 20 | -25.26 |
| 2 | 0 net 0 shield | shield | P2 | 36 | 2 | 12 | 3 | 0 | 0 | 102 | 91 | 0 | 2 | True | 1 | 104.85 |
| 3 | 3 net 3 cloak | cloak | P3 | 33 | 1 | 15 | 0 | 3 | 0 | 52 | 48 | 0 | 0 | False | 2 | 101.56 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | +136.00 | +6.00 | -2.50 | -3.56 | +9.00 | -1.00 | -1.35 | +6.50 | -4.50 | +144.59 |
| 1 | 10 | +0.00 | +0.00 | -1.50 | -3.56 | -9.00 | -10.00 | -2.20 | +6.00 | -5.00 | -25.26 |
| 2 | 0 | +96.00 | +6.00 | -0.50 | +0.00 | +3.00 | -0.50 | -1.60 | +7.00 | -4.55 | +104.85 |
| 3 | 3 | +120.00 | +3.00 | -4.50 | -10.14 | -3.00 | -1.00 | -1.40 | +1.00 | -2.40 | +101.56 |

Highlights:
- t100 star bot 0 (seat 2)
- t109 star bot 0 (seat 2)
- t119 star bot 3 (seat 3)
- t155 star bot 3 (seat 3)
- t174 star bot 0 (seat 2)
- t197 died bot 3 (seat 3) lives left 2
- t197 kill bot 0 (seat 2) → bot 3 (seat 3)
- t218 star bot 1 (seat 0)
- t224 star bot 1 (seat 0)
- t234 star bot 1 (seat 0)
- t821 died bot 3 (seat 3) lives left 1
- t821 kill bot 1 (seat 0) → bot 3 (seat 3)
- t980 died bot 1 (seat 0) lives left 2
- t980 kill bot 0 (seat 2) → bot 1 (seat 0)
- t1107 died bot 10 (seat 1) lives left 2
- t1107 kill bot 3 (seat 3) → bot 10 (seat 1)
- t1149 died bot 3 (seat 3) lives left 0
- t1149 kill bot 1 (seat 0) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 204690119  ended tick 1200

4/shield P1 44 (k2 s18 L1 d2) | 7/cloak P3 22 (k2 s7 L1 d2) | 5/boost P2 37 (k3 s13 L1 d2) | 6/pierce P4 22 (k2 s8 L0 d3)

m2 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 shield | shield | P1 | 44 | 2 | 18 | 1 | 2 | 0 | 91 | 72 | 0 | 2 | True | 1 | 148.38 |
| 1 | 7 net 7 cloak | cloak | P3 | 22 | 2 | 7 | 1 | 2 | 0 | 97 | 85 | 0 | 1 | True | 4 | 43.68 |
| 2 | 5 net 5 boost | boost | P2 | 37 | 3 | 13 | 1 | 2 | 0 | 97 | 72 | 1 | 1 | True | 2 | 105.13 |
| 3 | 6 net 6 pierce | pierce | P4 | 22 | 2 | 8 | 0 | 3 | 0 | 67 | 60 | 0 | 0 | False | 1 | 38.94 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | +144.00 | +6.00 | -3.50 | -7.12 | +9.00 | -0.50 | -1.40 | +5.50 | -3.60 | +148.38 |
| 1 | 7 | +56.00 | +6.00 | -4.00 | -7.12 | -6.00 | -2.00 | -1.95 | +7.00 | -4.25 | +43.68 |
| 2 | 5 | +104.00 | +9.00 | -4.00 | -7.12 | +3.00 | -1.00 | -1.65 | +6.50 | -3.60 | +105.13 |
| 3 | 6 | +64.00 | +6.00 | -4.50 | -16.86 | -6.00 | -0.50 | -1.20 | +1.00 | -3.00 | +38.94 |

Highlights:
- t96 star bot 4 (seat 0)
- t106 star bot 6 (seat 3)
- t128 star bot 5 (seat 2)
- t130 star bot 4 (seat 0)
- t164 star bot 5 (seat 2)
- t175 star bot 4 (seat 0)
- t198 died bot 5 (seat 2) lives left 2
- t198 kill bot 6 (seat 3) → bot 5 (seat 2)
- t200 star bot 4 (seat 0)
- t212 star bot 6 (seat 3)
- t333 died bot 6 (seat 3) lives left 2
- t333 kill bot 4 (seat 0) → bot 6 (seat 3)
- t452 died bot 4 (seat 0) lives left 2
- t452 kill bot 7 (seat 1) → bot 4 (seat 0)
- t481 died bot 7 (seat 1) lives left 2
- t481 kill bot 6 (seat 3) → bot 7 (seat 1)
- t538 died bot 6 (seat 3) lives left 1
- t538 kill bot 5 (seat 2) → bot 6 (seat 3)
- t755 died bot 5 (seat 2) lives left 1
- t755 kill bot 4 (seat 0) → bot 5 (seat 2)
- t813 died bot 6 (seat 3) lives left 0
- t813 kill bot 7 (seat 1) → bot 6 (seat 3)
- t915 died bot 4 (seat 0) lives left 1
- t915 kill bot 5 (seat 2) → bot 4 (seat 0)
- t1067 died bot 7 (seat 1) lives left 1
- t1067 kill bot 5 (seat 2) → bot 7 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 3  seed 889930167  ended tick 1200

9/boost P2 33 (k3 s12 L0 d3) | 2/pierce P4 19 (k1 s8 L0 d3) | 11/cloak P3 24 (k2 s8 L1 d2) | 8/shield P1 38 (k4 s12 L1 d2)

m3 tally  kills=10 deaths=10 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 net 9 boost | boost | P2 | 33 | 3 | 12 | 0 | 3 | 0 | 79 | 59 | 0 | 0 | False | 0 | 84.37 |
| 1 | 2 net 2 pierce | pierce | P4 | 19 | 1 | 8 | 0 | 3 | 0 | 62 | 54 | 0 | 0 | False | 0 | 33.49 |
| 2 | 11 net 11 cloak | cloak | P3 | 24 | 2 | 8 | 1 | 2 | 0 | 62 | 49 | 0 | 3 | True | 1 | 56.83 |
| 3 | 8 net 8 shield | shield | P1 | 38 | 4 | 12 | 1 | 2 | 0 | 103 | 90 | 0 | 2 | True | 1 | 105.98 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +96.00 | +9.00 | -4.50 | -14.98 | +3.00 | +0.00 | -1.20 | +0.00 | -2.95 | +84.37 |
| 1 | 2 | +64.00 | +3.00 | -4.50 | -15.96 | -9.00 | +0.00 | -1.35 | +0.00 | -2.70 | +33.49 |
| 2 | 11 | +64.00 | +6.00 | -3.00 | -7.12 | -3.00 | -0.50 | -1.60 | +4.50 | -2.45 | +56.83 |
| 3 | 8 | +96.00 | +12.00 | -3.50 | -7.12 | +9.00 | -0.50 | -1.40 | +6.00 | -4.50 | +105.98 |

Highlights:
- t72 star bot 9 (seat 0)
- t80 star bot 8 (seat 3)
- t93 star bot 11 (seat 2)
- t135 star bot 11 (seat 2)
- t153 star bot 9 (seat 0)
- t165 star bot 2 (seat 1)
- t180 star bot 2 (seat 1)
- t185 star bot 9 (seat 0)
- t234 died bot 9 (seat 0) lives left 2
- t234 kill bot 8 (seat 3) → bot 9 (seat 0)
- t288 died bot 11 (seat 2) lives left 2
- t288 kill bot 2 (seat 1) → bot 11 (seat 2)
- t311 died bot 2 (seat 1) lives left 2
- t311 kill bot 9 (seat 0) → bot 2 (seat 1)
- t398 died bot 8 (seat 3) lives left 2
- t398 kill bot 11 (seat 2) → bot 8 (seat 3)
- t481 died bot 2 (seat 1) lives left 1
- t481 kill bot 8 (seat 3) → bot 2 (seat 1)
- t484 died bot 9 (seat 0) lives left 1
- t484 kill bot 11 (seat 2) → bot 9 (seat 0)
- t703 died bot 8 (seat 3) lives left 1
- t703 kill bot 9 (seat 0) → bot 8 (seat 3)
- t754 died bot 11 (seat 2) lives left 1
- t754 kill bot 9 (seat 0) → bot 11 (seat 2)
- t858 died bot 2 (seat 1) lives left 0
- t858 kill bot 8 (seat 3) → bot 2 (seat 1)
- t907 died bot 9 (seat 0) lives left 0
- t907 kill bot 8 (seat 3) → bot 9 (seat 0)
- later star pickups omitted (kept the first 8)
