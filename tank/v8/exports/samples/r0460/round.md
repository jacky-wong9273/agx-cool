# warm 460 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 9.200e-05. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 5 3 4 6 / 10 7 0 1 / 9 8 2 11

PPO: 0:0.085 1:0.147 2:-0.041 3:0.042 4:0.057 5:-0.017 6:-0.051 7:0.143 8:0.091 9:0.213 10:0.142 11:0.093

Reward terms, mean per network seat: dense +58.71, taken_out -6.37, place +0.00, idle -1.54, star_denied -0.98, wasted -3.70, total +46.11, idle windows 3.1, shots 89.7, wasted 74.1, self hits 1.08.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 438440225  ended tick 1200

5/boost P1 29 (k3 s9 L1 d2) | 3/cloak P4 9 (k1 s1 L2 d1) | 4/shield P2 16 (k0 s6 L2 d1) | 6/pierce P3 11 (k1 s3 L1 d2)

m1 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 boost | boost | P1 | 29 | 3 | 9 | 1 | 2 | 0 | 109 | 89 | 1 | 2 | True | 0 | 79.43 |
| 1 | 3 net 3 cloak | cloak | P4 | 9 | 1 | 1 | 2 | 1 | 0 | 91 | 75 | 0 | 3 | True | 7 | -6.71 |
| 2 | 4 net 4 shield | shield | P2 | 16 | 0 | 6 | 2 | 1 | 0 | 61 | 53 | 1 | 2 | True | 3 | 45.14 |
| 3 | 6 net 6 pierce | pierce | P3 | 11 | 1 | 3 | 1 | 2 | 1 | 108 | 88 | 3 | 2 | True | 4 | 10.18 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +72.00 | +9.00 | -4.00 | -7.12 | +9.00 | +0.00 | -0.50 | +5.50 | -4.45 | +79.43 |
| 1 | 3 | +8.00 | +3.00 | -2.50 | -3.56 | -9.00 | -3.50 | -0.90 | +5.50 | -3.75 | -6.71 |
| 2 | 4 | +48.00 | +0.00 | -3.00 | -3.56 | +3.00 | -1.50 | -0.65 | +5.50 | -2.65 | +45.14 |
| 3 | 6 | +24.00 | +3.00 | -4.00 | -7.12 | -3.00 | -2.00 | -0.80 | +4.50 | -4.40 | +10.18 |

Highlights:
- t177 star bot 5 (seat 0)
- t289 star bot 5 (seat 0)
- t322 star bot 6 (seat 3)
- t389 star bot 5 (seat 0)
- t417 star bot 6 (seat 3)
- t451 star bot 5 (seat 0)
- t480 star bot 4 (seat 2)
- t511 died bot 6 (seat 3) lives left 2
- t511 kill bot 5 (seat 0) → bot 6 (seat 3)
- t581 died bot 5 (seat 0) lives left 2
- t581 kill bot 6 (seat 3) → bot 5 (seat 0)
- t636 star bot 4 (seat 2)
- t729 died bot 3 (seat 1) lives left 2
- t729 kill bot 5 (seat 0) → bot 3 (seat 1)
- t794 died bot 6 (seat 3) lives left 1 (own_shell)
- t897 died bot 5 (seat 0) lives left 1
- t897 kill bot 3 (seat 1) → bot 5 (seat 0)
- t1065 died bot 4 (seat 2) lives left 2
- t1065 kill bot 5 (seat 0) → bot 4 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 671716064  ended tick 1200

10/pierce P4 13 (k1 s4 L1 d2) | 7/cloak P3 19 (k1 s8 L0 d3) | 0/shield P2 25 (k1 s10 L1 d2) | 1/boost P1 35 (k5 s8 L2 d1)

m2 tally  kills=8 deaths=8 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P4 | 13 | 1 | 4 | 1 | 2 | 0 | 101 | 85 | 1 | 3 | True | 9 | 7.83 |
| 1 | 7 net 7 cloak | cloak | P3 | 19 | 1 | 8 | 0 | 3 | 0 | 81 | 70 | 0 | 0 | False | 1 | 42.28 |
| 2 | 0 net 0 shield | shield | P2 | 25 | 1 | 10 | 1 | 2 | 0 | 42 | 36 | 0 | 1 | True | 2 | 77.08 |
| 3 | 1 net 1 boost | boost | P1 | 35 | 5 | 8 | 2 | 1 | 0 | 102 | 83 | 1 | 3 | True | 1 | 80.69 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +32.00 | +3.00 | -3.00 | -7.12 | -9.00 | -4.50 | -1.30 | +2.00 | -4.25 | +7.83 |
| 1 | 7 | +64.00 | +3.00 | -4.50 | -12.32 | -3.00 | -0.50 | -0.90 | +0.00 | -3.50 | +42.28 |
| 2 | 0 | +80.00 | +3.00 | -4.00 | -7.12 | +3.00 | -1.00 | -1.00 | +6.00 | -1.80 | +77.08 |
| 3 | 1 | +64.00 | +15.00 | -2.00 | -3.56 | +9.00 | -0.50 | -1.10 | +4.00 | -4.15 | +80.69 |

Highlights:
- t161 star bot 7 (seat 1)
- t171 star bot 1 (seat 3)
- t196 star bot 7 (seat 1)
- t223 star bot 7 (seat 1)
- t227 star bot 0 (seat 2)
- t254 star bot 0 (seat 2)
- t284 star bot 0 (seat 2)
- t308 star bot 7 (seat 1)
- t400 died bot 0 (seat 2) lives left 2
- t400 kill bot 1 (seat 3) → bot 0 (seat 2)
- t572 died bot 7 (seat 1) lives left 2
- t572 kill bot 1 (seat 3) → bot 7 (seat 1)
- t637 died bot 10 (seat 0) lives left 2
- t637 kill bot 1 (seat 3) → bot 10 (seat 0)
- t699 died bot 0 (seat 2) lives left 1
- t699 kill bot 1 (seat 3) → bot 0 (seat 2)
- t780 died bot 7 (seat 1) lives left 1
- t780 kill bot 1 (seat 3) → bot 7 (seat 1)
- t1030 died bot 1 (seat 3) lives left 2
- t1030 kill bot 7 (seat 1) → bot 1 (seat 3)
- t1040 died bot 7 (seat 1) lives left 0
- t1040 kill bot 10 (seat 0) → bot 7 (seat 1)
- t1107 died bot 10 (seat 0) lives left 1
- t1107 kill bot 0 (seat 2) → bot 10 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 604873324  ended tick 1200

9/boost P4 10 (k0 s4 L1 d2) | 8/shield P1 28 (k2 s9 L2 d1) | 2/pierce P3 23 (k1 s9 L1 d2) | 11/cloak P2 26 (k2 s9 L1 d2)

m3 tally  kills=5 deaths=7 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 net 9 boost | boost | P4 | 10 | 0 | 4 | 1 | 2 | 0 | 92 | 78 | 1 | 3 | True | 3 | 9.63 |
| 1 | 8 net 8 shield | shield | P1 | 28 | 2 | 9 | 2 | 1 | 0 | 100 | 79 | 1 | 3 | True | 1 | 80.39 |
| 2 | 2 net 2 pierce | pierce | P3 | 23 | 1 | 9 | 1 | 2 | 0 | 103 | 82 | 2 | 2 | True | 4 | 58.18 |
| 3 | 11 net 11 cloak | cloak | P2 | 26 | 2 | 9 | 1 | 2 | 2 | 86 | 71 | 2 | 3 | True | 2 | 69.23 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +32.00 | +0.00 | -4.00 | -7.12 | -9.00 | -1.50 | -1.35 | +4.50 | -3.90 | +9.63 |
| 1 | 8 | +72.00 | +6.00 | -3.00 | -3.56 | +9.00 | -0.50 | -1.10 | +5.50 | -3.95 | +80.39 |
| 2 | 2 | +72.00 | +3.00 | -5.00 | -7.12 | -3.00 | -2.00 | -1.10 | +5.50 | -4.10 | +58.18 |
| 3 | 11 | +72.00 | +6.00 | -4.00 | -7.12 | +3.00 | -1.00 | -1.10 | +5.00 | -3.55 | +69.23 |

Highlights:
- t121 star bot 8 (seat 1)
- t176 star bot 9 (seat 0)
- t207 star bot 2 (seat 2)
- t213 star bot 11 (seat 3)
- t245 star bot 2 (seat 2)
- t254 star bot 11 (seat 3)
- t259 died bot 9 (seat 0) lives left 2
- t259 kill bot 11 (seat 3) → bot 9 (seat 0)
- t303 star bot 11 (seat 3)
- t323 star bot 8 (seat 1)
- t561 died bot 2 (seat 2) lives left 2
- t561 kill bot 8 (seat 1) → bot 2 (seat 2)
- t598 died bot 11 (seat 3) lives left 2 (own_shell)
- t851 died bot 2 (seat 2) lives left 1
- t851 kill bot 8 (seat 1) → bot 2 (seat 2)
- t914 died bot 9 (seat 0) lives left 1
- t914 kill bot 11 (seat 3) → bot 9 (seat 0)
- t975 died bot 8 (seat 1) lives left 2
- t975 kill bot 2 (seat 2) → bot 8 (seat 1)
- t1038 died bot 11 (seat 3) lives left 1 (own_shell)
- later star pickups omitted (kept the first 8)
