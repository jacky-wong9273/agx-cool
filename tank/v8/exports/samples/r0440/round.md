# warm 440 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 8.800e-05. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 10 1 4 11 / 6 7 0 5 / 2 9 3 8

PPO: 0:-0.081 1:-0.041 2:0.206 3:0.061 4:0.035 5:0.016 6:0.040 7:0.062 8:0.017 9:0.074 10:0.102 11:0.007

Reward terms, mean per network seat: dense +46.17, taken_out -5.47, place +0.00, idle -1.96, star_denied -0.74, wasted -3.72, total +34.28, idle windows 3.9, shots 86.8, wasted 74.4, self hits 0.58.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 1025895408  ended tick 1200

10/pierce P2 14 (k2 s3 L1 d2) | 1/boost P1 21 (k3 s4 L2 d1) | 4/shield P4 8 (k0 s4 L0 d3) | 11/cloak P3 8 (k0 s1 L3 d0)

m1 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 10 net 10 pierce | pierce | P2 | 14 | 2 | 3 | 1 | 2 | 1 | 103 | 83 | 2 | 3 | True | 4 | 20.46 |
| 1 | 1 net 1 boost | boost | P1 | 21 | 3 | 4 | 2 | 1 | 0 | 91 | 76 | 0 | 3 | True | 3 | 45.24 |
| 2 | 4 net 4 shield | shield | P4 | 8 | 0 | 4 | 0 | 3 | 0 | 58 | 51 | 2 | 0 | False | 7 | 7.41 |
| 3 | 11 net 11 cloak | cloak | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 74 | 67 | 0 | 1 | True | 7 | 1.60 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 10 | +24.00 | +6.00 | -3.00 | -6.44 | +3.00 | -2.00 | -0.45 | +3.50 | -4.15 | +20.46 |
| 1 | 1 | +32.00 | +9.00 | -1.50 | -3.56 | +9.00 | -1.50 | -0.40 | +6.00 | -3.80 | +45.24 |
| 2 | 4 | +32.00 | +0.00 | -4.50 | -9.64 | -6.00 | -3.50 | -0.40 | +2.00 | -2.55 | +7.41 |
| 3 | 11 | +8.00 | +0.00 | -1.50 | +0.00 | -6.00 | -3.50 | -0.55 | +8.50 | -3.35 | +1.60 |

Highlights:
- t230 star bot 1 (seat 1)
- t315 star bot 1 (seat 1)
- t332 star bot 4 (seat 2)
- t495 died bot 4 (seat 2) lives left 2
- t495 kill bot 1 (seat 1) → bot 4 (seat 2)
- t514 star bot 10 (seat 0)
- t643 died bot 10 (seat 0) lives left 2
- t643 kill bot 1 (seat 1) → bot 10 (seat 0)
- t669 star bot 4 (seat 2)
- t722 star bot 4 (seat 2)
- t753 star bot 11 (seat 3)
- t755 star bot 4 (seat 2)
- t766 died bot 4 (seat 2) lives left 1
- t766 kill bot 10 (seat 0) → bot 4 (seat 2)
- t933 died bot 1 (seat 1) lives left 2
- t933 kill bot 10 (seat 0) → bot 1 (seat 1)
- t1156 died bot 10 (seat 0) lives left 1 (own_shell)
- t1174 died bot 4 (seat 2) lives left 0
- t1174 kill bot 1 (seat 1) → bot 4 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 754445727  ended tick 1200

6/pierce P2 27 (k1 s9 L3 d0) | 7/cloak P3 18 (k0 s7 L2 d1) | 0/shield P4 2 (k0 s0 L1 d2) | 5/boost P1 30 (k2 s9 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 pierce | pierce | P2 | 27 | 1 | 9 | 3 | 0 | 0 | 103 | 88 | 0 | 1 | True | 3 | 73.80 |
| 1 | 7 net 7 cloak | cloak | P3 | 18 | 0 | 7 | 2 | 1 | 0 | 78 | 67 | 1 | 3 | True | 3 | 46.19 |
| 2 | 0 net 0 shield | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 77 | 72 | 1 | 3 | True | 4 | -20.47 |
| 3 | 5 net 5 boost | boost | P1 | 30 | 2 | 9 | 3 | 0 | 0 | 100 | 87 | 0 | 1 | True | 3 | 81.35 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | +72.00 | +3.00 | -2.50 | +0.00 | +3.00 | -1.50 | -0.80 | +5.00 | -4.40 | +73.80 |
| 1 | 7 | +56.00 | +0.00 | -2.50 | -3.56 | -3.00 | -1.50 | -0.90 | +5.00 | -3.35 | +46.19 |
| 2 | 0 | +0.00 | +0.00 | -3.00 | -7.12 | -9.00 | -2.00 | -1.25 | +5.50 | -3.60 | -20.47 |
| 3 | 5 | +72.00 | +6.00 | -2.50 | +0.00 | +9.00 | -1.50 | -0.80 | +3.50 | -4.35 | +81.35 |

Highlights:
- t233 star bot 5 (seat 3)
- t260 star bot 5 (seat 3)
- t333 star bot 6 (seat 0)
- t359 star bot 6 (seat 0)
- t376 star bot 5 (seat 3)
- t421 star bot 7 (seat 1)
- t482 died bot 0 (seat 2) lives left 2
- t482 kill bot 5 (seat 3) → bot 0 (seat 2)
- t485 star bot 6 (seat 0)
- t494 star bot 5 (seat 3)
- t879 died bot 0 (seat 2) lives left 1
- t879 kill bot 5 (seat 3) → bot 0 (seat 2)
- t932 died bot 7 (seat 1) lives left 2
- t932 kill bot 6 (seat 0) → bot 7 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 3  seed 997813051  ended tick 1200

2/pierce P3 14 (k2 s4 L0 d3) | 9/boost P2 29 (k1 s12 L1 d2) | 3/cloak P1 29 (k5 s6 L1 d2) | 8/shield P4 9 (k1 s2 L1 d2)

m3 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 pierce | pierce | P3 | 14 | 2 | 4 | 0 | 3 | 0 | 76 | 66 | 0 | 0 | False | 3 | 10.44 |
| 1 | 9 net 9 boost | boost | P2 | 29 | 1 | 12 | 1 | 2 | 0 | 92 | 77 | 0 | 0 | False | 1 | 92.49 |
| 2 | 3 net 3 cloak | cloak | P1 | 29 | 5 | 6 | 1 | 2 | 0 | 88 | 71 | 1 | 3 | True | 4 | 55.93 |
| 3 | 8 net 8 shield | shield | P4 | 9 | 1 | 2 | 1 | 2 | 0 | 101 | 88 | 0 | 3 | True | 5 | -3.12 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | +32.00 | +6.00 | -4.50 | -15.56 | -3.00 | -1.50 | -0.70 | +1.00 | -3.30 | +10.44 |
| 1 | 9 | +96.00 | +3.00 | -3.00 | -5.56 | +6.00 | -0.50 | -0.60 | +1.00 | -3.85 | +92.49 |
| 2 | 3 | +48.00 | +15.00 | -3.00 | -7.12 | +6.00 | -2.00 | -0.90 | +3.50 | -3.55 | +55.93 |
| 3 | 8 | +16.00 | +3.00 | -3.00 | -7.12 | -9.00 | -2.50 | -1.10 | +5.00 | -4.40 | -3.12 |

Highlights:
- t149 star bot 9 (seat 1)
- t175 star bot 9 (seat 1)
- t208 star bot 9 (seat 1)
- t216 star bot 3 (seat 2)
- t235 star bot 9 (seat 1)
- t241 star bot 9 (seat 1)
- t271 star bot 3 (seat 2)
- t303 star bot 3 (seat 2)
- t466 died bot 8 (seat 3) lives left 2
- t466 kill bot 2 (seat 0) → bot 8 (seat 3)
- t559 died bot 2 (seat 0) lives left 2
- t559 kill bot 3 (seat 2) → bot 2 (seat 0)
- t701 died bot 2 (seat 0) lives left 1
- t701 kill bot 3 (seat 2) → bot 2 (seat 0)
- t830 died bot 8 (seat 3) lives left 1
- t830 kill bot 3 (seat 2) → bot 8 (seat 3)
- t831 died bot 3 (seat 2) lives left 2
- t831 kill bot 2 (seat 0) → bot 3 (seat 2)
- t841 died bot 9 (seat 1) lives left 2
- t841 kill bot 3 (seat 2) → bot 9 (seat 1)
- t878 died bot 2 (seat 0) lives left 0
- t878 kill bot 8 (seat 3) → bot 2 (seat 0)
- t941 died bot 3 (seat 2) lives left 1
- t941 kill bot 9 (seat 1) → bot 3 (seat 2)
- t1200 died bot 9 (seat 1) lives left 1
- t1200 kill bot 3 (seat 2) → bot 9 (seat 1)
- later star pickups omitted (kept the first 8)
