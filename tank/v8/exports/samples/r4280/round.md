# warm 4280 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 8.560e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 1 3 10 4 / 0 6 9 7 / 2 11 5 8

PPO: 0:0.053 1:0.184 2:-0.010 3:0.078 4:0.115 5:0.136 6:0.121 7:0.087 8:0.116 9:0.127 10:-0.022 11:0.096

Reward terms, mean per network seat: dense +129.00, taken_out -6.36, place +0.00, idle -0.88, star_denied -2.24, wasted -3.47, total +116.06, idle windows 1.8, shots 85.4, wasted 69.3, self hits 0.33.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 220569435  ended tick 1200

1/boost P1 49 (k1 s22 L1 d2) | 3/cloak P2 46 (k2 s19 L1 d2) | 10/pierce P3 26 (k2 s9 L1 d2) | 4/shield P4 23 (k1 s9 L1 d2)

m1 tally  kills=6 deaths=8 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 boost | boost | P1 | 49 | 1 | 22 | 1 | 2 | 1 | 77 | 58 | 1 | 2 | True | 1 | 177.89 |
| 1 | 3 net 3 cloak | cloak | P2 | 46 | 2 | 19 | 1 | 2 | 1 | 96 | 72 | 1 | 3 | True | 0 | 147.98 |
| 2 | 10 net 10 pierce | pierce | P3 | 26 | 2 | 9 | 1 | 2 | 0 | 53 | 45 | 0 | 2 | True | 8 | 58.13 |
| 3 | 4 net 4 shield | shield | P4 | 23 | 1 | 9 | 1 | 2 | 0 | 34 | 27 | 0 | 1 | True | 3 | 55.03 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | +176.00 | +3.00 | -3.50 | -6.86 | +9.00 | -0.50 | -1.85 | +5.50 | -2.90 | +177.89 |
| 1 | 3 | +152.00 | +6.00 | -3.00 | -6.42 | +3.00 | +0.00 | -2.00 | +2.00 | -3.60 | +147.98 |
| 2 | 10 | +72.00 | +6.00 | -3.50 | -7.12 | -3.00 | -4.00 | -2.50 | +2.50 | -2.25 | +58.13 |
| 3 | 4 | +72.00 | +3.00 | -4.00 | -7.12 | -9.00 | -1.50 | -2.50 | +5.50 | -1.35 | +55.03 |

Highlights:
- t116 star bot 1 (seat 0)
- t123 star bot 3 (seat 1)
- t124 star bot 10 (seat 2)
- t128 star bot 1 (seat 0)
- t159 star bot 10 (seat 2)
- t168 star bot 1 (seat 0)
- t173 star bot 4 (seat 3)
- t178 star bot 10 (seat 2)
- t201 died bot 10 (seat 2) lives left 2
- t201 kill bot 3 (seat 1) → bot 10 (seat 2)
- t291 died bot 1 (seat 0) lives left 2
- t291 kill bot 10 (seat 2) → bot 1 (seat 0)
- t321 died bot 4 (seat 3) lives left 2
- t321 kill bot 3 (seat 1) → bot 4 (seat 3)
- t576 died bot 10 (seat 2) lives left 1
- t576 kill bot 4 (seat 3) → bot 10 (seat 2)
- t719 died bot 3 (seat 1) lives left 2 (own_shell)
- t922 died bot 4 (seat 3) lives left 1
- t922 kill bot 1 (seat 0) → bot 4 (seat 3)
- t1135 died bot 1 (seat 0) lives left 1 (own_shell)
- t1157 died bot 3 (seat 1) lives left 1
- t1157 kill bot 10 (seat 2) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 5622209  ended tick 1200

0/shield P2 43 (k3 s15 L2 d1) | 6/pierce P1 49 (k1 s22 L1 d2) | 9/boost P4 29 (k1 s12 L1 d2) | 7/cloak P3 38 (k0 s16 L3 d0)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 43 | 3 | 15 | 2 | 1 | 0 | 103 | 92 | 0 | 2 | True | 1 | 123.34 |
| 1 | 6 net 6 pierce | pierce | P1 | 49 | 1 | 22 | 1 | 2 | 0 | 104 | 93 | 0 | 3 | True | 1 | 174.58 |
| 2 | 9 net 9 boost | boost | P4 | 29 | 1 | 12 | 1 | 2 | 0 | 88 | 75 | 0 | 3 | True | 2 | 75.48 |
| 3 | 7 net 7 cloak | cloak | P3 | 38 | 0 | 16 | 3 | 0 | 0 | 71 | 49 | 0 | 2 | True | 1 | 124.60 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +120.00 | +9.00 | -3.50 | -3.56 | +3.00 | -0.50 | -2.50 | +6.00 | -4.60 | +123.34 |
| 1 | 6 | +176.00 | +3.00 | -5.00 | -7.12 | +9.00 | -0.50 | -2.15 | +6.00 | -4.65 | +174.58 |
| 2 | 9 | +96.00 | +3.00 | -4.00 | -7.12 | -9.00 | -1.00 | -2.65 | +4.00 | -3.75 | +75.48 |
| 3 | 7 | +128.00 | +0.00 | -1.50 | +0.00 | -3.00 | -0.50 | -2.45 | +6.50 | -2.45 | +124.60 |

Highlights:
- t71 star bot 0 (seat 0)
- t73 star bot 6 (seat 1)
- t96 star bot 6 (seat 1)
- t104 star bot 6 (seat 1)
- t126 star bot 0 (seat 0)
- t130 star bot 6 (seat 1)
- t133 star bot 7 (seat 3)
- t156 star bot 0 (seat 0)
- t280 died bot 6 (seat 1) lives left 2
- t280 kill bot 0 (seat 0) → bot 6 (seat 1)
- t500 died bot 9 (seat 2) lives left 2
- t500 kill bot 0 (seat 0) → bot 9 (seat 2)
- t722 died bot 9 (seat 2) lives left 1
- t722 kill bot 6 (seat 1) → bot 9 (seat 2)
- t812 died bot 6 (seat 1) lives left 1
- t812 kill bot 0 (seat 0) → bot 6 (seat 1)
- t939 died bot 0 (seat 0) lives left 2
- t939 kill bot 9 (seat 2) → bot 0 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 584973370  ended tick 1200

2/pierce P4 22 (k2 s8 L0 d3) | 11/cloak P2 47 (k3 s16 L3 d0) | 5/boost P1 60 (k2 s26 L1 d2) | 8/shield P3 26 (k0 s12 L1 d2)

m3 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 pierce | pierce | P4 | 22 | 2 | 8 | 0 | 3 | 0 | 89 | 69 | 1 | 0 | False | 1 | 34.09 |
| 1 | 11 net 11 cloak | cloak | P2 | 47 | 3 | 16 | 3 | 0 | 0 | 89 | 73 | 0 | 1 | True | 2 | 135.05 |
| 2 | 5 net 5 boost | boost | P1 | 60 | 2 | 26 | 1 | 2 | 0 | 111 | 81 | 0 | 2 | True | 0 | 208.53 |
| 3 | 8 net 8 shield | shield | P3 | 26 | 0 | 12 | 1 | 2 | 0 | 110 | 98 | 1 | 2 | True | 1 | 77.98 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | +64.00 | +6.00 | -4.50 | -16.76 | -9.00 | -0.50 | -1.70 | +0.00 | -3.45 | +34.09 |
| 1 | 11 | +128.00 | +9.00 | -3.00 | +0.00 | +3.00 | -1.00 | -2.30 | +5.00 | -3.65 | +135.05 |
| 2 | 5 | +208.00 | +6.00 | -5.50 | -7.12 | +9.00 | +0.00 | -1.80 | +4.00 | -4.05 | +208.53 |
| 3 | 8 | +96.00 | +0.00 | -5.00 | -7.12 | -3.00 | -0.50 | -2.50 | +5.00 | -4.90 | +77.98 |

Highlights:
- t72 star bot 5 (seat 2)
- t98 star bot 8 (seat 3)
- t100 star bot 5 (seat 2)
- t108 star bot 5 (seat 2)
- t112 star bot 8 (seat 3)
- t125 star bot 11 (seat 1)
- t132 star bot 5 (seat 2)
- t159 star bot 2 (seat 0)
- t214 died bot 8 (seat 3) lives left 2
- t214 kill bot 2 (seat 0) → bot 8 (seat 3)
- t277 died bot 2 (seat 0) lives left 2
- t277 kill bot 5 (seat 2) → bot 2 (seat 0)
- t439 died bot 5 (seat 2) lives left 2
- t439 kill bot 2 (seat 0) → bot 5 (seat 2)
- t457 died bot 8 (seat 3) lives left 1
- t457 kill bot 11 (seat 1) → bot 8 (seat 3)
- t544 died bot 2 (seat 0) lives left 1
- t544 kill bot 11 (seat 1) → bot 2 (seat 0)
- t818 died bot 2 (seat 0) lives left 0
- t818 kill bot 5 (seat 2) → bot 2 (seat 0)
- t827 died bot 5 (seat 2) lives left 1
- t827 kill bot 11 (seat 1) → bot 5 (seat 2)
- later star pickups omitted (kept the first 8)
