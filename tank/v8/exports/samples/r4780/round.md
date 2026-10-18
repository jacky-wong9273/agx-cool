# warm 4780 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.560e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 2 7 5 4 / 6 0 11 9 / 3 1 10 8

PPO: 0:0.093 1:0.096 2:0.170 3:-0.006 4:0.103 5:0.297 6:0.506 7:0.042 8:0.008 9:0.090 10:0.128 11:-0.047

Reward terms, mean per network seat: dense +123.46, taken_out -6.98, place +0.00, idle -0.38, star_denied -2.03, wasted -3.53, total +110.55, idle windows 0.8, shots 79.4, wasted 70.6, self hits 0.00.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 703498725  ended tick 1200

2/pierce P2 38 (k0 s18 L1 d2) | 7/cloak P3 27 (k1 s10 L2 d1) | 5/boost P1 50 (k2 s19 L3 d0) | 4/shield P4 26 (k0 s10 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 pierce | pierce | P2 | 38 | 0 | 18 | 1 | 2 | 0 | 26 | 26 | 0 | 3 | True | 1 | 138.13 |
| 1 | 7 net 7 cloak | cloak | P3 | 27 | 1 | 10 | 2 | 1 | 0 | 77 | 73 | 0 | 1 | True | 0 | 73.44 |
| 2 | 5 net 5 boost | boost | P1 | 50 | 2 | 19 | 3 | 0 | 0 | 103 | 94 | 0 | 2 | True | 1 | 164.40 |
| 3 | 4 net 4 shield | shield | P4 | 26 | 0 | 10 | 3 | 0 | 0 | 82 | 79 | 0 | 1 | True | 2 | 66.20 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | +144.00 | +0.00 | -3.00 | -7.12 | +3.00 | -0.50 | -1.95 | +5.00 | -1.30 | +138.13 |
| 1 | 7 | +80.00 | +3.00 | -2.50 | -3.56 | -3.00 | +0.00 | -2.35 | +5.50 | -3.65 | +73.44 |
| 2 | 5 | +152.00 | +6.00 | -0.50 | +0.00 | +9.00 | -0.50 | -1.90 | +5.00 | -4.70 | +164.40 |
| 3 | 4 | +80.00 | +0.00 | -1.00 | +0.00 | -9.00 | -1.00 | -2.35 | +3.50 | -3.95 | +66.20 |

Highlights:
- t86 star bot 2 (seat 0)
- t105 star bot 2 (seat 0)
- t137 star bot 5 (seat 2)
- t139 star bot 7 (seat 1)
- t141 star bot 2 (seat 0)
- t156 star bot 5 (seat 2)
- t157 star bot 2 (seat 0)
- t190 star bot 5 (seat 2)
- t329 died bot 2 (seat 0) lives left 2
- t329 kill bot 5 (seat 2) → bot 2 (seat 0)
- t517 died bot 7 (seat 1) lives left 2
- t517 kill bot 5 (seat 2) → bot 7 (seat 1)
- t904 died bot 2 (seat 0) lives left 1
- t904 kill bot 7 (seat 1) → bot 2 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 106310204  ended tick 1200

6/pierce P4 9 (k1 s3 L0 d3) | 0/shield P1 54 (k6 s16 L2 d1) | 11/cloak P3 26 (k2 s9 L1 d2) | 9/boost P2 50 (k0 s25 L0 d3)

m2 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P4 | 9 | 1 | 3 | 0 | 3 | 0 | 37 | 32 | 0 | 0 | False | 0 | -9.49 |
| 1 | 0 net 0 shield | shield | P1 | 54 | 6 | 16 | 2 | 1 | 0 | 106 | 80 | 0 | 3 | True | 1 | 149.59 |
| 2 | 11 net 11 cloak | cloak | P3 | 26 | 2 | 9 | 1 | 2 | 0 | 90 | 78 | 0 | 2 | True | 1 | 63.28 |
| 3 | 9 net 9 boost | boost | P2 | 50 | 0 | 25 | 0 | 3 | 0 | 73 | 63 | 0 | 0 | False | 0 | 182.07 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +24.00 | +3.00 | -4.50 | -21.14 | -9.00 | +0.00 | -1.25 | +1.00 | -1.60 | -9.49 |
| 1 | 0 | +128.00 | +18.00 | -2.00 | -3.56 | +9.00 | -0.50 | -1.85 | +6.50 | -4.00 | +149.59 |
| 2 | 11 | +72.00 | +6.00 | -4.00 | -7.12 | -3.00 | -0.50 | -2.20 | +6.00 | -3.90 | +63.28 |
| 3 | 9 | +200.00 | +0.00 | -5.00 | -12.48 | +3.00 | +0.00 | -1.30 | +1.00 | -3.15 | +182.07 |

Highlights:
- t72 star bot 9 (seat 3)
- t85 star bot 6 (seat 0)
- t105 star bot 9 (seat 3)
- t110 star bot 6 (seat 0)
- t132 star bot 6 (seat 0)
- t152 star bot 9 (seat 3)
- t162 star bot 0 (seat 1)
- t181 star bot 0 (seat 1)
- t269 died bot 9 (seat 3) lives left 2
- t269 kill bot 6 (seat 0) → bot 9 (seat 3)
- t333 died bot 6 (seat 0) lives left 2
- t333 kill bot 0 (seat 1) → bot 6 (seat 0)
- t428 died bot 6 (seat 0) lives left 1
- t428 kill bot 0 (seat 1) → bot 6 (seat 0)
- t474 died bot 11 (seat 2) lives left 2
- t474 kill bot 0 (seat 1) → bot 11 (seat 2)
- t535 died bot 9 (seat 3) lives left 1
- t535 kill bot 0 (seat 1) → bot 9 (seat 3)
- t599 died bot 6 (seat 0) lives left 0
- t599 kill bot 11 (seat 2) → bot 6 (seat 0)
- t884 died bot 11 (seat 2) lives left 1
- t884 kill bot 0 (seat 1) → bot 11 (seat 2)
- t1032 died bot 9 (seat 3) lives left 0
- t1032 kill bot 0 (seat 1) → bot 9 (seat 3)
- t1047 died bot 0 (seat 1) lives left 2
- t1047 kill bot 11 (seat 2) → bot 0 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 3  seed 1014649768  ended tick 1200

3/cloak P3 36 (k2 s13 L2 d1) | 1/boost P1 53 (k3 s21 L1 d2) | 10/pierce P2 46 (k2 s18 L2 d1) | 8/shield P4 28 (k0 s14 L0 d3)

m3 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 cloak | cloak | P3 | 36 | 2 | 13 | 2 | 1 | 0 | 106 | 98 | 0 | 3 | True | 1 | 99.89 |
| 1 | 1 net 1 boost | boost | P1 | 53 | 3 | 21 | 1 | 2 | 0 | 83 | 69 | 0 | 3 | True | 1 | 175.68 |
| 2 | 10 net 10 pierce | pierce | P2 | 46 | 2 | 18 | 2 | 1 | 0 | 92 | 86 | 0 | 1 | True | 0 | 145.24 |
| 3 | 8 net 8 shield | shield | P4 | 28 | 0 | 14 | 0 | 3 | 0 | 78 | 69 | 0 | 0 | False | 1 | 78.12 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 3 | +104.00 | +6.00 | -1.50 | -3.56 | -3.00 | -0.50 | -2.65 | +6.00 | -4.90 | +99.89 |
| 1 | 1 | +168.00 | +9.00 | -3.00 | -7.12 | +9.00 | -0.50 | -2.25 | +6.00 | -3.45 | +175.68 |
| 2 | 10 | +144.00 | +6.00 | -2.50 | -3.56 | +3.00 | +0.00 | -2.40 | +5.00 | -4.30 | +145.24 |
| 3 | 8 | +112.00 | +0.00 | -4.50 | -14.48 | -9.00 | -0.50 | -1.95 | +0.00 | -3.45 | +78.12 |

Highlights:
- t55 star bot 10 (seat 2)
- t88 star bot 3 (seat 0)
- t88 star bot 8 (seat 3)
- t105 star bot 8 (seat 3)
- t106 star bot 10 (seat 2)
- t110 star bot 3 (seat 0)
- t137 star bot 1 (seat 1)
- t143 star bot 1 (seat 1)
- t420 died bot 8 (seat 3) lives left 2
- t420 kill bot 1 (seat 1) → bot 8 (seat 3)
- t426 died bot 1 (seat 1) lives left 2
- t426 kill bot 10 (seat 2) → bot 1 (seat 1)
- t577 died bot 8 (seat 3) lives left 1
- t577 kill bot 1 (seat 1) → bot 8 (seat 3)
- t788 died bot 3 (seat 0) lives left 2
- t788 kill bot 1 (seat 1) → bot 3 (seat 0)
- t932 died bot 8 (seat 3) lives left 0
- t932 kill bot 10 (seat 2) → bot 8 (seat 3)
- t991 died bot 1 (seat 1) lives left 1
- t991 kill bot 3 (seat 0) → bot 1 (seat 1)
- t1029 died bot 10 (seat 2) lives left 2
- t1029 kill bot 3 (seat 0) → bot 10 (seat 2)
- later star pickups omitted (kept the first 8)
