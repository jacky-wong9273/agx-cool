# Round 60 / 100

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.164e-04. entropy 0.0046. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 10 7 8 5 / 9 0 11 6 / 2 1 3 4

PPO: 0:-0.055 1:0.052 2:0.008 3:0.326 4:0.150 5:0.182 6:-0.047 7:-0.075 8:0.056 9:0.049 10:0.083 11:-0.071

Reward terms, mean per network seat: dense +66.87, taken_out -9.60, place +0.00, idle -0.38, star_denied -1.57, wasted -3.54, total +51.79, idle windows 0.8, shots 84.6, wasted 70.8, self hits 0.33.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 1062500846  ended tick 1162

10/pierce P3 15 (k1 s6 L0 d3) | 7/cloak P4 12 (k2 s3 L0 d3) | 8/shield P2 38 (k2 s16 L0 d3) | 5/boost P1 52 (k4 s18 L2 d1)

m1 tally  kills=9 deaths=10 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P3 | 15 | 1 | 6 | 0 | 3 | 1 | 70 | 66 | 1 | 0 | False | 1 | 10.84 |
| 1 | 7 net 7 cloak | cloak | P4 | 12 | 2 | 3 | 0 | 3 | 0 | 79 | 59 | 0 | 0 | False | 0 | -6.31 |
| 2 | 8 net 8 shield | shield | P2 | 38 | 2 | 16 | 0 | 3 | 0 | 88 | 77 | 0 | 0 | False | 0 | 90.29 |
| 3 | 5 net 5 boost | boost | P1 | 52 | 4 | 18 | 2 | 1 | 0 | 99 | 81 | 1 | 1 | True | 1 | 127.46 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +37.38 | +3.00 | -4.50 | -18.52 | -3.00 | -0.50 | -1.25 | +1.53 | -3.30 | +10.84 |
| 1 | 7 | +18.69 | +6.00 | -4.50 | -14.20 | -9.00 | +0.00 | -1.88 | +1.53 | -2.95 | -6.31 |
| 2 | 8 | +99.68 | +6.00 | -4.50 | -9.88 | +3.00 | +0.00 | -1.69 | +1.53 | -3.85 | +90.29 |
| 3 | 5 | +112.14 | +12.00 | -2.50 | -3.56 | +9.00 | -0.50 | -1.56 | +6.49 | -4.05 | +127.46 |

Highlights:
- t55 star bot 7 (seat 1)
- t64 star bot 7 (seat 1)
- t76 star bot 8 (seat 2)
- t106 star bot 5 (seat 3)
- t108 star bot 10 (seat 0)
- t123 died bot 10 (seat 0) lives left 2 (own_shell)
- t175 star bot 5 (seat 3)
- t193 died bot 7 (seat 1) lives left 2
- t193 kill bot 8 (seat 2) → bot 7 (seat 1)
- t199 star bot 8 (seat 2)
- t209 star bot 8 (seat 2)
- t291 died bot 8 (seat 2) lives left 2
- t291 kill bot 5 (seat 3) → bot 8 (seat 2)
- t420 died bot 7 (seat 1) lives left 1
- t420 kill bot 5 (seat 3) → bot 7 (seat 1)
- t437 died bot 10 (seat 0) lives left 1
- t437 kill bot 8 (seat 2) → bot 10 (seat 0)
- t601 died bot 8 (seat 2) lives left 1
- t601 kill bot 10 (seat 0) → bot 8 (seat 2)
- t625 died bot 5 (seat 3) lives left 2
- t625 kill bot 7 (seat 1) → bot 5 (seat 3)
- t730 died bot 10 (seat 0) lives left 0
- t730 kill bot 7 (seat 1) → bot 10 (seat 0)
- t946 died bot 7 (seat 1) lives left 0
- t946 kill bot 5 (seat 3) → bot 7 (seat 1)
- t1162 died bot 8 (seat 2) lives left 0
- t1162 kill bot 5 (seat 3) → bot 8 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 148221690  ended tick 1200

9/boost P1 39 (k3 s14 L1 d2) | 0/shield P2 26 (k0 s13 L0 d3) | 11/cloak P4 13 (k1 s4 L1 d2) | 6/pierce P3 23 (k3 s5 L2 d1)

m2 tally  kills=7 deaths=8 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 net 9 boost | boost | P1 | 39 | 3 | 14 | 1 | 2 | 0 | 90 | 80 | 0 | 3 | True | 0 | 93.31 |
| 1 | 0 net 0 shield | shield | P2 | 26 | 0 | 13 | 0 | 3 | 1 | 86 | 68 | 0 | 0 | False | 0 | 63.71 |
| 2 | 11 net 11 cloak | cloak | P4 | 13 | 1 | 4 | 1 | 2 | 0 | 100 | 93 | 0 | 3 | True | 3 | 1.25 |
| 3 | 6 net 6 pierce | pierce | P3 | 23 | 3 | 5 | 2 | 1 | 0 | 116 | 98 | 0 | 3 | True | 0 | 28.84 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +87.22 | +9.00 | -4.00 | -7.12 | +9.00 | +0.00 | -1.38 | +4.58 | -4.00 | +93.31 |
| 1 | 0 | +80.99 | +0.00 | -6.00 | -9.44 | +3.00 | +0.00 | -1.44 | -0.00 | -3.40 | +63.71 |
| 2 | 11 | +24.92 | +3.00 | -3.50 | -6.40 | -9.00 | -1.50 | -2.00 | +0.38 | -4.65 | +1.25 |
| 3 | 6 | +31.15 | +9.00 | -2.50 | -3.56 | -3.00 | +0.00 | -1.94 | +4.58 | -4.90 | +28.84 |

Highlights:
- t53 star bot 0 (seat 1)
- t136 star bot 0 (seat 1)
- t158 star bot 11 (seat 2)
- t173 star bot 0 (seat 1)
- t229 star bot 0 (seat 1)
- t239 died bot 11 (seat 2) lives left 2
- t239 kill bot 9 (seat 0) → bot 11 (seat 2)
- t245 star bot 6 (seat 3)
- t256 star bot 6 (seat 3)
- t276 died bot 9 (seat 0) lives left 2
- t276 kill bot 6 (seat 3) → bot 9 (seat 0)
- t279 star bot 0 (seat 1)
- t317 died bot 6 (seat 3) lives left 2
- t317 kill bot 11 (seat 2) → bot 6 (seat 3)
- t347 died bot 0 (seat 1) lives left 2
- t347 kill bot 9 (seat 0) → bot 0 (seat 1)
- t484 died bot 0 (seat 1) lives left 1 (own_bomb)
- t1051 died bot 9 (seat 0) lives left 1
- t1051 kill bot 6 (seat 3) → bot 9 (seat 0)
- t1158 died bot 11 (seat 2) lives left 1
- t1158 kill bot 6 (seat 3) → bot 11 (seat 2)
- t1184 died bot 0 (seat 1) lives left 0
- t1184 kill bot 9 (seat 0) → bot 0 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 3  seed 711758362  ended tick 1200

2/pierce P3 21 (k1 s9 L0 d3) | 1/boost P1 51 (k5 s15 L3 d0) | 3/cloak P4 11 (k1 s4 L0 d3) | 4/shield P2 32 (k0 s14 L2 d1)

m3 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 pierce | pierce | P3 | 21 | 1 | 9 | 0 | 3 | 0 | 42 | 30 | 1 | 0 | False | 1 | 32.75 |
| 1 | 1 net 1 boost | boost | P1 | 51 | 5 | 15 | 3 | 0 | 0 | 103 | 79 | 0 | 1 | True | 1 | 111.49 |
| 2 | 3 net 3 cloak | cloak | P4 | 11 | 1 | 4 | 0 | 3 | 0 | 39 | 34 | 0 | 0 | False | 1 | -12.71 |
| 3 | 4 net 4 shield | shield | P2 | 32 | 0 | 14 | 2 | 1 | 0 | 103 | 84 | 1 | 3 | True | 1 | 80.53 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | +56.07 | +3.00 | -5.00 | -14.76 | -3.00 | -0.50 | -1.56 | -0.00 | -1.50 | +32.75 |
| 1 | 1 | +93.45 | +15.00 | -2.50 | +0.00 | +9.00 | -0.50 | -1.69 | +2.67 | -3.95 | +111.49 |
| 2 | 3 | +24.92 | +3.00 | -4.50 | -24.18 | -9.00 | -0.50 | -0.75 | -0.00 | -1.70 | -12.71 |
| 3 | 4 | +87.22 | +0.00 | -3.50 | -3.56 | +3.00 | -0.50 | -1.75 | +3.82 | -4.20 | +80.53 |

Highlights:
- t85 star bot 3 (seat 2)
- t110 star bot 1 (seat 1)
- t116 star bot 1 (seat 1)
- t152 star bot 2 (seat 0)
- t167 died bot 3 (seat 2) lives left 2
- t167 kill bot 1 (seat 1) → bot 3 (seat 2)
- t189 star bot 2 (seat 0)
- t207 star bot 1 (seat 1)
- t210 star bot 2 (seat 0)
- t226 died bot 4 (seat 3) lives left 2
- t226 kill bot 1 (seat 1) → bot 4 (seat 3)
- t246 star bot 3 (seat 2)
- t273 died bot 3 (seat 2) lives left 1
- t273 kill bot 1 (seat 1) → bot 3 (seat 2)
- t429 died bot 2 (seat 0) lives left 2
- t429 kill bot 3 (seat 2) → bot 2 (seat 0)
- t447 died bot 3 (seat 2) lives left 0
- t447 kill bot 2 (seat 0) → bot 3 (seat 2)
- t687 died bot 2 (seat 0) lives left 1
- t687 kill bot 1 (seat 1) → bot 2 (seat 0)
- t918 died bot 2 (seat 0) lives left 0
- t918 kill bot 1 (seat 1) → bot 2 (seat 0)
- later star pickups omitted (kept the first 8)
