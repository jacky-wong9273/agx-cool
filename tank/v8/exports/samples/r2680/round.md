# warm 2680 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 5.360e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 2 7 8 1 / 0 6 11 5 / 3 10 4 9

PPO: 0:0.205 1:0.133 2:0.485 3:0.100 4:0.028 5:0.069 6:0.020 7:-0.164 8:0.358 9:-0.035 10:0.058 11:0.204

Reward terms, mean per network seat: dense +97.50, taken_out -9.76, place +0.00, idle -0.88, star_denied -1.60, wasted -3.42, total +81.85, idle windows 1.8, shots 81.1, wasted 68.4, self hits 0.33.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 22239709  ended tick 1046

2/pierce P4 21 (k3 s6 L0 d3) | 7/cloak P2 24 (k2 s8 L1 d2) | 8/shield P3 24 (k2 s9 L0 d3) | 1/boost P1 39 (k3 s15 L0 d3)

m1 tally  kills=10 deaths=11 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 pierce | pierce | P4 | 21 | 3 | 6 | 0 | 3 | 0 | 65 | 54 | 0 | 0 | False | 1 | 20.81 |
| 1 | 7 net 7 cloak | cloak | P2 | 24 | 2 | 8 | 1 | 2 | 0 | 82 | 66 | 1 | 1 | True | 0 | 60.08 |
| 2 | 8 net 8 shield | shield | P3 | 24 | 2 | 9 | 0 | 3 | 1 | 69 | 54 | 1 | 0 | False | 0 | 51.10 |
| 3 | 1 net 1 boost | boost | P1 | 39 | 3 | 15 | 0 | 3 | 0 | 94 | 76 | 0 | 0 | False | 1 | 115.85 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | +48.00 | +9.00 | -4.50 | -18.24 | -9.00 | -0.50 | -1.25 | +0.00 | -2.70 | +20.81 |
| 1 | 7 | +64.00 | +6.00 | -4.00 | -7.12 | +0.00 | +0.00 | -1.50 | +6.00 | -3.30 | +60.08 |
| 2 | 8 | +72.00 | +6.00 | -4.50 | -18.60 | +0.00 | +0.00 | -1.10 | +0.00 | -2.70 | +51.10 |
| 3 | 1 | +120.00 | +9.00 | -4.50 | -12.20 | +9.00 | -0.50 | -1.15 | +0.00 | -3.80 | +115.85 |

Highlights:
- t55 star bot 8 (seat 2)
- t81 star bot 8 (seat 2)
- t101 star bot 2 (seat 0)
- t122 star bot 7 (seat 1)
- t152 star bot 8 (seat 2)
- t184 star bot 1 (seat 3)
- t187 star bot 7 (seat 1)
- t207 star bot 8 (seat 2)
- t233 died bot 8 (seat 2) lives left 2
- t233 kill bot 2 (seat 0) → bot 8 (seat 2)
- t333 died bot 7 (seat 1) lives left 2
- t333 kill bot 2 (seat 0) → bot 7 (seat 1)
- t387 died bot 2 (seat 0) lives left 2
- t387 kill bot 1 (seat 3) → bot 2 (seat 0)
- t430 died bot 8 (seat 2) lives left 1 (own_shell)
- t483 died bot 1 (seat 3) lives left 2
- t483 kill bot 7 (seat 1) → bot 1 (seat 3)
- t557 died bot 1 (seat 3) lives left 1
- t557 kill bot 2 (seat 0) → bot 1 (seat 3)
- t574 died bot 7 (seat 1) lives left 1
- t574 kill bot 8 (seat 2) → bot 7 (seat 1)
- t603 died bot 2 (seat 0) lives left 1
- t603 kill bot 8 (seat 2) → bot 2 (seat 0)
- t726 died bot 8 (seat 2) lives left 0
- t726 kill bot 1 (seat 3) → bot 8 (seat 2)
- t744 died bot 2 (seat 0) lives left 0
- t744 kill bot 1 (seat 3) → bot 2 (seat 0)
- t1046 died bot 1 (seat 3) lives left 0
- t1046 kill bot 7 (seat 1) → bot 1 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 1026924671  ended tick 1200

0/shield P1 50 (k2 s20 L2 d1) | 6/pierce P3 33 (k3 s11 L1 d2) | 11/cloak P4 26 (k2 s10 L0 d3) | 5/boost P2 34 (k2 s14 L0 d3)

m2 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P1 | 50 | 2 | 20 | 2 | 1 | 0 | 95 | 77 | 1 | 1 | True | 0 | 169.34 |
| 1 | 6 net 6 pierce | pierce | P3 | 33 | 3 | 11 | 1 | 2 | 0 | 79 | 70 | 0 | 2 | True | 1 | 83.18 |
| 2 | 11 net 11 cloak | cloak | P4 | 26 | 2 | 10 | 0 | 3 | 0 | 90 | 80 | 1 | 0 | False | 2 | 53.61 |
| 3 | 5 net 5 boost | boost | P2 | 34 | 2 | 14 | 0 | 3 | 0 | 59 | 51 | 0 | 0 | False | 1 | 98.40 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +160.00 | +6.00 | -2.50 | -3.56 | +9.00 | +0.00 | -1.75 | +6.00 | -3.85 | +169.34 |
| 1 | 6 | +88.00 | +9.00 | -3.50 | -7.12 | -3.00 | -0.50 | -2.20 | +6.00 | -3.50 | +83.18 |
| 2 | 11 | +80.00 | +6.00 | -4.50 | -11.84 | -9.00 | -1.00 | -2.05 | +0.00 | -4.00 | +53.61 |
| 3 | 5 | +112.00 | +6.00 | -4.50 | -13.50 | +3.00 | -0.50 | -1.55 | +0.00 | -2.55 | +98.40 |

Highlights:
- t57 star bot 0 (seat 0)
- t81 star bot 0 (seat 0)
- t108 star bot 6 (seat 1)
- t118 star bot 6 (seat 1)
- t148 star bot 0 (seat 0)
- t158 star bot 0 (seat 0)
- t175 star bot 0 (seat 0)
- t210 star bot 5 (seat 3)
- t212 died bot 6 (seat 1) lives left 2
- t212 kill bot 5 (seat 3) → bot 6 (seat 1)
- t383 died bot 5 (seat 3) lives left 2
- t383 kill bot 11 (seat 2) → bot 5 (seat 3)
- t478 died bot 0 (seat 0) lives left 2
- t478 kill bot 6 (seat 1) → bot 0 (seat 0)
- t513 died bot 11 (seat 2) lives left 2
- t513 kill bot 5 (seat 3) → bot 11 (seat 2)
- t689 died bot 5 (seat 3) lives left 1
- t689 kill bot 0 (seat 0) → bot 5 (seat 3)
- t748 died bot 11 (seat 2) lives left 1
- t748 kill bot 6 (seat 1) → bot 11 (seat 2)
- t867 died bot 6 (seat 1) lives left 1
- t867 kill bot 0 (seat 0) → bot 6 (seat 1)
- t981 died bot 5 (seat 3) lives left 0
- t981 kill bot 11 (seat 2) → bot 5 (seat 3)
- t1064 died bot 11 (seat 2) lives left 0
- t1064 kill bot 6 (seat 1) → bot 11 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 3  seed 966692137  ended tick 1200

3/cloak P2 34 (k2 s13 L1 d2) | 10/pierce P3 33 (k3 s10 L2 d1) | 4/shield P4 13 (k1 s4 L1 d2) | 9/boost P1 39 (k1 s17 L1 d2)

m3 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 cloak | cloak | P2 | 34 | 2 | 13 | 1 | 2 | 0 | 88 | 70 | 0 | 3 | True | 5 | 101.33 |
| 1 | 10 net 10 pierce | pierce | P3 | 33 | 3 | 10 | 2 | 1 | 0 | 98 | 86 | 0 | 3 | True | 3 | 76.94 |
| 2 | 4 net 4 shield | shield | P4 | 13 | 1 | 4 | 1 | 2 | 0 | 51 | 42 | 0 | 1 | True | 7 | 14.28 |
| 3 | 9 net 9 boost | boost | P1 | 39 | 1 | 17 | 1 | 2 | 0 | 103 | 95 | 0 | 3 | True | 0 | 137.28 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 3 | +104.00 | +6.00 | -3.50 | -7.12 | +3.00 | -2.50 | -1.55 | +6.50 | -3.50 | +101.33 |
| 1 | 10 | +80.00 | +9.00 | -2.00 | -3.56 | -3.00 | -1.50 | -1.70 | +4.00 | -4.30 | +76.94 |
| 2 | 4 | +32.00 | +3.00 | -4.00 | -7.12 | -9.00 | -3.50 | -2.00 | +7.00 | -2.10 | +14.28 |
| 3 | 9 | +136.00 | +3.00 | -3.00 | -7.12 | +9.00 | +0.00 | -1.35 | +5.50 | -4.75 | +137.28 |

Highlights:
- t89 star bot 9 (seat 3)
- t115 star bot 9 (seat 3)
- t130 star bot 9 (seat 3)
- t142 star bot 9 (seat 3)
- t167 star bot 10 (seat 1)
- t196 star bot 10 (seat 1)
- t213 star bot 10 (seat 1)
- t214 star bot 9 (seat 3)
- t299 died bot 3 (seat 0) lives left 2
- t299 kill bot 10 (seat 1) → bot 3 (seat 0)
- t583 died bot 4 (seat 2) lives left 2
- t583 kill bot 10 (seat 1) → bot 4 (seat 2)
- t633 died bot 9 (seat 3) lives left 2
- t633 kill bot 3 (seat 0) → bot 9 (seat 3)
- t838 died bot 3 (seat 0) lives left 1
- t838 kill bot 9 (seat 3) → bot 3 (seat 0)
- t929 died bot 10 (seat 1) lives left 2
- t929 kill bot 3 (seat 0) → bot 10 (seat 1)
- t934 died bot 9 (seat 3) lives left 1
- t934 kill bot 4 (seat 2) → bot 9 (seat 3)
- t1055 died bot 4 (seat 2) lives left 1
- t1055 kill bot 10 (seat 1) → bot 4 (seat 2)
- later star pickups omitted (kept the first 8)
