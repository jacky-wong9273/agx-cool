# warm 4920 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.840e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 10 9 3 8 / 7 6 4 1 / 11 0 2 5

PPO: 0:0.172 1:0.087 2:0.300 3:-0.089 4:0.198 5:0.118 6:-0.028 7:0.055 8:0.088 9:0.187 10:0.150 11:0.094

Reward terms, mean per network seat: dense +102.92, taken_out -10.33, place +0.00, idle -0.54, star_denied -1.67, wasted -3.33, total +87.04, idle windows 1.1, shots 78.2, wasted 66.7, self hits 0.50.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 728396832  ended tick 1012

10/pierce P4 24 (k4 s5 L1 d2) | 9/boost P1 45 (k5 s15 L0 d3) | 3/cloak P3 25 (k1 s11 L0 d3) | 8/shield P2 28 (k0 s14 L0 d3)

m1 tally  kills=10 deaths=11 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P4 | 24 | 4 | 5 | 1 | 2 | 0 | 87 | 69 | 1 | 3 | True | 3 | 31.43 |
| 1 | 9 net 9 boost | boost | P1 | 45 | 5 | 15 | 0 | 3 | 1 | 84 | 68 | 2 | 0 | False | 0 | 119.81 |
| 2 | 3 net 3 cloak | cloak | P3 | 25 | 1 | 11 | 0 | 3 | 0 | 94 | 80 | 0 | 0 | False | 0 | 64.92 |
| 3 | 8 net 8 shield | shield | P2 | 28 | 0 | 14 | 0 | 3 | 0 | 80 | 70 | 1 | 0 | False | 1 | 91.09 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +40.00 | +12.00 | -3.00 | -7.12 | -9.00 | -1.50 | -2.00 | +5.50 | -3.45 | +31.43 |
| 1 | 9 | +120.00 | +15.00 | -4.50 | -15.14 | +9.00 | +0.00 | -1.15 | +0.00 | -3.40 | +119.81 |
| 2 | 3 | +88.00 | +3.00 | -4.50 | -12.88 | -3.00 | +0.00 | -1.70 | +0.00 | -4.00 | +64.92 |
| 3 | 8 | +112.00 | +0.00 | -4.50 | -14.06 | +3.00 | -0.50 | -1.35 | +0.00 | -3.50 | +91.09 |

Highlights:
- t81 star bot 8 (seat 3)
- t98 star bot 9 (seat 1)
- t150 star bot 3 (seat 2)
- t152 star bot 8 (seat 3)
- t159 star bot 9 (seat 1)
- t204 star bot 9 (seat 1)
- t210 star bot 9 (seat 1)
- t211 died bot 8 (seat 3) lives left 2
- t211 kill bot 9 (seat 1) → bot 8 (seat 3)
- t236 star bot 9 (seat 1)
- t255 died bot 9 (seat 1) lives left 2
- t255 kill bot 10 (seat 0) → bot 9 (seat 1)
- t334 died bot 3 (seat 2) lives left 2
- t334 kill bot 9 (seat 1) → bot 3 (seat 2)
- t472 died bot 3 (seat 2) lives left 1
- t472 kill bot 10 (seat 0) → bot 3 (seat 2)
- t596 died bot 10 (seat 0) lives left 2
- t596 kill bot 9 (seat 1) → bot 10 (seat 0)
- t671 died bot 9 (seat 1) lives left 1
- t671 kill bot 10 (seat 0) → bot 9 (seat 1)
- t724 died bot 8 (seat 3) lives left 1
- t724 kill bot 9 (seat 1) → bot 8 (seat 3)
- t860 died bot 10 (seat 0) lives left 1
- t860 kill bot 9 (seat 1) → bot 10 (seat 0)
- t899 died bot 9 (seat 1) lives left 0 (own_shell)
- t953 died bot 8 (seat 3) lives left 0
- t953 kill bot 3 (seat 2) → bot 8 (seat 3)
- t1012 died bot 3 (seat 2) lives left 0
- t1012 kill bot 10 (seat 0) → bot 3 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 9040793  ended tick 1200

7/cloak P4 26 (k2 s9 L1 d2) | 6/pierce P2 32 (k2 s11 L2 d1) | 4/shield P3 27 (k1 s12 L0 d3) | 1/boost P1 36 (k2 s14 L1 d2)

m2 tally  kills=7 deaths=8 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P4 | 26 | 2 | 9 | 1 | 2 | 0 | 69 | 61 | 0 | 3 | True | 1 | 58.98 |
| 1 | 6 net 6 pierce | pierce | P2 | 32 | 2 | 11 | 2 | 1 | 0 | 95 | 91 | 0 | 3 | True | 4 | 88.64 |
| 2 | 4 net 4 shield | shield | P3 | 27 | 1 | 12 | 0 | 3 | 0 | 81 | 72 | 0 | 0 | False | 1 | 71.74 |
| 3 | 1 net 1 boost | boost | P1 | 36 | 2 | 14 | 1 | 2 | 1 | 101 | 87 | 2 | 1 | True | 0 | 115.43 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +72.00 | +6.00 | -3.00 | -7.12 | -9.00 | -0.50 | -1.85 | +5.50 | -3.05 | +58.98 |
| 1 | 6 | +88.00 | +6.00 | -1.50 | -3.56 | +3.00 | -2.00 | -1.75 | +5.00 | -4.55 | +88.64 |
| 2 | 4 | +96.00 | +3.00 | -4.50 | -14.56 | -3.00 | -0.50 | -1.10 | +0.00 | -3.60 | +71.74 |
| 3 | 1 | +112.00 | +6.00 | -4.00 | -7.12 | +9.00 | +0.00 | -1.60 | +5.50 | -4.35 | +115.43 |

Highlights:
- t66 star bot 1 (seat 3)
- t102 star bot 6 (seat 1)
- t110 star bot 7 (seat 0)
- t135 star bot 6 (seat 1)
- t222 star bot 7 (seat 0)
- t223 star bot 1 (seat 3)
- t253 star bot 7 (seat 0)
- t284 star bot 4 (seat 2)
- t331 died bot 1 (seat 3) lives left 2
- t331 kill bot 7 (seat 0) → bot 1 (seat 3)
- t402 died bot 4 (seat 2) lives left 2
- t402 kill bot 1 (seat 3) → bot 4 (seat 2)
- t543 died bot 6 (seat 1) lives left 2
- t543 kill bot 7 (seat 0) → bot 6 (seat 1)
- t603 died bot 7 (seat 0) lives left 2
- t603 kill bot 4 (seat 2) → bot 7 (seat 0)
- t681 died bot 4 (seat 2) lives left 1
- t681 kill bot 6 (seat 1) → bot 4 (seat 2)
- t733 died bot 1 (seat 3) lives left 1 (own_shell)
- t863 died bot 7 (seat 0) lives left 1
- t863 kill bot 1 (seat 3) → bot 7 (seat 0)
- t928 died bot 4 (seat 2) lives left 0
- t928 kill bot 6 (seat 1) → bot 4 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 3  seed 898050391  ended tick 1200

11/cloak P3 24 (k2 s9 L0 d3) | 0/shield P2 49 (k3 s19 L1 d2) | 2/pierce P4 14 (k0 s7 L0 d3) | 5/boost P1 57 (k5 s20 L1 d2)

m3 tally  kills=10 deaths=10 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 11 net 11 cloak | cloak | P3 | 24 | 2 | 9 | 0 | 3 | 0 | 48 | 41 | 0 | 0 | False | 0 | 52.74 |
| 1 | 0 net 0 shield | shield | P2 | 49 | 3 | 19 | 1 | 2 | 0 | 99 | 85 | 0 | 2 | True | 0 | 151.83 |
| 2 | 2 net 2 pierce | pierce | P4 | 14 | 0 | 7 | 0 | 3 | 0 | 2 | 2 | 0 | 0 | False | 3 | 24.44 |
| 3 | 5 net 5 boost | boost | P1 | 57 | 5 | 20 | 1 | 2 | 0 | 98 | 74 | 0 | 3 | True | 0 | 173.43 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 11 | +72.00 | +6.00 | -4.50 | -13.76 | -3.00 | +0.00 | -1.95 | +0.00 | -2.05 | +52.74 |
| 1 | 0 | +152.00 | +9.00 | -4.00 | -7.12 | +3.00 | +0.00 | -1.80 | +5.00 | -4.25 | +151.83 |
| 2 | 2 | +56.00 | +0.00 | -4.50 | -14.46 | -9.00 | -1.50 | -2.00 | +0.00 | -0.10 | +24.44 |
| 3 | 5 | +160.00 | +15.00 | -3.00 | -7.12 | +9.00 | +0.00 | -1.75 | +5.00 | -3.70 | +173.43 |

Highlights:
- t57 star bot 11 (seat 0)
- t76 star bot 2 (seat 2)
- t113 star bot 11 (seat 0)
- t113 died bot 2 (seat 2) lives left 2
- t113 kill bot 5 (seat 3) → bot 2 (seat 2)
- t114 star bot 0 (seat 1)
- t122 star bot 5 (seat 3)
- t153 star bot 5 (seat 3)
- t164 star bot 5 (seat 3)
- t198 star bot 0 (seat 1)
- t227 died bot 0 (seat 1) lives left 2
- t227 kill bot 5 (seat 3) → bot 0 (seat 1)
- t312 died bot 11 (seat 0) lives left 2
- t312 kill bot 0 (seat 1) → bot 11 (seat 0)
- t384 died bot 5 (seat 3) lives left 2
- t384 kill bot 0 (seat 1) → bot 5 (seat 3)
- t482 died bot 0 (seat 1) lives left 1
- t482 kill bot 11 (seat 0) → bot 0 (seat 1)
- t521 died bot 2 (seat 2) lives left 1
- t521 kill bot 5 (seat 3) → bot 2 (seat 2)
- t706 died bot 11 (seat 0) lives left 1
- t706 kill bot 5 (seat 3) → bot 11 (seat 0)
- t785 died bot 5 (seat 3) lives left 1
- t785 kill bot 11 (seat 0) → bot 5 (seat 3)
- t933 died bot 2 (seat 2) lives left 0
- t933 kill bot 0 (seat 1) → bot 2 (seat 2)
- t968 died bot 11 (seat 0) lives left 0
- t968 kill bot 5 (seat 3) → bot 11 (seat 0)
- later star pickups omitted (kept the first 8)
