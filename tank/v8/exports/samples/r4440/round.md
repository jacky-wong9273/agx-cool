# warm 4440 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 8.880e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 6 8 3 5 / 10 4 9 7 / 0 11 2 1

PPO: 0:0.127 1:0.611 2:0.038 3:0.077 4:0.007 5:0.129 6:0.070 7:0.051 8:0.071 9:0.322 10:0.015 11:0.304

Reward terms, mean per network seat: dense +94.42, taken_out -10.84, place +0.00, idle -0.33, star_denied -1.58, wasted -3.46, total +78.20, idle windows 0.7, shots 79.4, wasted 69.2, self hits 0.08.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 77730107  ended tick 1165

6/pierce P1 37 (k3 s14 L0 d3) | 8/shield P4 30 (k2 s11 L1 d2) | 3/cloak P3 32 (k2 s13 L0 d3) | 5/boost P2 34 (k4 s11 L0 d3)

m1 tally  kills=11 deaths=11 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P1 | 37 | 3 | 14 | 0 | 3 | 0 | 99 | 88 | 0 | 0 | False | 1 | 108.86 |
| 1 | 8 net 8 shield | shield | P4 | 30 | 2 | 11 | 1 | 2 | 0 | 100 | 80 | 0 | 3 | True | 1 | 74.48 |
| 2 | 3 net 3 cloak | cloak | P3 | 32 | 2 | 13 | 0 | 3 | 0 | 92 | 79 | 0 | 0 | False | 0 | 85.57 |
| 3 | 5 net 5 boost | boost | P2 | 34 | 4 | 11 | 0 | 3 | 0 | 96 | 83 | 0 | 0 | False | 0 | 82.13 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +112.00 | +9.00 | -4.50 | -10.04 | +9.00 | -0.50 | -1.70 | +0.00 | -4.40 | +108.86 |
| 1 | 8 | +88.00 | +6.00 | -3.00 | -7.12 | -9.00 | -0.50 | -1.90 | +6.00 | -4.00 | +74.48 |
| 2 | 3 | +104.00 | +6.00 | -4.50 | -11.38 | -3.00 | +0.00 | -1.60 | +0.00 | -3.95 | +85.57 |
| 3 | 5 | +88.00 | +12.00 | -5.00 | -9.82 | +3.00 | +0.00 | -1.90 | +0.00 | -4.15 | +82.13 |

Highlights:
- t72 star bot 3 (seat 2)
- t73 star bot 6 (seat 0)
- t116 star bot 6 (seat 0)
- t128 star bot 6 (seat 0)
- t150 star bot 3 (seat 2)
- t156 star bot 8 (seat 1)
- t175 star bot 8 (seat 1)
- t198 star bot 8 (seat 1)
- t259 died bot 3 (seat 2) lives left 2
- t259 kill bot 6 (seat 0) → bot 3 (seat 2)
- t386 died bot 6 (seat 0) lives left 2
- t386 kill bot 5 (seat 3) → bot 6 (seat 0)
- t493 died bot 5 (seat 3) lives left 2
- t493 kill bot 3 (seat 2) → bot 5 (seat 3)
- t595 died bot 8 (seat 1) lives left 2
- t595 kill bot 6 (seat 0) → bot 8 (seat 1)
- t665 died bot 3 (seat 2) lives left 1
- t665 kill bot 8 (seat 1) → bot 3 (seat 2)
- t833 died bot 6 (seat 0) lives left 1
- t833 kill bot 5 (seat 3) → bot 6 (seat 0)
- t870 died bot 5 (seat 3) lives left 1
- t870 kill bot 8 (seat 1) → bot 5 (seat 3)
- t1012 died bot 8 (seat 1) lives left 1
- t1012 kill bot 3 (seat 2) → bot 8 (seat 1)
- t1087 died bot 3 (seat 2) lives left 0
- t1087 kill bot 5 (seat 3) → bot 3 (seat 2)
- t1154 died bot 6 (seat 0) lives left 0
- t1154 kill bot 5 (seat 3) → bot 6 (seat 0)
- t1165 died bot 5 (seat 3) lives left 0
- t1165 kill bot 6 (seat 0) → bot 5 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 791099536  ended tick 1200

10/pierce P4 25 (k1 s10 L1 d2) | 4/shield P2 30 (k2 s10 L2 d1) | 9/boost P3 28 (k2 s11 L0 d3) | 7/cloak P1 31 (k3 s10 L1 d2)

m2 tally  kills=8 deaths=8 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P4 | 25 | 1 | 10 | 1 | 2 | 0 | 94 | 88 | 0 | 2 | True | 1 | 61.93 |
| 1 | 4 net 4 shield | shield | P2 | 30 | 2 | 10 | 2 | 1 | 0 | 68 | 60 | 0 | 3 | True | 1 | 84.39 |
| 2 | 9 net 9 boost | boost | P3 | 28 | 2 | 11 | 0 | 3 | 0 | 70 | 60 | 0 | 0 | False | 2 | 65.26 |
| 3 | 7 net 7 cloak | cloak | P1 | 31 | 3 | 10 | 1 | 2 | 0 | 81 | 72 | 0 | 3 | True | 1 | 85.73 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +80.00 | +3.00 | -3.50 | -7.12 | -9.00 | -0.50 | -1.55 | +5.00 | -4.40 | +61.93 |
| 1 | 4 | +80.00 | +6.00 | -1.50 | -3.56 | +3.00 | -0.50 | -1.55 | +5.50 | -3.00 | +84.39 |
| 2 | 9 | +88.00 | +6.00 | -4.50 | -16.24 | -3.00 | -1.00 | -1.00 | +0.00 | -3.00 | +65.26 |
| 3 | 7 | +80.00 | +9.00 | -3.50 | -7.12 | +9.00 | -0.50 | -1.55 | +4.00 | -3.60 | +85.73 |

Highlights:
- t71 star bot 4 (seat 1)
- t110 star bot 10 (seat 0)
- t122 star bot 9 (seat 2)
- t139 star bot 7 (seat 3)
- t170 died bot 9 (seat 2) lives left 2
- t170 kill bot 7 (seat 3) → bot 9 (seat 2)
- t182 star bot 7 (seat 3)
- t198 star bot 4 (seat 1)
- t237 star bot 10 (seat 0)
- t254 died bot 7 (seat 3) lives left 2
- t254 kill bot 4 (seat 1) → bot 7 (seat 3)
- t258 star bot 9 (seat 2)
- t297 died bot 4 (seat 1) lives left 2
- t297 kill bot 9 (seat 2) → bot 4 (seat 1)
- t310 died bot 10 (seat 0) lives left 2
- t310 kill bot 9 (seat 2) → bot 10 (seat 0)
- t496 died bot 10 (seat 0) lives left 1
- t496 kill bot 7 (seat 3) → bot 10 (seat 0)
- t546 died bot 9 (seat 2) lives left 1
- t546 kill bot 7 (seat 3) → bot 9 (seat 2)
- t561 died bot 7 (seat 3) lives left 1
- t561 kill bot 4 (seat 1) → bot 7 (seat 3)
- t844 died bot 9 (seat 2) lives left 0
- t844 kill bot 10 (seat 0) → bot 9 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 3  seed 995730786  ended tick 800

0/shield P1 42 (k2 s16 L2 d1) | 11/cloak P3 24 (k4 s6 L0 d3) | 2/pierce P2 33 (k3 s12 L0 d3) | 1/boost P4 18 (k0 s9 L0 d3)

m3 tally  kills=9 deaths=10 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 42 | 2 | 16 | 2 | 1 | 0 | 71 | 63 | 0 | 3 | True | 0 | 139.94 |
| 1 | 11 net 11 cloak | cloak | P3 | 24 | 4 | 6 | 0 | 3 | 0 | 59 | 50 | 0 | 0 | False | 0 | 31.12 |
| 2 | 2 net 2 pierce | pierce | P2 | 33 | 3 | 12 | 0 | 3 | 1 | 70 | 57 | 1 | 0 | False | 0 | 82.98 |
| 3 | 1 net 1 boost | boost | P4 | 18 | 0 | 9 | 0 | 3 | 0 | 53 | 51 | 0 | 0 | False | 1 | 36.06 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +128.00 | +6.00 | -1.50 | -3.56 | +9.00 | +0.00 | -1.35 | +6.50 | -3.15 | +139.94 |
| 1 | 11 | +48.00 | +12.00 | -4.50 | -18.18 | -3.00 | +0.00 | -1.70 | +1.00 | -2.50 | +31.12 |
| 2 | 2 | +96.00 | +9.00 | -4.50 | -17.12 | +3.00 | +0.00 | -1.55 | +1.00 | -2.85 | +82.98 |
| 3 | 1 | +72.00 | +0.00 | -4.50 | -18.84 | -9.00 | -0.50 | -1.55 | +1.00 | -2.55 | +36.06 |

Highlights:
- t115 star bot 0 (seat 0)
- t124 star bot 11 (seat 1)
- t164 died bot 11 (seat 1) lives left 2
- t164 kill bot 2 (seat 2) → bot 11 (seat 1)
- t166 star bot 0 (seat 0)
- t171 star bot 2 (seat 2)
- t181 star bot 1 (seat 3)
- t229 star bot 1 (seat 3)
- t249 star bot 2 (seat 2)
- t261 star bot 0 (seat 0)
- t307 died bot 2 (seat 2) lives left 2
- t307 kill bot 0 (seat 0) → bot 2 (seat 2)
- t331 died bot 1 (seat 3) lives left 2
- t331 kill bot 11 (seat 1) → bot 1 (seat 3)
- t524 died bot 0 (seat 0) lives left 2
- t524 kill bot 2 (seat 2) → bot 0 (seat 0)
- t561 died bot 1 (seat 3) lives left 1
- t561 kill bot 11 (seat 1) → bot 1 (seat 3)
- t573 died bot 11 (seat 1) lives left 1
- t573 kill bot 2 (seat 2) → bot 11 (seat 1)
- t640 died bot 2 (seat 2) lives left 1
- t640 kill bot 11 (seat 1) → bot 2 (seat 2)
- t714 died bot 1 (seat 3) lives left 0
- t714 kill bot 11 (seat 1) → bot 1 (seat 3)
- t747 died bot 11 (seat 1) lives left 0
- t747 kill bot 0 (seat 0) → bot 11 (seat 1)
- t800 died bot 2 (seat 2) lives left 0 (own_shell)
- later star pickups omitted (kept the first 8)
