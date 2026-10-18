# warm 4520 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.040e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 11 4 10 9 / 6 1 8 3 / 5 0 7 2

PPO: 0:0.092 1:0.035 2:0.046 3:0.051 4:0.009 5:0.167 6:0.082 7:-0.127 8:0.058 9:0.120 10:-0.004 11:0.036

Reward terms, mean per network seat: dense +113.04, taken_out -8.15, place +0.00, idle -0.83, star_denied -1.95, wasted -3.59, total +98.52, idle windows 1.7, shots 83.2, wasted 71.8, self hits 0.33.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 954221791  ended tick 1200

11/cloak P2 32 (k2 s12 L1 d2) | 4/shield P4 26 (k0 s12 L1 d2) | 10/pierce P3 29 (k3 s9 L1 d2) | 9/boost P1 46 (k2 s19 L1 d2)

m1 tally  kills=7 deaths=8 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 11 net 11 cloak | cloak | P2 | 32 | 2 | 12 | 1 | 2 | 0 | 100 | 91 | 0 | 1 | True | 0 | 92.83 |
| 1 | 4 net 4 shield | shield | P4 | 26 | 0 | 12 | 1 | 2 | 0 | 20 | 18 | 1 | 3 | True | 1 | 79.48 |
| 2 | 10 net 10 pierce | pierce | P3 | 29 | 3 | 9 | 1 | 2 | 1 | 102 | 91 | 1 | 2 | True | 1 | 63.18 |
| 3 | 9 net 9 boost | boost | P1 | 46 | 2 | 19 | 1 | 2 | 0 | 101 | 83 | 2 | 3 | True | 0 | 156.58 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 11 | +96.00 | +6.00 | -4.00 | -7.12 | +3.00 | +0.00 | -2.00 | +5.50 | -4.55 | +92.83 |
| 1 | 4 | +96.00 | +0.00 | -3.00 | -7.12 | -9.00 | -0.50 | -2.00 | +6.00 | -0.90 | +79.48 |
| 2 | 10 | +72.00 | +9.00 | -4.00 | -7.12 | -3.00 | -0.50 | -2.15 | +3.50 | -4.55 | +63.18 |
| 3 | 9 | +152.00 | +6.00 | -3.50 | -7.12 | +9.00 | +0.00 | -1.65 | +6.00 | -4.15 | +156.58 |

Highlights:
- t82 star bot 4 (seat 1)
- t102 star bot 4 (seat 1)
- t114 star bot 9 (seat 3)
- t125 star bot 10 (seat 2)
- t153 star bot 11 (seat 0)
- t163 star bot 9 (seat 3)
- t164 star bot 10 (seat 2)
- t208 star bot 9 (seat 3)
- t219 died bot 11 (seat 0) lives left 2
- t219 kill bot 9 (seat 3) → bot 11 (seat 0)
- t360 died bot 4 (seat 1) lives left 2
- t360 kill bot 10 (seat 2) → bot 4 (seat 1)
- t448 died bot 10 (seat 2) lives left 2 (own_shell)
- t469 died bot 9 (seat 3) lives left 2
- t469 kill bot 11 (seat 0) → bot 9 (seat 3)
- t639 died bot 11 (seat 0) lives left 1
- t639 kill bot 10 (seat 2) → bot 11 (seat 0)
- t737 died bot 4 (seat 1) lives left 1
- t737 kill bot 11 (seat 0) → bot 4 (seat 1)
- t787 died bot 9 (seat 3) lives left 1
- t787 kill bot 10 (seat 2) → bot 9 (seat 3)
- t978 died bot 10 (seat 2) lives left 1
- t978 kill bot 9 (seat 3) → bot 10 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 505329337  ended tick 1150

6/pierce P3 32 (k2 s13 L0 d3) | 1/boost P2 41 (k1 s19 L0 d3) | 8/shield P1 49 (k7 s13 L1 d2) | 3/cloak P4 29 (k1 s13 L0 d3)

m2 tally  kills=11 deaths=11 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P3 | 32 | 2 | 13 | 0 | 3 | 0 | 96 | 79 | 0 | 0 | False | 4 | 85.18 |
| 1 | 1 net 1 boost | boost | P2 | 41 | 1 | 19 | 0 | 3 | 0 | 82 | 70 | 0 | 0 | False | 1 | 134.75 |
| 2 | 8 net 8 shield | shield | P1 | 49 | 7 | 13 | 1 | 2 | 0 | 100 | 81 | 0 | 3 | True | 0 | 124.08 |
| 3 | 3 net 3 cloak | cloak | P4 | 29 | 1 | 13 | 0 | 3 | 0 | 90 | 80 | 0 | 0 | False | 1 | 77.01 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +104.00 | +6.00 | -4.50 | -10.12 | -3.00 | -2.00 | -2.25 | +1.00 | -3.95 | +85.18 |
| 1 | 1 | +152.00 | +3.00 | -4.50 | -14.10 | +3.00 | -0.50 | -1.65 | +1.00 | -3.50 | +134.75 |
| 2 | 8 | +104.00 | +21.00 | -3.00 | -7.12 | +9.00 | +0.00 | -2.25 | +6.50 | -4.05 | +124.08 |
| 3 | 3 | +104.00 | +3.00 | -4.50 | -10.74 | -9.00 | -0.50 | -2.25 | +1.00 | -4.00 | +77.01 |

Highlights:
- t69 star bot 8 (seat 2)
- t89 star bot 6 (seat 0)
- t93 star bot 3 (seat 3)
- t108 star bot 6 (seat 0)
- t115 star bot 1 (seat 1)
- t169 star bot 8 (seat 2)
- t174 star bot 1 (seat 1)
- t198 star bot 1 (seat 1)
- t401 died bot 6 (seat 0) lives left 2
- t401 kill bot 8 (seat 2) → bot 6 (seat 0)
- t420 died bot 1 (seat 1) lives left 2
- t420 kill bot 3 (seat 3) → bot 1 (seat 1)
- t477 died bot 8 (seat 2) lives left 2
- t477 kill bot 6 (seat 0) → bot 8 (seat 2)
- t617 died bot 6 (seat 0) lives left 1
- t617 kill bot 8 (seat 2) → bot 6 (seat 0)
- t627 died bot 1 (seat 1) lives left 1
- t627 kill bot 8 (seat 2) → bot 1 (seat 1)
- t685 died bot 3 (seat 3) lives left 2
- t685 kill bot 8 (seat 2) → bot 3 (seat 3)
- t887 died bot 3 (seat 3) lives left 1
- t887 kill bot 1 (seat 1) → bot 3 (seat 3)
- t951 died bot 1 (seat 1) lives left 0
- t951 kill bot 8 (seat 2) → bot 1 (seat 1)
- t1037 died bot 8 (seat 2) lives left 1
- t1037 kill bot 6 (seat 0) → bot 8 (seat 2)
- t1119 died bot 3 (seat 3) lives left 0
- t1119 kill bot 8 (seat 2) → bot 3 (seat 3)
- t1150 died bot 6 (seat 0) lives left 0
- t1150 kill bot 8 (seat 2) → bot 6 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 843016659  ended tick 1200

5/boost P1 48 (k0 s21 L3 d0) | 0/shield P2 37 (k3 s14 L0 d3) | 7/cloak P4 12 (k0 s5 L1 d2) | 2/pierce P3 34 (k4 s10 L1 d2)

m3 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 boost | boost | P1 | 48 | 0 | 21 | 3 | 0 | 0 | 72 | 63 | 0 | 1 | True | 0 | 175.90 |
| 1 | 0 net 0 shield | shield | P2 | 37 | 3 | 14 | 0 | 3 | 0 | 84 | 77 | 0 | 0 | False | 1 | 101.70 |
| 2 | 7 net 7 cloak | cloak | P4 | 12 | 0 | 5 | 1 | 2 | 0 | 56 | 50 | 0 | 2 | True | 11 | 13.13 |
| 3 | 2 net 2 pierce | pierce | P3 | 34 | 4 | 10 | 1 | 2 | 0 | 95 | 79 | 0 | 1 | True | 0 | 78.43 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +168.00 | +0.00 | -1.00 | +0.00 | +9.00 | +0.00 | -1.45 | +4.50 | -3.15 | +175.90 |
| 1 | 0 | +112.00 | +9.00 | -4.50 | -13.00 | +3.00 | -0.50 | -1.45 | +1.00 | -3.85 | +101.70 |
| 2 | 7 | +40.00 | +0.00 | -3.50 | -7.12 | -9.00 | -5.50 | -2.25 | +3.00 | -2.50 | +13.13 |
| 3 | 2 | +80.00 | +12.00 | -4.00 | -7.12 | -3.00 | +0.00 | -2.00 | +6.50 | -3.95 | +78.43 |

Highlights:
- t77 star bot 2 (seat 3)
- t104 star bot 2 (seat 3)
- t142 star bot 0 (seat 1)
- t155 star bot 2 (seat 3)
- t161 star bot 0 (seat 1)
- t206 star bot 7 (seat 2)
- t209 star bot 2 (seat 3)
- t229 star bot 0 (seat 1)
- t235 died bot 7 (seat 2) lives left 2
- t235 kill bot 2 (seat 3) → bot 7 (seat 2)
- t315 died bot 0 (seat 1) lives left 2
- t315 kill bot 2 (seat 3) → bot 0 (seat 1)
- t447 died bot 7 (seat 2) lives left 1
- t447 kill bot 0 (seat 1) → bot 7 (seat 2)
- t546 died bot 0 (seat 1) lives left 1
- t546 kill bot 2 (seat 3) → bot 0 (seat 1)
- t648 died bot 2 (seat 3) lives left 2
- t648 kill bot 0 (seat 1) → bot 2 (seat 3)
- t888 died bot 2 (seat 3) lives left 1
- t888 kill bot 0 (seat 1) → bot 2 (seat 3)
- t1006 died bot 0 (seat 1) lives left 0
- t1006 kill bot 2 (seat 3) → bot 0 (seat 1)
- later star pickups omitted (kept the first 8)
