# warm 820 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.640e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 2 8 3 9 / 11 0 6 5 / 4 1 10 7

PPO: 0:0.103 1:0.602 2:0.240 3:0.116 4:0.122 5:-0.002 6:-0.005 7:0.024 8:-0.067 9:0.030 10:0.035 11:-0.007

Reward terms, mean per network seat: dense +76.17, taken_out -8.46, place +0.00, idle -0.46, star_denied -1.20, wasted -3.40, total +62.65, idle windows 0.9, shots 81.3, wasted 68.0, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 127166378  ended tick 1200

2/pierce P4 8 (k2 s1 L0 d3) | 8/shield P3 23 (k3 s6 L1 d2) | 3/cloak P1 31 (k5 s7 L1 d2) | 9/boost P2 30 (k0 s15 L0 d3)

m1 tally  kills=10 deaths=10 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 pierce | pierce | P4 | 8 | 2 | 1 | 0 | 3 | 0 | 79 | 68 | 1 | 0 | False | 1 | -19.72 |
| 1 | 8 net 8 shield | shield | P3 | 23 | 3 | 6 | 1 | 2 | 0 | 82 | 66 | 0 | 3 | True | 1 | 42.45 |
| 2 | 3 net 3 cloak | cloak | P1 | 31 | 5 | 7 | 1 | 2 | 0 | 88 | 64 | 0 | 1 | True | 0 | 68.08 |
| 3 | 9 net 9 boost | boost | P2 | 30 | 0 | 15 | 0 | 3 | 0 | 93 | 78 | 2 | 0 | False | 1 | 102.14 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | +8.00 | +6.00 | -4.50 | -15.32 | -9.00 | -0.50 | -1.00 | +0.00 | -3.40 | -19.72 |
| 1 | 8 | +48.00 | +9.00 | -3.00 | -6.60 | -3.00 | -0.50 | -1.15 | +3.00 | -3.30 | +42.45 |
| 2 | 3 | +56.00 | +15.00 | -4.00 | -7.12 | +9.00 | +0.00 | -1.10 | +3.50 | -3.20 | +68.08 |
| 3 | 9 | +120.00 | +0.00 | -4.50 | -11.26 | +3.00 | -0.50 | -0.70 | +0.00 | -3.90 | +102.14 |

Highlights:
- t96 star bot 3 (seat 2)
- t105 star bot 3 (seat 2)
- t108 star bot 9 (seat 3)
- t114 star bot 9 (seat 3)
- t152 star bot 9 (seat 3)
- t157 star bot 8 (seat 1)
- t161 star bot 3 (seat 2)
- t213 died bot 2 (seat 0) lives left 2
- t213 kill bot 8 (seat 1) → bot 2 (seat 0)
- t231 star bot 9 (seat 3)
- t569 died bot 3 (seat 2) lives left 2
- t569 kill bot 8 (seat 1) → bot 3 (seat 2)
- t648 died bot 8 (seat 1) lives left 2
- t648 kill bot 2 (seat 0) → bot 8 (seat 1)
- t664 died bot 2 (seat 0) lives left 1
- t664 kill bot 3 (seat 2) → bot 2 (seat 0)
- t713 died bot 9 (seat 3) lives left 2
- t713 kill bot 3 (seat 2) → bot 9 (seat 3)
- t814 died bot 3 (seat 2) lives left 1
- t814 kill bot 8 (seat 1) → bot 3 (seat 2)
- t817 died bot 9 (seat 3) lives left 1
- t817 kill bot 2 (seat 0) → bot 9 (seat 3)
- t890 died bot 2 (seat 0) lives left 0
- t890 kill bot 3 (seat 2) → bot 2 (seat 0)
- t1093 died bot 9 (seat 3) lives left 0
- t1093 kill bot 3 (seat 2) → bot 9 (seat 3)
- t1148 died bot 8 (seat 1) lives left 1
- t1148 kill bot 3 (seat 2) → bot 8 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 660106264  ended tick 1200

11/cloak P2 34 (k2 s12 L2 d1) | 0/shield P3 31 (k3 s9 L2 d1) | 6/pierce P4 13 (k1 s5 L0 d3) | 5/boost P1 35 (k1 s15 L1 d2)

m2 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 11 net 11 cloak | cloak | P2 | 34 | 2 | 12 | 2 | 1 | 0 | 103 | 90 | 0 | 1 | True | 0 | 96.99 |
| 1 | 0 net 0 shield | shield | P3 | 31 | 3 | 9 | 2 | 1 | 0 | 103 | 88 | 0 | 1 | True | 1 | 71.44 |
| 2 | 6 net 6 pierce | pierce | P4 | 13 | 1 | 5 | 0 | 3 | 0 | 81 | 70 | 0 | 0 | False | 1 | 11.77 |
| 3 | 5 net 5 boost | boost | P1 | 35 | 1 | 15 | 1 | 2 | 0 | 32 | 27 | 0 | 2 | True | 0 | 124.23 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 11 | +96.00 | +6.00 | -3.00 | -3.56 | +3.00 | +0.00 | -1.45 | +4.50 | -4.50 | +96.99 |
| 1 | 0 | +72.00 | +9.00 | -2.50 | -3.56 | -3.00 | -0.50 | -1.60 | +6.00 | -4.40 | +71.44 |
| 2 | 6 | +40.00 | +3.00 | -4.50 | -12.28 | -9.00 | -0.50 | -1.45 | +0.00 | -3.50 | +11.77 |
| 3 | 5 | +120.00 | +3.00 | -4.00 | -7.12 | +9.00 | +0.00 | -1.30 | +6.00 | -1.35 | +124.23 |

Highlights:
- t100 star bot 5 (seat 3)
- t147 star bot 5 (seat 3)
- t168 star bot 5 (seat 3)
- t213 star bot 0 (seat 1)
- t269 star bot 11 (seat 0)
- t307 star bot 0 (seat 1)
- t307 star bot 5 (seat 3)
- t345 star bot 5 (seat 3)
- t382 died bot 5 (seat 3) lives left 2
- t382 kill bot 11 (seat 0) → bot 5 (seat 3)
- t384 died bot 6 (seat 2) lives left 2
- t384 kill bot 0 (seat 1) → bot 6 (seat 2)
- t583 died bot 6 (seat 2) lives left 1
- t583 kill bot 0 (seat 1) → bot 6 (seat 2)
- t673 died bot 5 (seat 3) lives left 1
- t673 kill bot 6 (seat 2) → bot 5 (seat 3)
- t846 died bot 11 (seat 0) lives left 2
- t846 kill bot 0 (seat 1) → bot 11 (seat 0)
- t954 died bot 0 (seat 1) lives left 2
- t954 kill bot 5 (seat 3) → bot 0 (seat 1)
- t1042 died bot 6 (seat 2) lives left 0
- t1042 kill bot 11 (seat 0) → bot 6 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 3  seed 270829401  ended tick 1200

4/shield P2 26 (k2 s8 L2 d1) | 1/boost P4 12 (k0 s6 L0 d3) | 10/pierce P3 25 (k1 s10 L1 d2) | 7/cloak P1 40 (k4 s12 L2 d1)

m3 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 shield | shield | P2 | 26 | 2 | 8 | 2 | 1 | 0 | 101 | 89 | 0 | 1 | True | 1 | 64.09 |
| 1 | 1 net 1 boost | boost | P4 | 12 | 0 | 6 | 0 | 3 | 0 | 50 | 44 | 0 | 0 | False | 1 | 10.61 |
| 2 | 10 net 10 pierce | pierce | P3 | 25 | 1 | 10 | 1 | 2 | 0 | 77 | 62 | 0 | 2 | True | 2 | 69.48 |
| 3 | 7 net 7 cloak | cloak | P1 | 40 | 4 | 12 | 2 | 1 | 0 | 87 | 70 | 0 | 2 | True | 2 | 110.24 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | +64.00 | +6.00 | -3.50 | -3.56 | +3.00 | -0.50 | -1.40 | +4.50 | -4.45 | +64.09 |
| 1 | 1 | +48.00 | +0.00 | -4.50 | -20.44 | -9.00 | -0.50 | -0.75 | +0.00 | -2.20 | +10.61 |
| 2 | 10 | +80.00 | +3.00 | -4.00 | -7.12 | -3.00 | -1.00 | -1.30 | +6.00 | -3.10 | +69.48 |
| 3 | 7 | +96.00 | +12.00 | -3.50 | -3.56 | +9.00 | -1.00 | -1.20 | +6.00 | -3.50 | +110.24 |

Highlights:
- t137 star bot 1 (seat 1)
- t152 star bot 1 (seat 1)
- t168 star bot 7 (seat 3)
- t169 star bot 10 (seat 2)
- t209 star bot 10 (seat 2)
- t230 star bot 10 (seat 2)
- t260 star bot 10 (seat 2)
- t273 star bot 7 (seat 3)
- t298 died bot 1 (seat 1) lives left 2
- t298 kill bot 7 (seat 3) → bot 1 (seat 1)
- t409 died bot 7 (seat 3) lives left 2
- t409 kill bot 4 (seat 0) → bot 7 (seat 3)
- t521 died bot 1 (seat 1) lives left 1
- t521 kill bot 4 (seat 0) → bot 1 (seat 1)
- t634 died bot 1 (seat 1) lives left 0
- t634 kill bot 10 (seat 2) → bot 1 (seat 1)
- t658 died bot 10 (seat 2) lives left 2
- t658 kill bot 7 (seat 3) → bot 10 (seat 2)
- t756 died bot 4 (seat 0) lives left 2
- t756 kill bot 7 (seat 3) → bot 4 (seat 0)
- t1072 died bot 10 (seat 2) lives left 1
- t1072 kill bot 7 (seat 3) → bot 10 (seat 2)
- later star pickups omitted (kept the first 8)
