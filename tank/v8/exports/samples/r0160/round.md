# warm 160 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 3.200e-05. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 7 10 5 8 / 6 0 11 1 / 4 9 2 3

PPO: 0:-0.078 1:0.023 2:-0.034 3:0.049 4:-0.011 5:0.050 6:-0.082 7:0.002 8:0.029 9:0.159 10:0.030 11:-0.061

Reward terms, mean per network seat: dense +19.46, taken_out -4.04, place +0.00, idle -5.29, star_denied -0.31, wasted -4.21, total +5.61, idle windows 10.6, shots 94.0, wasted 84.2, self hits 0.08.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 522302392  ended tick 1200

7/cloak P1 13 (k1 s3 L2 d1) | 10/pierce P3 12 (k2 s2 L1 d2) | 5/boost P4 10 (k2 s0 L2 d1) | 8/shield P2 12 (k0 s4 L2 d1)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P1 | 13 | 1 | 3 | 2 | 1 | 0 | 90 | 82 | 0 | 1 | True | 6 | 23.04 |
| 1 | 10 net 10 pierce | pierce | P3 | 12 | 2 | 2 | 1 | 2 | 0 | 91 | 83 | 0 | 2 | True | 8 | 3.38 |
| 2 | 5 net 5 boost | boost | P4 | 10 | 2 | 0 | 2 | 1 | 0 | 102 | 91 | 0 | 2 | True | 6 | -15.06 |
| 3 | 8 net 8 shield | shield | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 97 | 91 | 0 | 3 | True | 4 | 19.14 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +24.00 | +3.00 | -2.50 | -3.56 | +9.00 | -3.00 | -0.30 | +0.50 | -4.10 | +23.04 |
| 1 | 10 | +16.00 | +6.00 | -3.50 | -7.12 | +0.00 | -4.00 | -0.35 | +0.50 | -4.15 | +3.38 |
| 2 | 5 | +0.00 | +6.00 | -2.50 | -3.56 | -9.00 | -3.00 | -0.45 | +2.00 | -4.55 | -15.06 |
| 3 | 8 | +32.00 | +0.00 | -1.50 | -3.56 | +0.00 | -2.00 | -0.25 | -1.00 | -4.55 | +19.14 |

Highlights:
- t241 star bot 7 (seat 0)
- t265 star bot 7 (seat 0)
- t305 star bot 7 (seat 0)
- t397 star bot 10 (seat 1)
- t417 star bot 10 (seat 1)
- t460 died bot 10 (seat 1) lives left 2
- t460 kill bot 5 (seat 2) → bot 10 (seat 1)
- t461 star bot 8 (seat 3)
- t531 star bot 8 (seat 3)
- t558 died bot 7 (seat 0) lives left 2
- t558 kill bot 10 (seat 1) → bot 7 (seat 0)
- t593 died bot 5 (seat 2) lives left 2
- t593 kill bot 10 (seat 1) → bot 5 (seat 2)
- t686 star bot 8 (seat 3)
- t1054 died bot 10 (seat 1) lives left 1
- t1054 kill bot 5 (seat 2) → bot 10 (seat 1)
- t1112 died bot 8 (seat 3) lives left 2
- t1112 kill bot 7 (seat 0) → bot 8 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 766637482  ended tick 1200

6/pierce P3 7 (k1 s0 L2 d1) | 0/shield P1 10 (k2 s0 L2 d1) | 11/cloak P4 7 (k1 s0 L2 d1) | 1/boost P2 9 (k1 s2 L1 d2)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 87 | 75 | 0 | 2 | True | 8 | -10.91 |
| 1 | 0 net 0 shield | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 96 | 79 | 0 | 3 | True | 17 | 0.19 |
| 2 | 11 net 11 cloak | cloak | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 96 | 89 | 0 | 2 | True | 15 | -20.11 |
| 3 | 1 net 1 boost | boost | P2 | 9 | 1 | 2 | 1 | 2 | 0 | 100 | 89 | 0 | 1 | True | 13 | 2.43 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +0.00 | +3.00 | -2.00 | -3.56 | -6.00 | -4.00 | -0.10 | +5.50 | -3.75 | -10.91 |
| 1 | 0 | +0.00 | +6.00 | -1.50 | -2.76 | +9.00 | -8.50 | -0.10 | +2.00 | -3.95 | +0.19 |
| 2 | 11 | +0.00 | +3.00 | -2.00 | -3.56 | -6.00 | -7.50 | -0.10 | +0.50 | -4.45 | -20.11 |
| 3 | 1 | +16.00 | +3.00 | -4.00 | -7.12 | +3.00 | -6.50 | +0.00 | +2.50 | -4.45 | +2.43 |

Highlights:
- t593 star bot 1 (seat 3)
- t604 star bot 1 (seat 3)
- t676 died bot 1 (seat 3) lives left 2
- t676 kill bot 11 (seat 2) → bot 1 (seat 3)
- t792 died bot 6 (seat 0) lives left 2
- t792 kill bot 0 (seat 1) → bot 6 (seat 0)
- t925 died bot 1 (seat 3) lives left 1
- t925 kill bot 0 (seat 1) → bot 1 (seat 3)
- t1072 died bot 11 (seat 2) lives left 2
- t1072 kill bot 1 (seat 3) → bot 11 (seat 2)
- t1162 died bot 0 (seat 1) lives left 2
- t1162 kill bot 6 (seat 0) → bot 0 (seat 1)

## Match 3  seed 452812310  ended tick 1200

4/shield P4 4 (k0 s0 L2 d1) | 9/boost P1 37 (k3 s11 L3 d0) | 2/pierce P2 8 (k0 s3 L1 d2) | 3/cloak P3 7 (k1 s0 L2 d1)

m3 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 shield | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 88 | 85 | 0 | 3 | True | 20 | -27.93 |
| 1 | 9 net 9 boost | boost | P1 | 37 | 3 | 11 | 3 | 0 | 0 | 105 | 90 | 0 | 2 | True | 4 | 103.35 |
| 2 | 2 net 2 pierce | pierce | P2 | 8 | 0 | 3 | 1 | 2 | 0 | 93 | 82 | 0 | 3 | True | 11 | 8.23 |
| 3 | 3 net 3 cloak | cloak | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 83 | 74 | 1 | 1 | True | 15 | -18.46 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | +0.00 | +0.00 | -1.50 | -2.98 | -9.00 | -10.00 | -0.70 | +0.50 | -4.25 | -27.93 |
| 1 | 9 | +88.00 | +9.00 | -2.00 | +0.00 | +9.00 | -2.00 | -0.15 | +6.00 | -4.50 | +103.35 |
| 2 | 2 | +24.00 | +0.00 | -3.50 | -7.12 | +3.00 | -5.50 | -0.55 | +2.00 | -4.10 | +8.23 |
| 3 | 3 | +0.00 | +3.00 | -2.50 | -3.56 | -3.00 | -7.50 | -0.70 | -0.50 | -3.70 | -18.46 |

Highlights:
- t339 star bot 9 (seat 1)
- t345 star bot 9 (seat 1)
- t390 died bot 2 (seat 2) lives left 2
- t390 kill bot 9 (seat 1) → bot 2 (seat 2)
- t490 died bot 3 (seat 3) lives left 2
- t490 kill bot 9 (seat 1) → bot 3 (seat 3)
- t548 star bot 9 (seat 1)
- t554 star bot 9 (seat 1)
- t560 star bot 9 (seat 1)
- t654 star bot 9 (seat 1)
- t700 star bot 9 (seat 1)
- t740 star bot 2 (seat 2)
- t1087 died bot 2 (seat 2) lives left 1
- t1087 kill bot 3 (seat 3) → bot 2 (seat 2)
- t1151 died bot 4 (seat 0) lives left 2
- t1151 kill bot 9 (seat 1) → bot 4 (seat 0)
- later star pickups omitted (kept the first 8)
