# warm 600 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.200e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 3 4 9 2 / 6 5 8 11 / 1 0 7 10

PPO: 0:-0.053 1:0.060 2:-0.049 3:0.053 4:0.155 5:0.117 6:-0.038 7:0.073 8:0.086 9:0.227 10:0.026 11:0.072

Reward terms, mean per network seat: dense +86.38, taken_out -6.41, place +0.00, idle -0.71, star_denied -1.46, wasted -3.76, total +74.04, idle windows 1.4, shots 85.4, wasted 75.2, self hits 0.42.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 226118712  ended tick 1200

3/cloak P4 20 (k4 s3 L1 d2) | 4/shield P2 27 (k1 s11 L1 d2) | 9/boost P3 24 (k0 s12 L0 d3) | 2/pierce P1 29 (k3 s9 L1 d2)

m1 tally  kills=8 deaths=9 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 cloak | cloak | P4 | 20 | 4 | 3 | 1 | 2 | 0 | 98 | 82 | 0 | 3 | True | 3 | 14.18 |
| 1 | 4 net 4 shield | shield | P2 | 27 | 1 | 11 | 1 | 2 | 0 | 44 | 40 | 0 | 3 | True | 2 | 86.68 |
| 2 | 9 net 9 boost | boost | P3 | 24 | 0 | 12 | 0 | 3 | 0 | 85 | 72 | 1 | 0 | False | 1 | 72.78 |
| 3 | 2 net 2 pierce | pierce | P1 | 29 | 3 | 9 | 1 | 2 | 1 | 103 | 88 | 2 | 3 | True | 0 | 80.68 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 3 | +24.00 | +12.00 | -3.00 | -7.12 | -9.00 | -1.50 | -1.60 | +4.50 | -4.10 | +14.18 |
| 1 | 4 | +88.00 | +3.00 | -3.00 | -7.12 | +3.00 | -1.00 | -1.20 | +7.00 | -2.00 | +86.68 |
| 2 | 9 | +96.00 | +0.00 | -4.50 | -11.82 | -3.00 | -0.50 | -0.80 | +1.00 | -3.60 | +72.78 |
| 3 | 2 | +72.00 | +9.00 | -3.00 | -7.12 | +9.00 | +0.00 | -1.30 | +6.50 | -4.40 | +80.68 |

Highlights:
- t36 died bot 2 (seat 3) lives left 2 (own_shell)
- t110 star bot 9 (seat 2)
- t113 star bot 4 (seat 1)
- t135 star bot 9 (seat 2)
- t138 star bot 2 (seat 3)
- t161 star bot 9 (seat 2)
- t169 star bot 2 (seat 3)
- t178 star bot 4 (seat 1)
- t220 star bot 2 (seat 3)
- t418 died bot 9 (seat 2) lives left 2
- t418 kill bot 2 (seat 3) → bot 9 (seat 2)
- t426 died bot 4 (seat 1) lives left 2
- t426 kill bot 3 (seat 0) → bot 4 (seat 1)
- t615 died bot 9 (seat 2) lives left 1
- t615 kill bot 3 (seat 0) → bot 9 (seat 2)
- t681 died bot 3 (seat 0) lives left 2
- t681 kill bot 2 (seat 3) → bot 3 (seat 0)
- t821 died bot 4 (seat 1) lives left 1
- t821 kill bot 2 (seat 3) → bot 4 (seat 1)
- t976 died bot 2 (seat 3) lives left 1
- t976 kill bot 3 (seat 0) → bot 2 (seat 3)
- t1065 died bot 9 (seat 2) lives left 0
- t1065 kill bot 3 (seat 0) → bot 9 (seat 2)
- t1092 died bot 3 (seat 0) lives left 1
- t1092 kill bot 4 (seat 1) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 396887952  ended tick 1200

6/pierce P3 33 (k1 s13 L2 d1) | 5/boost P2 34 (k2 s13 L1 d2) | 8/shield P1 36 (k2 s12 L3 d0) | 11/cloak P4 11 (k1 s3 L1 d2)

m2 tally  kills=6 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P3 | 33 | 1 | 13 | 2 | 1 | 0 | 96 | 89 | 0 | 0 | False | 2 | 93.61 |
| 1 | 5 net 5 boost | boost | P2 | 34 | 2 | 13 | 1 | 2 | 0 | 74 | 67 | 0 | 3 | True | 0 | 104.13 |
| 2 | 8 net 8 shield | shield | P1 | 36 | 2 | 12 | 3 | 0 | 0 | 95 | 82 | 0 | 2 | True | 1 | 110.45 |
| 3 | 11 net 11 cloak | cloak | P4 | 11 | 1 | 3 | 1 | 2 | 0 | 87 | 83 | 0 | 3 | True | 0 | 7.83 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +104.00 | +3.00 | -1.50 | -2.04 | -3.00 | -1.00 | -1.40 | +0.00 | -4.45 | +93.61 |
| 1 | 5 | +104.00 | +6.00 | -3.00 | -7.12 | +3.00 | +0.00 | -1.40 | +6.00 | -3.35 | +104.13 |
| 2 | 8 | +96.00 | +6.00 | -0.50 | +0.00 | +9.00 | -0.50 | -1.45 | +6.00 | -4.10 | +110.45 |
| 3 | 11 | +24.00 | +3.00 | -3.00 | -7.12 | -9.00 | +0.00 | -1.90 | +6.00 | -4.15 | +7.83 |

Highlights:
- t62 star bot 5 (seat 1)
- t121 star bot 5 (seat 1)
- t175 star bot 5 (seat 1)
- t175 star bot 8 (seat 2)
- t215 star bot 6 (seat 0)
- t221 star bot 5 (seat 1)
- t255 star bot 5 (seat 1)
- t271 star bot 8 (seat 2)
- t408 died bot 5 (seat 1) lives left 2
- t408 kill bot 8 (seat 2) → bot 5 (seat 1)
- t674 died bot 11 (seat 3) lives left 2
- t674 kill bot 6 (seat 0) → bot 11 (seat 3)
- t674 kill bot 5 (seat 1) → bot 11 (seat 3)
- t933 died bot 11 (seat 3) lives left 1
- t933 kill bot 5 (seat 1) → bot 11 (seat 3)
- t1098 died bot 5 (seat 1) lives left 1
- t1098 kill bot 8 (seat 2) → bot 5 (seat 1)
- t1198 died bot 6 (seat 0) lives left 2
- t1198 kill bot 11 (seat 3) → bot 6 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 269547033  ended tick 1200

1/boost P2 30 (k2 s11 L1 d2) | 0/shield P1 33 (k1 s13 L2 d1) | 7/cloak P4 25 (k3 s8 L0 d3) | 10/pierce P3 30 (k2 s11 L1 d2)

m3 tally  kills=8 deaths=8 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 boost | boost | P2 | 30 | 2 | 11 | 1 | 2 | 0 | 97 | 83 | 0 | 2 | True | 1 | 82.63 |
| 1 | 0 net 0 shield | shield | P1 | 33 | 1 | 13 | 2 | 1 | 0 | 82 | 73 | 1 | 1 | True | 2 | 109.79 |
| 2 | 7 net 7 cloak | cloak | P4 | 25 | 3 | 8 | 0 | 3 | 0 | 63 | 55 | 0 | 0 | False | 3 | 44.80 |
| 3 | 10 net 10 pierce | pierce | P3 | 30 | 2 | 11 | 1 | 2 | 0 | 101 | 88 | 1 | 1 | True | 2 | 80.88 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | +88.00 | +6.00 | -3.50 | -7.12 | +0.00 | -0.50 | -1.60 | +5.50 | -4.15 | +82.63 |
| 1 | 0 | +104.00 | +3.00 | -2.50 | -3.56 | +9.00 | -1.00 | -1.50 | +6.00 | -3.65 | +109.79 |
| 2 | 7 | +64.00 | +9.00 | -4.50 | -9.70 | -9.00 | -1.50 | -1.75 | +1.00 | -2.75 | +44.80 |
| 3 | 10 | +88.00 | +6.00 | -4.00 | -7.12 | +0.00 | -1.00 | -1.60 | +5.00 | -4.40 | +80.88 |

Highlights:
- t186 star bot 10 (seat 3)
- t210 star bot 0 (seat 1)
- t228 star bot 10 (seat 3)
- t255 star bot 0 (seat 1)
- t263 star bot 10 (seat 3)
- t265 star bot 1 (seat 0)
- t306 star bot 10 (seat 3)
- t313 star bot 7 (seat 2)
- t364 died bot 7 (seat 2) lives left 2
- t364 kill bot 10 (seat 3) → bot 7 (seat 2)
- t571 died bot 10 (seat 3) lives left 2
- t571 kill bot 7 (seat 2) → bot 10 (seat 3)
- t696 died bot 1 (seat 0) lives left 2
- t696 kill bot 7 (seat 2) → bot 1 (seat 0)
- t751 died bot 10 (seat 3) lives left 1
- t751 kill bot 1 (seat 0) → bot 10 (seat 3)
- t798 died bot 7 (seat 2) lives left 1
- t798 kill bot 1 (seat 0) → bot 7 (seat 2)
- t964 died bot 0 (seat 1) lives left 2
- t964 kill bot 7 (seat 2) → bot 0 (seat 1)
- t1103 died bot 1 (seat 0) lives left 1
- t1103 kill bot 10 (seat 3) → bot 1 (seat 0)
- t1171 died bot 7 (seat 2) lives left 0
- t1171 kill bot 0 (seat 1) → bot 7 (seat 2)
- later star pickups omitted (kept the first 8)
