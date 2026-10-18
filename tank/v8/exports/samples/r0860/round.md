# warm 860 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 1.720e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 4 5 6 11 / 0 10 7 9 / 2 8 1 3

PPO: 0:0.001 1:0.025 2:0.046 3:0.113 4:0.218 5:0.072 6:0.046 7:0.185 8:0.021 9:-0.010 10:0.032 11:0.001

Reward terms, mean per network seat: dense +83.46, taken_out -9.63, place +0.00, idle -0.83, star_denied -1.30, wasted -3.40, total +68.30, idle windows 1.7, shots 81.1, wasted 68.1, self hits 0.25.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 389931269  ended tick 1200

4/shield P2 34 (k2 s13 L1 d2) | 5/boost P3 30 (k2 s11 L1 d2) | 6/pierce P1 35 (k3 s12 L1 d2) | 11/cloak P4 21 (k1 s8 L1 d2)

m1 tally  kills=8 deaths=8 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 shield | shield | P2 | 34 | 2 | 13 | 1 | 2 | 0 | 97 | 80 | 0 | 3 | True | 1 | 98.21 |
| 1 | 5 net 5 boost | boost | P3 | 30 | 2 | 11 | 1 | 2 | 0 | 29 | 20 | 0 | 1 | True | 2 | 81.23 |
| 2 | 6 net 6 pierce | pierce | P1 | 35 | 3 | 12 | 1 | 2 | 0 | 97 | 83 | 0 | 1 | True | 4 | 100.63 |
| 3 | 11 net 11 cloak | cloak | P4 | 21 | 1 | 8 | 1 | 2 | 0 | 107 | 95 | 0 | 1 | True | 2 | 44.83 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | +104.00 | +6.00 | -3.00 | -6.24 | +3.00 | -0.50 | -1.55 | +0.50 | -4.00 | +98.21 |
| 1 | 5 | +88.00 | +6.00 | -4.00 | -7.12 | -3.00 | -1.00 | -1.65 | +5.00 | -1.00 | +81.23 |
| 2 | 6 | +96.00 | +9.00 | -4.00 | -7.12 | +9.00 | -2.00 | -1.60 | +5.50 | -4.15 | +100.63 |
| 3 | 11 | +64.00 | +3.00 | -4.00 | -7.12 | -9.00 | -1.00 | -1.80 | +5.50 | -4.75 | +44.83 |

Highlights:
- t108 star bot 4 (seat 0)
- t129 star bot 5 (seat 1)
- t144 star bot 11 (seat 3)
- t156 star bot 4 (seat 0)
- t204 star bot 4 (seat 0)
- t239 star bot 5 (seat 1)
- t260 star bot 6 (seat 2)
- t276 star bot 11 (seat 3)
- t364 died bot 11 (seat 3) lives left 2
- t364 kill bot 6 (seat 2) → bot 11 (seat 3)
- t406 died bot 5 (seat 1) lives left 2
- t406 kill bot 4 (seat 0) → bot 5 (seat 1)
- t639 died bot 6 (seat 2) lives left 2
- t639 kill bot 11 (seat 3) → bot 6 (seat 2)
- t659 died bot 5 (seat 1) lives left 1
- t659 kill bot 4 (seat 0) → bot 5 (seat 1)
- t768 died bot 4 (seat 0) lives left 2
- t768 kill bot 6 (seat 2) → bot 4 (seat 0)
- t871 died bot 11 (seat 3) lives left 1
- t871 kill bot 5 (seat 1) → bot 11 (seat 3)
- t1047 died bot 6 (seat 2) lives left 1
- t1047 kill bot 5 (seat 1) → bot 6 (seat 2)
- t1166 died bot 4 (seat 0) lives left 1
- t1166 kill bot 6 (seat 2) → bot 4 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 664698815  ended tick 1200

0/shield P2 29 (k3 s9 L1 d2) | 10/pierce P3 21 (k3 s6 L0 d3) | 7/cloak P4 11 (k1 s4 L0 d3) | 9/boost P1 40 (k2 s16 L1 d2)

m2 tally  kills=9 deaths=10 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 shield | shield | P2 | 29 | 3 | 9 | 1 | 2 | 0 | 108 | 93 | 0 | 2 | True | 3 | 71.43 |
| 1 | 10 net 10 pierce | pierce | P3 | 21 | 3 | 6 | 0 | 3 | 0 | 77 | 64 | 0 | 0 | False | 1 | 32.93 |
| 2 | 7 net 7 cloak | cloak | P4 | 11 | 1 | 4 | 0 | 3 | 0 | 50 | 41 | 0 | 0 | False | 1 | 0.04 |
| 3 | 9 net 9 boost | boost | P1 | 40 | 2 | 16 | 1 | 2 | 1 | 104 | 87 | 1 | 2 | True | 0 | 133.08 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | +72.00 | +9.00 | -3.50 | -7.12 | +3.00 | -1.50 | -1.30 | +5.50 | -4.65 | +71.43 |
| 1 | 10 | +48.00 | +9.00 | -4.50 | -11.52 | -3.00 | -0.50 | -1.35 | +0.00 | -3.20 | +32.93 |
| 2 | 7 | +32.00 | +3.00 | -4.50 | -18.06 | -9.00 | -0.50 | -0.85 | +0.00 | -2.05 | +0.04 |
| 3 | 9 | +128.00 | +6.00 | -3.50 | -7.12 | +9.00 | +0.00 | -0.95 | +6.00 | -4.35 | +133.08 |

Highlights:
- t106 star bot 10 (seat 1)
- t154 star bot 9 (seat 3)
- t160 star bot 7 (seat 2)
- t190 star bot 9 (seat 3)
- t221 star bot 7 (seat 2)
- t251 died bot 7 (seat 2) lives left 2
- t251 kill bot 10 (seat 1) → bot 7 (seat 2)
- t262 star bot 10 (seat 1)
- t269 star bot 0 (seat 0)
- t304 star bot 10 (seat 1)
- t391 died bot 7 (seat 2) lives left 1
- t391 kill bot 10 (seat 1) → bot 7 (seat 2)
- t434 died bot 9 (seat 3) lives left 2
- t434 kill bot 0 (seat 0) → bot 9 (seat 3)
- t526 died bot 10 (seat 1) lives left 2
- t526 kill bot 7 (seat 2) → bot 10 (seat 1)
- t638 died bot 9 (seat 3) lives left 1 (own_shell)
- t676 died bot 10 (seat 1) lives left 1
- t676 kill bot 0 (seat 0) → bot 10 (seat 1)
- t679 died bot 0 (seat 0) lives left 2
- t679 kill bot 9 (seat 3) → bot 0 (seat 0)
- t753 died bot 7 (seat 2) lives left 0
- t753 kill bot 9 (seat 3) → bot 7 (seat 2)
- t1071 died bot 0 (seat 0) lives left 1
- t1071 kill bot 10 (seat 1) → bot 0 (seat 0)
- t1080 died bot 10 (seat 1) lives left 0
- t1080 kill bot 0 (seat 0) → bot 10 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 3  seed 262162283  ended tick 1198

2/pierce P2 32 (k6 s7 L0 d3) | 8/shield P3 27 (k1 s12 L0 d3) | 1/boost P1 41 (k3 s15 L1 d2) | 3/cloak P4 8 (k0 s4 L0 d3)

m3 tally  kills=10 deaths=11 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 pierce | pierce | P2 | 32 | 6 | 7 | 0 | 3 | 0 | 100 | 82 | 0 | 0 | False | 2 | 56.69 |
| 1 | 8 net 8 shield | shield | P3 | 27 | 1 | 12 | 0 | 3 | 1 | 84 | 77 | 1 | 0 | False | 2 | 74.84 |
| 2 | 1 net 1 boost | boost | P1 | 41 | 3 | 15 | 1 | 2 | 0 | 96 | 75 | 1 | 1 | True | 1 | 126.48 |
| 3 | 3 net 3 cloak | cloak | P4 | 8 | 0 | 4 | 0 | 3 | 0 | 24 | 20 | 0 | 0 | False | 1 | -0.83 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | +56.00 | +18.00 | -4.50 | -9.16 | +3.00 | -1.00 | -1.55 | +0.00 | -4.10 | +56.69 |
| 1 | 8 | +96.00 | +3.00 | -4.50 | -10.76 | -3.00 | -1.00 | -1.05 | +0.00 | -3.85 | +74.84 |
| 2 | 1 | +120.00 | +9.00 | -4.00 | -7.12 | +9.00 | -0.50 | -1.15 | +5.00 | -3.75 | +126.48 |
| 3 | 3 | +32.00 | +0.00 | -4.50 | -17.08 | -9.00 | -0.50 | -0.75 | +0.00 | -1.00 | -0.83 |

Highlights:
- t143 star bot 8 (seat 1)
- t167 star bot 8 (seat 1)
- t174 star bot 3 (seat 3)
- t214 died bot 3 (seat 3) lives left 2
- t214 kill bot 2 (seat 0) → bot 3 (seat 3)
- t219 star bot 8 (seat 1)
- t225 star bot 1 (seat 2)
- t272 star bot 1 (seat 2)
- t313 star bot 8 (seat 1)
- t323 star bot 3 (seat 3)
- t443 died bot 2 (seat 0) lives left 2
- t443 kill bot 1 (seat 2) → bot 2 (seat 0)
- t496 died bot 8 (seat 1) lives left 2
- t496 kill bot 2 (seat 0) → bot 8 (seat 1)
- t500 died bot 1 (seat 2) lives left 2
- t500 kill bot 2 (seat 0) → bot 1 (seat 2)
- t551 died bot 3 (seat 3) lives left 1
- t551 kill bot 8 (seat 1) → bot 3 (seat 3)
- t713 died bot 1 (seat 2) lives left 1
- t713 kill bot 2 (seat 0) → bot 1 (seat 2)
- t802 died bot 3 (seat 3) lives left 0
- t802 kill bot 2 (seat 0) → bot 3 (seat 3)
- t863 died bot 8 (seat 1) lives left 1 (own_shell)
- t882 died bot 2 (seat 0) lives left 1
- t882 kill bot 1 (seat 2) → bot 2 (seat 0)
- t1118 died bot 8 (seat 1) lives left 0
- t1118 kill bot 2 (seat 0) → bot 8 (seat 1)
- t1198 died bot 2 (seat 0) lives left 0
- t1198 kill bot 1 (seat 2) → bot 2 (seat 0)
- later star pickups omitted (kept the first 8)
