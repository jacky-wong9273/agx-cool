# warm 4260 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 8.520e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 9 10 0 7 / 11 8 6 5 / 2 1 4 3

PPO: 0:0.048 1:0.102 2:0.185 3:0.606 4:0.034 5:0.146 6:-0.010 7:-0.012 8:0.112 9:0.141 10:0.085 11:0.075

Reward terms, mean per network seat: dense +100.17, taken_out -9.42, place +0.00, idle -0.50, star_denied -1.64, wasted -3.49, total +85.12, idle windows 1.0, shots 84.3, wasted 69.8, self hits 0.42.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 877252729  ended tick 1200

9/boost P1 52 (k2 s22 L1 d2) | 10/pierce P2 37 (k3 s13 L1 d2) | 0/shield P3 29 (k1 s13 L0 d3) | 7/cloak P4 21 (k1 s6 L3 d0)

m1 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 9 net 9 boost | boost | P1 | 52 | 2 | 22 | 1 | 2 | 0 | 85 | 68 | 0 | 3 | True | 0 | 180.38 |
| 1 | 10 net 10 pierce | pierce | P2 | 37 | 3 | 13 | 1 | 2 | 0 | 77 | 68 | 0 | 3 | True | 1 | 106.43 |
| 2 | 0 net 0 shield | shield | P3 | 29 | 1 | 13 | 0 | 3 | 0 | 97 | 85 | 0 | 0 | False | 1 | 82.53 |
| 3 | 7 net 7 cloak | cloak | P4 | 21 | 1 | 6 | 3 | 0 | 0 | 77 | 61 | 0 | 3 | True | 8 | 38.05 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 9 | +176.00 | +6.00 | -3.00 | -7.12 | +9.00 | +0.00 | -1.60 | +4.50 | -3.40 | +180.38 |
| 1 | 10 | +104.00 | +9.00 | -3.00 | -7.12 | +3.00 | -0.50 | -2.05 | +6.50 | -3.40 | +106.43 |
| 2 | 0 | +104.00 | +3.00 | -4.50 | -11.42 | -3.00 | -0.50 | -1.80 | +1.00 | -4.25 | +82.53 |
| 3 | 7 | +48.00 | +3.00 | -0.50 | +0.00 | -9.00 | -4.00 | -2.40 | +6.00 | -3.05 | +38.05 |

Highlights:
- t122 star bot 0 (seat 2)
- t152 star bot 10 (seat 1)
- t173 star bot 0 (seat 2)
- t217 star bot 9 (seat 0)
- t231 star bot 0 (seat 2)
- t239 star bot 10 (seat 1)
- t265 star bot 9 (seat 0)
- t280 died bot 0 (seat 2) lives left 2
- t280 kill bot 10 (seat 1) → bot 0 (seat 2)
- t303 star bot 10 (seat 1)
- t634 died bot 10 (seat 1) lives left 2
- t634 kill bot 7 (seat 3) → bot 10 (seat 1)
- t732 died bot 9 (seat 0) lives left 2
- t732 kill bot 10 (seat 1) → bot 9 (seat 0)
- t829 died bot 0 (seat 2) lives left 1
- t829 kill bot 9 (seat 0) → bot 0 (seat 2)
- t911 died bot 10 (seat 1) lives left 1
- t911 kill bot 0 (seat 2) → bot 10 (seat 1)
- t1085 died bot 0 (seat 2) lives left 0
- t1085 kill bot 9 (seat 0) → bot 0 (seat 2)
- t1104 died bot 9 (seat 0) lives left 1
- t1104 kill bot 10 (seat 1) → bot 9 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 706626228  ended tick 1200

11/cloak P4 18 (k2 s6 L0 d3) | 8/shield P2 38 (k2 s14 L2 d1) | 6/pierce P3 22 (k0 s11 L0 d3) | 5/boost P1 58 (k4 s22 L1 d2)

m2 tally  kills=8 deaths=9 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 11 net 11 cloak | cloak | P4 | 18 | 2 | 6 | 0 | 3 | 0 | 87 | 70 | 0 | 0 | False | 0 | 20.83 |
| 1 | 8 net 8 shield | shield | P2 | 38 | 2 | 14 | 2 | 1 | 0 | 106 | 88 | 0 | 3 | True | 0 | 113.59 |
| 2 | 6 net 6 pierce | pierce | P3 | 22 | 0 | 11 | 0 | 3 | 0 | 90 | 80 | 0 | 0 | False | 1 | 60.46 |
| 3 | 5 net 5 boost | boost | P1 | 58 | 4 | 22 | 1 | 2 | 1 | 101 | 82 | 2 | 3 | True | 0 | 180.55 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 11 | +48.00 | +6.00 | -5.50 | -13.02 | -9.00 | +0.00 | -2.15 | +0.00 | -3.50 | +20.83 |
| 1 | 8 | +112.00 | +6.00 | -3.50 | -3.56 | +3.00 | +0.00 | -1.95 | +6.00 | -4.40 | +113.59 |
| 2 | 6 | +88.00 | +0.00 | -4.50 | -13.74 | -3.00 | -0.50 | -1.80 | +0.00 | -4.00 | +60.46 |
| 3 | 5 | +176.00 | +12.00 | -5.50 | -6.30 | +9.00 | +0.00 | -1.55 | +1.00 | -4.10 | +180.55 |

Highlights:
- t73 star bot 5 (seat 3)
- t74 star bot 8 (seat 1)
- t79 star bot 11 (seat 0)
- t79 star bot 6 (seat 2)
- t94 star bot 8 (seat 1)
- t106 star bot 11 (seat 0)
- t113 star bot 8 (seat 1)
- t160 star bot 5 (seat 3)
- t172 died bot 6 (seat 2) lives left 2
- t172 kill bot 8 (seat 1) → bot 6 (seat 2)
- t299 died bot 11 (seat 0) lives left 2
- t299 kill bot 8 (seat 1) → bot 11 (seat 0)
- t427 died bot 5 (seat 3) lives left 2
- t427 kill bot 11 (seat 0) → bot 5 (seat 3)
- t508 died bot 6 (seat 2) lives left 1
- t508 kill bot 5 (seat 3) → bot 6 (seat 2)
- t862 died bot 8 (seat 1) lives left 2
- t862 kill bot 11 (seat 0) → bot 8 (seat 1)
- t911 died bot 11 (seat 0) lives left 1
- t911 kill bot 5 (seat 3) → bot 11 (seat 0)
- t969 died bot 6 (seat 2) lives left 0
- t969 kill bot 5 (seat 3) → bot 6 (seat 2)
- t1005 died bot 11 (seat 0) lives left 0
- t1005 kill bot 5 (seat 3) → bot 11 (seat 0)
- t1163 died bot 5 (seat 3) lives left 1 (own_shell)
- later star pickups omitted (kept the first 8)

## Match 3  seed 108573709  ended tick 1200

2/pierce P3 29 (k3 s9 L1 d2) | 1/boost P1 32 (k4 s10 L0 d3) | 4/shield P2 31 (k1 s13 L1 d2) | 3/cloak P4 8 (k0 s4 L0 d3)

m3 tally  kills=8 deaths=10 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 pierce | pierce | P3 | 29 | 3 | 9 | 1 | 2 | 1 | 97 | 77 | 1 | 3 | True | 0 | 67.18 |
| 1 | 1 net 1 boost | boost | P1 | 32 | 4 | 10 | 0 | 3 | 1 | 71 | 50 | 1 | 0 | False | 0 | 77.04 |
| 2 | 4 net 4 shield | shield | P2 | 31 | 1 | 13 | 1 | 2 | 0 | 70 | 62 | 1 | 1 | True | 1 | 100.13 |
| 3 | 3 net 3 cloak | cloak | P4 | 8 | 0 | 4 | 0 | 3 | 0 | 54 | 47 | 0 | 0 | False | 0 | -5.74 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | +72.00 | +9.00 | -3.50 | -7.12 | -3.00 | +0.00 | -1.35 | +5.00 | -3.85 | +67.18 |
| 1 | 1 | +80.00 | +12.00 | -4.50 | -15.96 | +9.00 | +0.00 | -1.00 | +0.00 | -2.50 | +77.04 |
| 2 | 4 | +104.00 | +3.00 | -4.00 | -7.12 | +3.00 | -0.50 | -1.15 | +6.00 | -3.10 | +100.13 |
| 3 | 3 | +32.00 | +0.00 | -5.00 | -20.54 | -9.00 | +0.00 | -0.85 | +0.00 | -2.35 | -5.74 |

Highlights:
- t54 star bot 3 (seat 3)
- t121 star bot 3 (seat 3)
- t123 star bot 1 (seat 1)
- t133 star bot 2 (seat 0)
- t142 died bot 3 (seat 3) lives left 2
- t142 kill bot 2 (seat 0) → bot 3 (seat 3)
- t170 star bot 2 (seat 0)
- t172 star bot 1 (seat 1)
- t220 died bot 2 (seat 0) lives left 2
- t220 kill bot 1 (seat 1) → bot 2 (seat 0)
- t236 star bot 1 (seat 1)
- t284 died bot 1 (seat 1) lives left 2
- t284 kill bot 2 (seat 0) → bot 1 (seat 1)
- t298 star bot 4 (seat 2)
- t434 died bot 4 (seat 2) lives left 2
- t434 kill bot 1 (seat 1) → bot 4 (seat 2)
- t458 died bot 3 (seat 3) lives left 1
- t458 kill bot 1 (seat 1) → bot 3 (seat 3)
- t554 died bot 4 (seat 2) lives left 1
- t554 kill bot 2 (seat 0) → bot 4 (seat 2)
- t629 died bot 3 (seat 3) lives left 0
- t629 kill bot 1 (seat 1) → bot 3 (seat 3)
- t728 died bot 1 (seat 1) lives left 1
- t728 kill bot 4 (seat 2) → bot 1 (seat 1)
- t858 died bot 1 (seat 1) lives left 0 (own_shell)
- t992 died bot 2 (seat 0) lives left 1 (own_shell)
- later star pickups omitted (kept the first 8)
