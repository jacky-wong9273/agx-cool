# warm 3500 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 7.000e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 4 6 5 3 / 8 11 2 1 / 9 0 7 10

PPO: 0:0.799 1:0.051 2:0.464 3:0.139 4:0.232 5:0.268 6:0.104 7:0.154 8:0.167 9:0.339 10:0.108 11:0.256

Reward terms, mean per network seat: dense +103.79, taken_out -11.17, place +0.00, idle -0.38, star_denied -1.62, wasted -3.23, total +87.40, idle windows 0.8, shots 75.1, wasted 64.5, self hits 0.58.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 177017178  ended tick 1200

4/shield P1 46 (k2 s17 L3 d0) | 6/pierce P3 30 (k2 s11 L1 d2) | 5/boost P2 38 (k0 s19 L0 d3) | 3/cloak P4 26 (k2 s10 L0 d3)

m1 tally  kills=6 deaths=8 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 shield | shield | P1 | 46 | 2 | 17 | 3 | 0 | 0 | 103 | 94 | 2 | 1 | True | 1 | 149.30 |
| 1 | 6 net 6 pierce | pierce | P3 | 30 | 2 | 11 | 1 | 2 | 0 | 102 | 92 | 0 | 2 | True | 1 | 78.48 |
| 2 | 5 net 5 boost | boost | P2 | 38 | 0 | 19 | 0 | 3 | 1 | 75 | 68 | 1 | 0 | False | 1 | 130.85 |
| 3 | 3 net 3 cloak | cloak | P4 | 26 | 2 | 10 | 0 | 3 | 1 | 63 | 56 | 1 | 0 | False | 0 | 52.58 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | +136.00 | +6.00 | -1.00 | +0.00 | +9.00 | -0.50 | -2.00 | +6.50 | -4.70 | +149.30 |
| 1 | 6 | +88.00 | +6.00 | -4.00 | -7.12 | -3.00 | -0.50 | -2.30 | +6.00 | -4.60 | +78.48 |
| 2 | 5 | +152.00 | +0.00 | -4.50 | -15.40 | +3.00 | -0.50 | -1.35 | +1.00 | -3.40 | +130.85 |
| 3 | 3 | +80.00 | +6.00 | -4.50 | -16.42 | -9.00 | +0.00 | -1.70 | +1.00 | -2.80 | +52.58 |

Highlights:
- t54 star bot 5 (seat 2)
- t64 star bot 3 (seat 3)
- t75 star bot 3 (seat 3)
- t97 star bot 4 (seat 0)
- t104 star bot 5 (seat 2)
- t110 star bot 5 (seat 2)
- t115 star bot 3 (seat 3)
- t160 star bot 3 (seat 3)
- t366 died bot 3 (seat 3) lives left 2 (own_shell)
- t400 died bot 5 (seat 2) lives left 2
- t400 kill bot 6 (seat 1) → bot 5 (seat 2)
- t559 died bot 3 (seat 3) lives left 1
- t559 kill bot 6 (seat 1) → bot 3 (seat 3)
- t678 died bot 5 (seat 2) lives left 1
- t678 kill bot 3 (seat 3) → bot 5 (seat 2)
- t707 died bot 6 (seat 1) lives left 2
- t707 kill bot 3 (seat 3) → bot 6 (seat 1)
- t835 died bot 3 (seat 3) lives left 0
- t835 kill bot 4 (seat 0) → bot 3 (seat 3)
- t886 died bot 5 (seat 2) lives left 0 (own_shell)
- t959 died bot 6 (seat 1) lives left 1
- t959 kill bot 4 (seat 0) → bot 6 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 3080723  ended tick 1200

8/shield P2 39 (k3 s14 L1 d2) | 11/cloak P3 26 (k0 s13 L0 d3) | 2/pierce P4 12 (k2 s3 L0 d3) | 1/boost P1 56 (k4 s20 L2 d1)

m2 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 8 net 8 shield | shield | P2 | 39 | 3 | 14 | 1 | 2 | 0 | 109 | 89 | 1 | 3 | True | 0 | 112.63 |
| 1 | 11 net 11 cloak | cloak | P3 | 26 | 0 | 13 | 0 | 3 | 0 | 74 | 67 | 0 | 0 | False | 1 | 80.91 |
| 2 | 2 net 2 pierce | pierce | P4 | 12 | 2 | 3 | 0 | 3 | 0 | 22 | 18 | 0 | 0 | False | 0 | -6.23 |
| 3 | 1 net 1 boost | boost | P1 | 56 | 4 | 20 | 2 | 1 | 0 | 93 | 71 | 1 | 1 | True | 1 | 174.89 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 8 | +112.00 | +9.00 | -3.00 | -7.12 | +3.00 | +0.00 | -1.80 | +5.00 | -4.45 | +112.63 |
| 1 | 11 | +104.00 | +0.00 | -4.50 | -10.04 | -3.00 | -0.50 | -1.70 | +0.00 | -3.35 | +80.91 |
| 2 | 2 | +24.00 | +6.00 | -4.50 | -20.78 | -9.00 | +0.00 | -1.05 | +0.00 | -0.90 | -6.23 |
| 3 | 1 | +160.00 | +12.00 | -2.50 | -3.56 | +9.00 | -0.50 | -1.50 | +5.50 | -3.55 | +174.89 |

Highlights:
- t56 star bot 8 (seat 0)
- t84 star bot 2 (seat 2)
- t85 star bot 8 (seat 0)
- t107 star bot 1 (seat 3)
- t108 died bot 2 (seat 2) lives left 2
- t108 kill bot 8 (seat 0) → bot 2 (seat 2)
- t128 star bot 1 (seat 3)
- t134 star bot 8 (seat 0)
- t148 star bot 1 (seat 3)
- t168 star bot 11 (seat 1)
- t397 died bot 11 (seat 1) lives left 2
- t397 kill bot 2 (seat 2) → bot 11 (seat 1)
- t454 died bot 2 (seat 2) lives left 1
- t454 kill bot 8 (seat 0) → bot 2 (seat 2)
- t537 died bot 8 (seat 0) lives left 2
- t537 kill bot 1 (seat 3) → bot 8 (seat 0)
- t590 died bot 1 (seat 3) lives left 2
- t590 kill bot 2 (seat 2) → bot 1 (seat 3)
- t617 died bot 2 (seat 2) lives left 0
- t617 kill bot 8 (seat 0) → bot 2 (seat 2)
- t765 died bot 11 (seat 1) lives left 1
- t765 kill bot 1 (seat 3) → bot 11 (seat 1)
- t1003 died bot 8 (seat 0) lives left 1
- t1003 kill bot 1 (seat 3) → bot 8 (seat 0)
- t1154 died bot 11 (seat 1) lives left 0
- t1154 kill bot 1 (seat 3) → bot 11 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 3  seed 70868510  ended tick 874

9/boost P3 24 (k0 s12 L0 d3) | 0/shield P4 18 (k2 s6 L0 d3) | 7/cloak P1 45 (k5 s15 L0 d3) | 10/pierce P2 29 (k3 s8 L2 d1)

m3 tally  kills=10 deaths=10 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 net 9 boost | boost | P3 | 24 | 0 | 12 | 0 | 3 | 0 | 35 | 28 | 0 | 0 | False | 0 | 68.26 |
| 1 | 0 net 0 shield | shield | P4 | 18 | 2 | 6 | 0 | 3 | 0 | 73 | 62 | 0 | 0 | False | 1 | 18.20 |
| 2 | 7 net 7 cloak | cloak | P1 | 45 | 5 | 15 | 0 | 3 | 0 | 75 | 60 | 1 | 0 | False | 1 | 119.06 |
| 3 | 10 net 10 pierce | pierce | P2 | 29 | 3 | 8 | 2 | 1 | 0 | 77 | 69 | 0 | 2 | True | 2 | 69.84 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +96.00 | +0.00 | -4.50 | -17.44 | -3.00 | +0.00 | -1.40 | +0.00 | -1.40 | +68.26 |
| 1 | 0 | +48.00 | +6.00 | -4.50 | -17.00 | -9.00 | -0.50 | -1.70 | +0.00 | -3.10 | +18.20 |
| 2 | 7 | +120.00 | +15.00 | -4.50 | -15.64 | +9.00 | -0.50 | -1.30 | +0.00 | -3.00 | +119.06 |
| 3 | 10 | +64.00 | +9.00 | -2.00 | -3.56 | +3.00 | -1.00 | -1.65 | +5.50 | -3.45 | +69.84 |

Highlights:
- t52 star bot 9 (seat 0)
- t117 star bot 7 (seat 2)
- t126 star bot 7 (seat 2)
- t135 star bot 10 (seat 3)
- t152 star bot 7 (seat 2)
- t155 star bot 10 (seat 3)
- t165 star bot 9 (seat 0)
- t166 star bot 10 (seat 3)
- t210 died bot 9 (seat 0) lives left 2
- t210 kill bot 7 (seat 2) → bot 9 (seat 0)
- t328 died bot 7 (seat 2) lives left 2
- t328 kill bot 10 (seat 3) → bot 7 (seat 2)
- t440 died bot 0 (seat 1) lives left 2
- t440 kill bot 7 (seat 2) → bot 0 (seat 1)
- t588 died bot 0 (seat 1) lives left 1
- t588 kill bot 10 (seat 3) → bot 0 (seat 1)
- t613 died bot 9 (seat 0) lives left 1
- t613 kill bot 7 (seat 2) → bot 9 (seat 0)
- t633 died bot 10 (seat 3) lives left 2
- t633 kill bot 0 (seat 1) → bot 10 (seat 3)
- t672 died bot 7 (seat 2) lives left 1
- t672 kill bot 0 (seat 1) → bot 7 (seat 2)
- t784 died bot 9 (seat 0) lives left 0
- t784 kill bot 7 (seat 2) → bot 9 (seat 0)
- t806 died bot 0 (seat 1) lives left 0
- t806 kill bot 7 (seat 2) → bot 0 (seat 1)
- t874 died bot 7 (seat 2) lives left 0
- t874 kill bot 10 (seat 3) → bot 7 (seat 2)
- later star pickups omitted (kept the first 8)
