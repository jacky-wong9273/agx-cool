# warm 2000 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 4.000e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 6 4 5 3 / 7 1 8 2 / 0 10 9 11

PPO: 0:0.077 1:0.046 2:0.179 3:0.103 4:-0.117 5:0.102 6:0.278 7:-0.019 8:-0.034 9:0.062 10:0.030 11:0.115

Reward terms, mean per network seat: dense +103.62, taken_out -8.96, place +0.00, idle -0.25, star_denied -1.74, wasted -3.30, total +89.37, idle windows 0.5, shots 80.8, wasted 66.1, self hits 0.17.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 715900120  ended tick 1200

6/pierce P4 10 (k0 s5 L0 d3) | 4/shield P1 42 (k4 s12 L3 d0) | 5/boost P2 29 (k3 s10 L0 d3) | 3/cloak P3 24 (k0 s11 L1 d2)

m1 tally  kills=7 deaths=8 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P4 | 10 | 0 | 5 | 0 | 3 | 0 | 39 | 31 | 0 | 0 | False | 0 | 4.94 |
| 1 | 4 net 4 shield | shield | P1 | 42 | 4 | 12 | 3 | 0 | 0 | 89 | 66 | 0 | 2 | True | 0 | 115.90 |
| 2 | 5 net 5 boost | boost | P2 | 29 | 3 | 10 | 0 | 3 | 0 | 65 | 47 | 0 | 0 | False | 0 | 65.50 |
| 3 | 3 net 3 cloak | cloak | P3 | 24 | 0 | 11 | 1 | 2 | 1 | 104 | 88 | 2 | 1 | True | 2 | 72.13 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +40.00 | +0.00 | -4.50 | -18.86 | -9.00 | +0.00 | -1.15 | +0.00 | -1.55 | +4.94 |
| 1 | 4 | +96.00 | +12.00 | -1.50 | +0.00 | +9.00 | +0.00 | -1.30 | +5.00 | -3.30 | +115.90 |
| 2 | 5 | +80.00 | +9.00 | -4.50 | -18.70 | +3.00 | +0.00 | -0.95 | +0.00 | -2.35 | +65.50 |
| 3 | 3 | +88.00 | +0.00 | -4.00 | -7.12 | -3.00 | -1.00 | -1.35 | +5.00 | -4.40 | +72.13 |

Highlights:
- t71 star bot 6 (seat 0)
- t81 star bot 6 (seat 0)
- t107 star bot 5 (seat 2)
- t120 star bot 4 (seat 1)
- t175 died bot 6 (seat 0) lives left 2
- t175 kill bot 4 (seat 1) → bot 6 (seat 0)
- t210 star bot 4 (seat 1)
- t221 star bot 5 (seat 2)
- t296 star bot 3 (seat 3)
- t305 star bot 3 (seat 3)
- t320 died bot 5 (seat 2) lives left 2
- t320 kill bot 4 (seat 1) → bot 5 (seat 2)
- t381 died bot 6 (seat 0) lives left 1
- t381 kill bot 5 (seat 2) → bot 6 (seat 0)
- t480 died bot 5 (seat 2) lives left 1
- t480 kill bot 4 (seat 1) → bot 5 (seat 2)
- t522 died bot 3 (seat 3) lives left 2
- t522 kill bot 5 (seat 2) → bot 3 (seat 3)
- t713 died bot 6 (seat 0) lives left 0
- t713 kill bot 5 (seat 2) → bot 6 (seat 0)
- t721 died bot 5 (seat 2) lives left 0
- t721 kill bot 4 (seat 1) → bot 5 (seat 2)
- t781 died bot 3 (seat 3) lives left 1 (own_shell)
- later star pickups omitted (kept the first 8)

## Match 2  seed 245937839  ended tick 1200

7/cloak P3 31 (k3 s10 L1 d2) | 1/boost P1 51 (k3 s20 L1 d2) | 8/shield P2 34 (k0 s16 L1 d2) | 2/pierce P4 27 (k3 s9 L0 d3)

m2 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P3 | 31 | 3 | 10 | 1 | 2 | 0 | 71 | 50 | 0 | 0 | False | 1 | 71.67 |
| 1 | 1 net 1 boost | boost | P1 | 51 | 3 | 20 | 1 | 2 | 0 | 99 | 81 | 0 | 2 | True | 0 | 167.08 |
| 2 | 8 net 8 shield | shield | P2 | 34 | 0 | 16 | 1 | 2 | 0 | 103 | 94 | 0 | 3 | True | 1 | 119.73 |
| 3 | 2 net 2 pierce | pierce | P4 | 27 | 3 | 9 | 0 | 3 | 0 | 92 | 76 | 0 | 0 | False | 1 | 50.99 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +80.00 | +9.00 | -3.00 | -6.08 | -3.00 | -0.50 | -2.25 | +0.00 | -2.50 | +71.67 |
| 1 | 1 | +160.00 | +9.00 | -3.50 | -7.12 | +9.00 | +0.00 | -1.75 | +5.50 | -4.05 | +167.08 |
| 2 | 8 | +128.00 | +0.00 | -3.00 | -7.12 | +3.00 | -0.50 | -1.95 | +6.00 | -4.70 | +119.73 |
| 3 | 2 | +72.00 | +9.00 | -4.50 | -9.96 | -9.00 | -0.50 | -2.25 | +0.00 | -3.80 | +50.99 |

Highlights:
- t62 star bot 1 (seat 1)
- t72 star bot 1 (seat 1)
- t97 star bot 8 (seat 2)
- t109 star bot 1 (seat 1)
- t120 star bot 8 (seat 2)
- t147 star bot 7 (seat 0)
- t151 star bot 1 (seat 1)
- t157 star bot 8 (seat 2)
- t354 died bot 8 (seat 2) lives left 2
- t354 kill bot 7 (seat 0) → bot 8 (seat 2)
- t390 died bot 7 (seat 0) lives left 2
- t390 kill bot 2 (seat 3) → bot 7 (seat 0)
- t482 died bot 2 (seat 3) lives left 2
- t482 kill bot 1 (seat 1) → bot 2 (seat 3)
- t550 died bot 1 (seat 1) lives left 2
- t550 kill bot 2 (seat 3) → bot 1 (seat 1)
- t769 died bot 1 (seat 1) lives left 1
- t769 kill bot 2 (seat 3) → bot 1 (seat 1)
- t879 died bot 2 (seat 3) lives left 1
- t879 kill bot 1 (seat 1) → bot 2 (seat 3)
- t937 died bot 8 (seat 2) lives left 1
- t937 kill bot 7 (seat 0) → bot 8 (seat 2)
- t1158 died bot 2 (seat 3) lives left 0
- t1158 kill bot 7 (seat 0) → bot 2 (seat 3)
- t1174 died bot 7 (seat 0) lives left 1
- t1174 kill bot 1 (seat 1) → bot 7 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 439909131  ended tick 1200

0/shield P2 40 (k2 s16 L1 d2) | 10/pierce P3 25 (k1 s10 L1 d2) | 9/boost P1 52 (k2 s22 L1 d2) | 11/cloak P4 24 (k4 s6 L0 d3)

m3 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 40 | 2 | 16 | 1 | 2 | 0 | 45 | 38 | 0 | 1 | True | 1 | 127.08 |
| 1 | 10 net 10 pierce | pierce | P3 | 25 | 1 | 10 | 1 | 2 | 0 | 74 | 63 | 0 | 2 | True | 0 | 69.03 |
| 2 | 9 net 9 boost | boost | P1 | 52 | 2 | 22 | 1 | 2 | 0 | 104 | 89 | 0 | 1 | True | 0 | 178.83 |
| 3 | 11 net 11 cloak | cloak | P4 | 24 | 4 | 6 | 0 | 3 | 0 | 85 | 70 | 0 | 0 | False | 0 | 29.57 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +128.00 | +6.00 | -4.00 | -7.12 | +3.00 | -0.50 | -1.90 | +5.50 | -1.90 | +127.08 |
| 1 | 10 | +80.00 | +3.00 | -4.00 | -7.12 | -3.00 | +0.00 | -2.20 | +5.50 | -3.15 | +69.03 |
| 2 | 9 | +176.00 | +6.00 | -4.00 | -7.12 | +9.00 | +0.00 | -1.60 | +5.00 | -4.45 | +178.83 |
| 3 | 11 | +48.00 | +12.00 | -4.50 | -11.18 | -9.00 | +0.00 | -2.25 | +0.00 | -3.50 | +29.57 |

Highlights:
- t65 star bot 9 (seat 2)
- t78 star bot 11 (seat 3)
- t86 star bot 9 (seat 2)
- t88 star bot 11 (seat 3)
- t103 star bot 0 (seat 0)
- t113 star bot 10 (seat 1)
- t120 star bot 11 (seat 3)
- t155 star bot 0 (seat 0)
- t173 died bot 9 (seat 2) lives left 2
- t173 kill bot 10 (seat 1) → bot 9 (seat 2)
- t555 died bot 11 (seat 3) lives left 2
- t555 kill bot 9 (seat 2) → bot 11 (seat 3)
- t640 died bot 0 (seat 0) lives left 2
- t640 kill bot 11 (seat 3) → bot 0 (seat 0)
- t752 died bot 11 (seat 3) lives left 1
- t752 kill bot 0 (seat 0) → bot 11 (seat 3)
- t877 died bot 9 (seat 2) lives left 1
- t877 kill bot 11 (seat 3) → bot 9 (seat 2)
- t941 died bot 10 (seat 1) lives left 2
- t941 kill bot 11 (seat 3) → bot 10 (seat 1)
- t959 died bot 0 (seat 0) lives left 1
- t959 kill bot 9 (seat 2) → bot 0 (seat 0)
- t1083 died bot 10 (seat 1) lives left 1
- t1083 kill bot 11 (seat 3) → bot 10 (seat 1)
- t1097 died bot 11 (seat 3) lives left 0
- t1097 kill bot 0 (seat 0) → bot 11 (seat 3)
- later star pickups omitted (kept the first 8)
