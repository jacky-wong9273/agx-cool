# warm 4600 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.200e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 7 9 6 8 / 4 2 5 3 / 1 0 11 10

PPO: 0:0.008 1:0.008 2:0.011 3:0.076 4:0.057 5:0.166 6:0.185 7:0.080 8:0.134 9:0.076 10:-0.047 11:0.020

Reward terms, mean per network seat: dense +97.96, taken_out -8.56, place +0.00, idle -0.62, star_denied -1.61, wasted -3.73, total +83.43, idle windows 1.2, shots 85.8, wasted 74.7, self hits 0.33.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 916082547  ended tick 1200

7/cloak P1 39 (k3 s15 L0 d3) | 9/boost P2 33 (k3 s11 L1 d2) | 6/pierce P4 25 (k1 s11 L0 d3) | 8/shield P3 29 (k3 s9 L1 d2)

m1 tally  kills=10 deaths=10 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P1 | 39 | 3 | 15 | 0 | 3 | 0 | 74 | 62 | 0 | 0 | False | 1 | 120.03 |
| 1 | 9 net 9 boost | boost | P2 | 33 | 3 | 11 | 1 | 2 | 0 | 103 | 89 | 1 | 2 | True | 1 | 88.68 |
| 2 | 6 net 6 pierce | pierce | P4 | 25 | 1 | 11 | 0 | 3 | 0 | 67 | 59 | 1 | 0 | False | 2 | 55.48 |
| 3 | 8 net 8 shield | shield | P3 | 29 | 3 | 9 | 1 | 2 | 0 | 103 | 85 | 0 | 3 | True | 2 | 65.78 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +120.00 | +9.00 | -4.50 | -9.32 | +9.00 | -0.50 | -1.55 | +1.00 | -3.10 | +120.03 |
| 1 | 9 | +88.00 | +9.00 | -3.50 | -7.12 | +3.00 | -0.50 | -1.75 | +6.00 | -4.45 | +88.68 |
| 2 | 6 | +88.00 | +3.00 | -4.50 | -18.22 | -9.00 | -1.00 | -0.85 | +1.00 | -2.95 | +55.48 |
| 3 | 8 | +72.00 | +9.00 | -3.00 | -6.62 | -3.00 | -1.00 | -1.85 | +4.50 | -4.25 | +65.78 |

Highlights:
- t106 star bot 7 (seat 0)
- t116 star bot 9 (seat 1)
- t134 star bot 8 (seat 3)
- t149 star bot 9 (seat 1)
- t219 star bot 7 (seat 0)
- t221 star bot 9 (seat 1)
- t221 star bot 6 (seat 2)
- t231 star bot 6 (seat 2)
- t394 died bot 6 (seat 2) lives left 2
- t394 kill bot 7 (seat 0) → bot 6 (seat 2)
- t438 died bot 7 (seat 0) lives left 2
- t438 kill bot 8 (seat 3) → bot 7 (seat 0)
- t591 died bot 6 (seat 2) lives left 1
- t591 kill bot 7 (seat 0) → bot 6 (seat 2)
- t705 died bot 9 (seat 1) lives left 2
- t705 kill bot 6 (seat 2) → bot 9 (seat 1)
- t720 died bot 8 (seat 3) lives left 2
- t720 kill bot 7 (seat 0) → bot 8 (seat 3)
- t745 died bot 6 (seat 2) lives left 0
- t745 kill bot 9 (seat 1) → bot 6 (seat 2)
- t858 died bot 9 (seat 1) lives left 1
- t858 kill bot 8 (seat 3) → bot 9 (seat 1)
- t950 died bot 7 (seat 0) lives left 1
- t950 kill bot 8 (seat 3) → bot 7 (seat 0)
- t1147 died bot 8 (seat 3) lives left 1
- t1147 kill bot 9 (seat 1) → bot 8 (seat 3)
- t1190 died bot 7 (seat 0) lives left 0
- t1190 kill bot 9 (seat 1) → bot 7 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 500926781  ended tick 1200

4/shield P3 16 (k0 s6 L2 d1) | 2/pierce P1 51 (k5 s16 L2 d1) | 5/boost P4 16 (k0 s8 L0 d3) | 3/cloak P2 38 (k2 s15 L1 d2)

m2 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 shield | shield | P3 | 16 | 0 | 6 | 2 | 1 | 0 | 57 | 53 | 0 | 1 | True | 4 | 33.84 |
| 1 | 2 net 2 pierce | pierce | P1 | 51 | 5 | 16 | 2 | 1 | 0 | 86 | 73 | 0 | 1 | True | 1 | 145.84 |
| 2 | 5 net 5 boost | boost | P4 | 16 | 0 | 8 | 0 | 3 | 0 | 59 | 57 | 0 | 0 | False | 2 | 34.18 |
| 3 | 3 net 3 cloak | cloak | P2 | 38 | 2 | 15 | 1 | 2 | 0 | 101 | 92 | 0 | 3 | True | 1 | 116.78 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | +48.00 | +0.00 | -2.50 | -3.56 | -6.00 | -2.00 | -1.95 | +4.50 | -2.65 | +33.84 |
| 1 | 2 | +128.00 | +15.00 | -3.00 | -3.56 | +9.00 | -0.50 | -1.45 | +6.00 | -3.65 | +145.84 |
| 2 | 5 | +64.00 | +0.00 | -4.50 | -14.02 | -6.00 | -1.00 | -1.45 | +0.00 | -2.85 | +34.18 |
| 3 | 3 | +120.00 | +6.00 | -3.00 | -7.12 | +3.00 | -0.50 | -1.50 | +4.50 | -4.60 | +116.78 |

Highlights:
- t86 star bot 2 (seat 1)
- t107 star bot 3 (seat 3)
- t130 star bot 2 (seat 1)
- t204 star bot 2 (seat 1)
- t212 star bot 5 (seat 2)
- t218 star bot 3 (seat 3)
- t230 star bot 2 (seat 1)
- t281 star bot 3 (seat 3)
- t378 died bot 5 (seat 2) lives left 2
- t378 kill bot 2 (seat 1) → bot 5 (seat 2)
- t462 died bot 4 (seat 0) lives left 2
- t462 kill bot 2 (seat 1) → bot 4 (seat 0)
- t521 died bot 2 (seat 1) lives left 2
- t521 kill bot 3 (seat 3) → bot 2 (seat 1)
- t620 died bot 5 (seat 2) lives left 1
- t620 kill bot 2 (seat 1) → bot 5 (seat 2)
- t724 died bot 3 (seat 3) lives left 2
- t724 kill bot 2 (seat 1) → bot 3 (seat 3)
- t955 died bot 5 (seat 2) lives left 0
- t955 kill bot 3 (seat 3) → bot 5 (seat 2)
- t1025 died bot 3 (seat 3) lives left 1
- t1025 kill bot 2 (seat 1) → bot 3 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 3  seed 513790443  ended tick 1200

1/boost P1 46 (k2 s19 L1 d2) | 0/shield P3 28 (k2 s10 L1 d2) | 11/cloak P4 21 (k1 s9 L0 d3) | 10/pierce P2 32 (k4 s9 L1 d2)

m3 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 boost | boost | P1 | 46 | 2 | 19 | 1 | 2 | 0 | 97 | 86 | 0 | 3 | True | 0 | 154.80 |
| 1 | 0 net 0 shield | shield | P3 | 28 | 2 | 10 | 1 | 2 | 0 | 105 | 87 | 0 | 1 | True | 0 | 68.18 |
| 2 | 11 net 11 cloak | cloak | P4 | 21 | 1 | 9 | 0 | 3 | 0 | 82 | 72 | 1 | 0 | False | 0 | 43.12 |
| 3 | 10 net 10 pierce | pierce | P2 | 32 | 4 | 9 | 1 | 2 | 0 | 95 | 81 | 1 | 1 | True | 1 | 74.43 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | +152.00 | +6.00 | -4.00 | -6.50 | +9.00 | +0.00 | -1.40 | +4.00 | -4.30 | +154.80 |
| 1 | 0 | +80.00 | +6.00 | -5.00 | -7.12 | -3.00 | +0.00 | -1.85 | +3.50 | -4.35 | +68.18 |
| 2 | 11 | +72.00 | +3.00 | -5.00 | -12.48 | -9.00 | +0.00 | -1.80 | +0.00 | -3.60 | +43.12 |
| 3 | 10 | +72.00 | +12.00 | -5.00 | -7.12 | +3.00 | -0.50 | -1.90 | +6.00 | -4.05 | +74.43 |

Highlights:
- t75 star bot 1 (seat 0)
- t81 died bot 0 (seat 1) lives left 2
- t81 kill bot 1 (seat 0) → bot 0 (seat 1)
- t93 star bot 1 (seat 0)
- t107 star bot 1 (seat 0)
- t113 star bot 10 (seat 3)
- t121 star bot 1 (seat 0)
- t159 star bot 0 (seat 1)
- t181 star bot 1 (seat 0)
- t181 star bot 11 (seat 2)
- t229 died bot 11 (seat 2) lives left 2
- t229 kill bot 10 (seat 3) → bot 11 (seat 2)
- t388 died bot 1 (seat 0) lives left 2
- t388 kill bot 10 (seat 3) → bot 1 (seat 0)
- t541 died bot 11 (seat 2) lives left 1
- t541 kill bot 10 (seat 3) → bot 11 (seat 2)
- t620 died bot 10 (seat 3) lives left 2
- t620 kill bot 1 (seat 0) → bot 10 (seat 3)
- t805 died bot 10 (seat 3) lives left 1
- t805 kill bot 0 (seat 1) → bot 10 (seat 3)
- t840 died bot 0 (seat 1) lives left 1
- t840 kill bot 11 (seat 2) → bot 0 (seat 1)
- t1032 died bot 11 (seat 2) lives left 0
- t1032 kill bot 0 (seat 1) → bot 11 (seat 2)
- t1153 died bot 1 (seat 0) lives left 1
- t1153 kill bot 10 (seat 3) → bot 1 (seat 0)
- later star pickups omitted (kept the first 8)
