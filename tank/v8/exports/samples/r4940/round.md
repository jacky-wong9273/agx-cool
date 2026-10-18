# warm 4940 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.880e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 0 11 10 5 / 6 1 4 7 / 9 3 8 2

PPO: 0:0.079 1:0.750 2:-0.072 3:0.711 4:0.080 5:0.118 6:0.222 7:0.375 8:0.010 9:-0.011 10:-0.044 11:-0.022

Reward terms, mean per network seat: dense +91.00, taken_out -9.32, place +0.00, idle -0.54, star_denied -1.44, wasted -3.24, total +76.45, idle windows 1.1, shots 75.8, wasted 64.8, self hits 0.50.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 721583030  ended tick 1200

0/shield P1 45 (k1 s19 L2 d1) | 11/cloak P3 21 (k1 s8 L1 d2) | 10/pierce P4 13 (k3 s1 L1 d2) | 5/boost P2 44 (k0 s19 L3 d0)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 45 | 1 | 19 | 2 | 1 | 0 | 99 | 92 | 0 | 3 | True | 0 | 158.44 |
| 1 | 11 net 11 cloak | cloak | P3 | 21 | 1 | 8 | 1 | 2 | 0 | 31 | 28 | 0 | 2 | True | 2 | 54.29 |
| 2 | 10 net 10 pierce | pierce | P4 | 13 | 3 | 1 | 1 | 2 | 0 | 100 | 87 | 0 | 1 | True | 0 | -4.27 |
| 3 | 5 net 5 boost | boost | P2 | 44 | 0 | 19 | 3 | 0 | 0 | 96 | 85 | 0 | 2 | True | 0 | 153.85 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +152.00 | +3.00 | -1.50 | -3.56 | +9.00 | +0.00 | -1.40 | +5.50 | -4.60 | +158.44 |
| 1 | 11 | +64.00 | +3.00 | -3.50 | -6.86 | -3.00 | -1.00 | -1.95 | +5.00 | -1.40 | +54.29 |
| 2 | 10 | +8.00 | +9.00 | -4.00 | -7.12 | -9.00 | +0.00 | -2.30 | +5.50 | -4.35 | -4.27 |
| 3 | 5 | +152.00 | +0.00 | -0.50 | +0.00 | +3.00 | +0.00 | -1.40 | +5.00 | -4.25 | +153.85 |

Highlights:
- t118 star bot 0 (seat 0)
- t144 star bot 5 (seat 3)
- t153 star bot 5 (seat 3)
- t162 star bot 0 (seat 0)
- t180 star bot 0 (seat 0)
- t210 star bot 0 (seat 0)
- t225 died bot 11 (seat 1) lives left 2
- t225 kill bot 10 (seat 2) → bot 11 (seat 1)
- t232 star bot 5 (seat 3)
- t253 star bot 5 (seat 3)
- t623 died bot 10 (seat 2) lives left 2
- t623 kill bot 11 (seat 1) → bot 10 (seat 2)
- t750 died bot 10 (seat 2) lives left 1
- t750 kill bot 0 (seat 0) → bot 10 (seat 2)
- t1067 died bot 0 (seat 0) lives left 2
- t1067 kill bot 10 (seat 2) → bot 0 (seat 0)
- t1135 died bot 11 (seat 1) lives left 1
- t1135 kill bot 10 (seat 2) → bot 11 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 661631952  ended tick 1200

6/pierce P2 33 (k3 s11 L1 d2) | 1/boost P4 21 (k1 s9 L0 d3) | 4/shield P1 48 (k2 s19 L2 d1) | 7/cloak P3 23 (k3 s7 L0 d3)

m2 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P2 | 33 | 3 | 11 | 1 | 2 | 0 | 87 | 72 | 0 | 1 | True | 4 | 84.53 |
| 1 | 1 net 1 boost | boost | P4 | 21 | 1 | 9 | 0 | 3 | 0 | 51 | 38 | 1 | 0 | False | 1 | 38.14 |
| 2 | 4 net 4 shield | shield | P1 | 48 | 2 | 19 | 2 | 1 | 0 | 99 | 83 | 0 | 3 | True | 2 | 160.44 |
| 3 | 7 net 7 cloak | cloak | P3 | 23 | 3 | 7 | 0 | 3 | 0 | 56 | 48 | 0 | 0 | False | 1 | 35.69 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +88.00 | +9.00 | -4.50 | -7.12 | +3.00 | -2.00 | -1.75 | +3.50 | -3.60 | +84.53 |
| 1 | 1 | +72.00 | +3.00 | -4.50 | -19.66 | -9.00 | -0.50 | -1.30 | +0.00 | -1.90 | +38.14 |
| 2 | 4 | +152.00 | +6.00 | -1.50 | -3.56 | +9.00 | -1.00 | -1.35 | +5.00 | -4.15 | +160.44 |
| 3 | 7 | +56.00 | +9.00 | -5.00 | -16.86 | -3.00 | -0.50 | -1.55 | +0.00 | -2.40 | +35.69 |

Highlights:
- t54 star bot 6 (seat 0)
- t73 star bot 6 (seat 0)
- t91 star bot 6 (seat 0)
- t124 star bot 7 (seat 3)
- t134 star bot 1 (seat 1)
- t154 star bot 7 (seat 3)
- t158 star bot 4 (seat 2)
- t195 star bot 4 (seat 2)
- t213 died bot 1 (seat 1) lives left 2
- t213 kill bot 7 (seat 3) → bot 1 (seat 1)
- t258 died bot 6 (seat 0) lives left 2
- t258 kill bot 1 (seat 1) → bot 6 (seat 0)
- t352 died bot 7 (seat 3) lives left 2
- t352 kill bot 6 (seat 0) → bot 7 (seat 3)
- t521 died bot 1 (seat 1) lives left 1
- t521 kill bot 7 (seat 3) → bot 1 (seat 1)
- t530 died bot 6 (seat 0) lives left 1
- t530 kill bot 7 (seat 3) → bot 6 (seat 0)
- t637 died bot 7 (seat 3) lives left 1
- t637 kill bot 4 (seat 2) → bot 7 (seat 3)
- t651 died bot 4 (seat 2) lives left 2
- t651 kill bot 6 (seat 0) → bot 4 (seat 2)
- t673 died bot 1 (seat 1) lives left 0
- t673 kill bot 6 (seat 0) → bot 1 (seat 1)
- t813 died bot 7 (seat 3) lives left 0
- t813 kill bot 4 (seat 2) → bot 7 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 3  seed 193588287  ended tick 1200

9/boost P1 48 (k4 s17 L1 d2) | 3/cloak P4 6 (k0 s3 L0 d3) | 8/shield P2 38 (k4 s12 L1 d2) | 2/pierce P3 9 (k1 s3 L0 d3)

m3 tally  kills=9 deaths=10 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 net 9 boost | boost | P1 | 48 | 4 | 17 | 1 | 2 | 0 | 113 | 93 | 1 | 1 | True | 1 | 145.33 |
| 1 | 3 net 3 cloak | cloak | P4 | 6 | 0 | 3 | 0 | 3 | 1 | 47 | 44 | 2 | 0 | False | 0 | -15.95 |
| 2 | 8 net 8 shield | shield | P2 | 38 | 4 | 12 | 1 | 2 | 0 | 109 | 92 | 2 | 3 | True | 1 | 99.63 |
| 3 | 2 net 2 pierce | pierce | P3 | 9 | 1 | 3 | 0 | 3 | 0 | 22 | 16 | 0 | 0 | False | 1 | 7.30 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +136.00 | +12.00 | -4.00 | -7.12 | +9.00 | -0.50 | -0.90 | +5.50 | -4.65 | +145.33 |
| 1 | 3 | +24.00 | +0.00 | -4.50 | -23.60 | -9.00 | +0.00 | -0.65 | +0.00 | -2.20 | -15.95 |
| 2 | 8 | +96.00 | +12.00 | -3.00 | -7.12 | +3.00 | -0.50 | -1.15 | +5.00 | -4.60 | +99.63 |
| 3 | 2 | +24.00 | +3.00 | -4.50 | -9.30 | -3.00 | -0.50 | -1.60 | +0.00 | -0.80 | +7.30 |

Highlights:
- t119 star bot 8 (seat 2)
- t123 died bot 9 (seat 0) lives left 2
- t123 kill bot 2 (seat 3) → bot 9 (seat 0)
- t140 star bot 3 (seat 1)
- t167 star bot 8 (seat 2)
- t182 star bot 3 (seat 1)
- t186 died bot 3 (seat 1) lives left 2
- t186 kill bot 8 (seat 2) → bot 3 (seat 1)
- t190 star bot 8 (seat 2)
- t220 star bot 8 (seat 2)
- t237 star bot 9 (seat 0)
- t257 died bot 2 (seat 3) lives left 2
- t257 kill bot 9 (seat 0) → bot 2 (seat 3)
- t261 star bot 9 (seat 0)
- t350 died bot 3 (seat 1) lives left 1
- t350 kill bot 9 (seat 0) → bot 3 (seat 1)
- t434 died bot 9 (seat 0) lives left 1
- t434 kill bot 8 (seat 2) → bot 9 (seat 0)
- t476 died bot 3 (seat 1) lives left 0 (own_shell)
- t605 died bot 8 (seat 2) lives left 2
- t605 kill bot 9 (seat 0) → bot 8 (seat 2)
- t967 died bot 2 (seat 3) lives left 1
- t967 kill bot 8 (seat 2) → bot 2 (seat 3)
- t969 died bot 8 (seat 2) lives left 1
- t969 kill bot 9 (seat 0) → bot 8 (seat 2)
- t1191 died bot 2 (seat 3) lives left 0
- t1191 kill bot 8 (seat 2) → bot 2 (seat 3)
- later star pickups omitted (kept the first 8)
