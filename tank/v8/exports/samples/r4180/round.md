# warm 4180 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 8.360e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 5 3 10 8 / 2 11 4 9 / 0 6 1 7

PPO: 0:0.085 1:0.153 2:-0.000 3:0.120 4:0.164 5:0.031 6:0.030 7:0.547 8:0.098 9:0.047 10:0.422 11:0.201

Reward terms, mean per network seat: dense +102.75, taken_out -11.97, place +0.00, idle -0.38, star_denied -1.54, wasted -3.14, total +85.73, idle windows 0.8, shots 74.3, wasted 62.8, self hits 0.67.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 507561542  ended tick 986

5/boost P2 32 (k2 s13 L0 d3) | 3/cloak P3 30 (k4 s8 L1 d2) | 10/pierce P4 9 (k1 s3 L0 d3) | 8/shield P1 34 (k2 s14 L0 d3)

m1 tally  kills=9 deaths=11 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 boost | boost | P2 | 32 | 2 | 13 | 0 | 3 | 0 | 68 | 57 | 1 | 0 | False | 1 | 87.20 |
| 1 | 3 net 3 cloak | cloak | P3 | 30 | 4 | 8 | 1 | 2 | 0 | 84 | 63 | 2 | 1 | True | 0 | 63.23 |
| 2 | 10 net 10 pierce | pierce | P4 | 9 | 1 | 3 | 0 | 3 | 2 | 40 | 30 | 2 | 0 | False | 0 | -11.56 |
| 3 | 8 net 8 shield | shield | P1 | 34 | 2 | 14 | 0 | 3 | 0 | 87 | 73 | 0 | 0 | False | 0 | 104.25 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +104.00 | +6.00 | -4.50 | -17.00 | +3.00 | -0.50 | -0.95 | +0.00 | -2.85 | +87.20 |
| 1 | 3 | +64.00 | +12.00 | -4.00 | -7.12 | -3.00 | +0.00 | -1.50 | +6.00 | -3.15 | +63.23 |
| 2 | 10 | +24.00 | +3.00 | -4.50 | -22.66 | -9.00 | +0.00 | -0.90 | +0.00 | -1.50 | -11.56 |
| 3 | 8 | +112.00 | +6.00 | -4.50 | -13.40 | +9.00 | +0.00 | -1.20 | +0.00 | -3.65 | +104.25 |

Highlights:
- t33 died bot 10 (seat 2) lives left 2
- t33 kill bot 3 (seat 1) → bot 10 (seat 2)
- t53 star bot 8 (seat 3)
- t63 star bot 8 (seat 3)
- t106 star bot 5 (seat 0)
- t150 star bot 10 (seat 2)
- t168 star bot 8 (seat 3)
- t202 star bot 5 (seat 0)
- t220 star bot 5 (seat 0)
- t223 died bot 3 (seat 1) lives left 2
- t223 kill bot 5 (seat 0) → bot 3 (seat 1)
- t258 star bot 5 (seat 0)
- t258 died bot 10 (seat 2) lives left 1 (own_shell)
- t264 died bot 8 (seat 3) lives left 2
- t264 kill bot 5 (seat 0) → bot 8 (seat 3)
- t370 died bot 5 (seat 0) lives left 2
- t370 kill bot 8 (seat 3) → bot 5 (seat 0)
- t515 died bot 3 (seat 1) lives left 1
- t515 kill bot 10 (seat 2) → bot 3 (seat 1)
- t523 died bot 10 (seat 2) lives left 0 (own_shell)
- t579 died bot 5 (seat 0) lives left 1
- t579 kill bot 8 (seat 3) → bot 5 (seat 0)
- t711 died bot 8 (seat 3) lives left 1
- t711 kill bot 3 (seat 1) → bot 8 (seat 3)
- t806 died bot 5 (seat 0) lives left 0
- t806 kill bot 3 (seat 1) → bot 5 (seat 0)
- t986 died bot 8 (seat 3) lives left 0
- t986 kill bot 3 (seat 1) → bot 8 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 1018902162  ended tick 1200

2/pierce P2 31 (k3 s11 L0 d3) | 11/cloak P4 18 (k0 s9 L0 d3) | 4/shield P3 26 (k2 s9 L1 d2) | 9/boost P1 63 (k3 s25 L2 d1)

m2 tally  kills=8 deaths=9 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 pierce | pierce | P2 | 31 | 3 | 11 | 0 | 3 | 1 | 81 | 71 | 2 | 0 | False | 1 | 75.08 |
| 1 | 11 net 11 cloak | cloak | P4 | 18 | 0 | 9 | 0 | 3 | 0 | 39 | 36 | 0 | 0 | False | 1 | 34.37 |
| 2 | 4 net 4 shield | shield | P3 | 26 | 2 | 9 | 1 | 2 | 0 | 97 | 82 | 1 | 2 | True | 1 | 63.03 |
| 3 | 9 net 9 boost | boost | P1 | 63 | 3 | 25 | 2 | 1 | 0 | 93 | 80 | 0 | 1 | True | 1 | 210.49 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | +88.00 | +9.00 | -5.00 | -14.02 | +3.00 | -0.50 | -1.85 | +0.00 | -3.55 | +75.08 |
| 1 | 11 | +72.00 | +0.00 | -4.50 | -20.58 | -9.00 | -0.50 | -1.25 | +0.00 | -1.80 | +34.37 |
| 2 | 4 | +72.00 | +6.00 | -3.50 | -7.12 | -3.00 | -0.50 | -2.25 | +5.50 | -4.10 | +63.03 |
| 3 | 9 | +200.00 | +9.00 | -3.00 | -3.56 | +9.00 | -0.50 | -1.45 | +5.00 | -4.00 | +210.49 |

Highlights:
- t86 star bot 9 (seat 3)
- t90 star bot 11 (seat 1)
- t92 star bot 4 (seat 2)
- t105 star bot 9 (seat 3)
- t109 star bot 11 (seat 1)
- t121 star bot 11 (seat 1)
- t156 star bot 2 (seat 0)
- t213 star bot 2 (seat 0)
- t298 died bot 11 (seat 1) lives left 2
- t298 kill bot 2 (seat 0) → bot 11 (seat 1)
- t379 died bot 11 (seat 1) lives left 1
- t379 kill bot 4 (seat 2) → bot 11 (seat 1)
- t462 died bot 4 (seat 2) lives left 2
- t462 kill bot 9 (seat 3) → bot 4 (seat 2)
- t493 died bot 2 (seat 0) lives left 2 (own_shell)
- t627 died bot 11 (seat 1) lives left 0
- t627 kill bot 2 (seat 0) → bot 11 (seat 1)
- t633 died bot 9 (seat 3) lives left 2
- t633 kill bot 2 (seat 0) → bot 9 (seat 3)
- t711 died bot 2 (seat 0) lives left 1
- t711 kill bot 4 (seat 2) → bot 2 (seat 0)
- t920 died bot 4 (seat 2) lives left 1
- t920 kill bot 9 (seat 3) → bot 4 (seat 2)
- t955 died bot 2 (seat 0) lives left 0
- t955 kill bot 9 (seat 3) → bot 2 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 441189754  ended tick 1200

0/shield P2 51 (k3 s19 L2 d1) | 6/pierce P3 18 (k2 s6 L0 d3) | 1/boost P1 55 (k3 s21 L2 d1) | 7/cloak P4 18 (k0 s9 L0 d3)

m3 tally  kills=8 deaths=8 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 51 | 3 | 19 | 2 | 1 | 0 | 104 | 87 | 0 | 2 | True | 1 | 158.29 |
| 1 | 6 net 6 pierce | pierce | P3 | 18 | 2 | 6 | 0 | 3 | 0 | 83 | 74 | 0 | 0 | False | 2 | 23.98 |
| 2 | 1 net 1 boost | boost | P1 | 55 | 3 | 21 | 2 | 1 | 0 | 93 | 79 | 0 | 2 | True | 0 | 180.29 |
| 3 | 7 net 7 cloak | cloak | P4 | 18 | 0 | 9 | 0 | 3 | 0 | 23 | 21 | 0 | 0 | False | 1 | 40.09 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +152.00 | +9.00 | -2.00 | -3.56 | +3.00 | -0.50 | -1.80 | +6.50 | -4.35 | +158.29 |
| 1 | 6 | +48.00 | +6.00 | -4.50 | -12.52 | -6.00 | -1.00 | -2.30 | +0.00 | -3.70 | +23.98 |
| 2 | 1 | +168.00 | +9.00 | -2.00 | -3.56 | +9.00 | +0.00 | -1.70 | +5.50 | -3.95 | +180.29 |
| 3 | 7 | +72.00 | +0.00 | -4.50 | -18.56 | -6.00 | -0.50 | -1.30 | +0.00 | -1.05 | +40.09 |

Highlights:
- t52 star bot 1 (seat 2)
- t72 star bot 1 (seat 2)
- t108 star bot 1 (seat 2)
- t136 star bot 7 (seat 3)
- t162 star bot 0 (seat 0)
- t178 star bot 7 (seat 3)
- t179 star bot 1 (seat 2)
- t199 star bot 7 (seat 3)
- t406 died bot 6 (seat 1) lives left 2
- t406 kill bot 1 (seat 2) → bot 6 (seat 1)
- t440 died bot 0 (seat 0) lives left 2
- t440 kill bot 1 (seat 2) → bot 0 (seat 0)
- t519 died bot 7 (seat 3) lives left 2
- t519 kill bot 1 (seat 2) → bot 7 (seat 3)
- t637 died bot 7 (seat 3) lives left 1
- t637 kill bot 6 (seat 1) → bot 7 (seat 3)
- t728 died bot 7 (seat 3) lives left 0
- t728 kill bot 6 (seat 1) → bot 7 (seat 3)
- t910 died bot 6 (seat 1) lives left 1
- t910 kill bot 0 (seat 0) → bot 6 (seat 1)
- t1030 died bot 6 (seat 1) lives left 0
- t1030 kill bot 0 (seat 0) → bot 6 (seat 1)
- t1038 died bot 1 (seat 2) lives left 2
- t1038 kill bot 0 (seat 0) → bot 1 (seat 2)
- later star pickups omitted (kept the first 8)
