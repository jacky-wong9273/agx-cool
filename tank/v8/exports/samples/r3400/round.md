# warm 3400 / 5000

Seed 20261015. Map platform. Ticks 1200. Reward rank. Hidden 128. lr 6.800e-04. entropy 0.0100. Engine platform. Shells platform. Fire guard on. Wasted shot 0.05. Breadcrumb star (full 0.1). Place key points.

Partition: 7 4 10 9 / 5 0 6 3 / 2 8 1 11

PPO: 0:0.042 1:0.027 2:0.016 3:0.964 4:0.173 5:0.150 6:0.070 7:0.052 8:0.073 9:-0.111 10:0.011 11:0.002

Reward terms, mean per network seat: dense +89.79, taken_out -11.64, place +0.00, idle -0.21, star_denied -1.39, wasted -2.98, total +73.58, idle windows 0.4, shots 71.9, wasted 59.5, self hits 0.42.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.
P is the official standings. The place bonus ranks on points alone, seats tied on points sharing.

## Match 1  seed 76666201  ended tick 953

7/cloak P3 23 (k1 s10 L0 d3) | 4/shield P2 28 (k2 s11 L0 d3) | 10/pierce P4 19 (k1 s8 L0 d3) | 9/boost P1 39 (k5 s10 L2 d1)

m1 tally  kills=9 deaths=10 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 cloak | cloak | P3 | 23 | 1 | 10 | 0 | 3 | 0 | 76 | 62 | 0 | 0 | False | 0 | 56.89 |
| 1 | 4 net 4 shield | shield | P2 | 28 | 2 | 11 | 0 | 3 | 0 | 49 | 41 | 0 | 0 | False | 0 | 72.75 |
| 2 | 10 net 10 pierce | pierce | P4 | 19 | 1 | 8 | 0 | 3 | 1 | 72 | 59 | 1 | 0 | False | 0 | 32.24 |
| 3 | 9 net 9 boost | boost | P1 | 39 | 5 | 10 | 2 | 1 | 0 | 83 | 64 | 0 | 1 | True | 1 | 97.29 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 7 | +80.00 | +3.00 | -4.50 | -14.06 | -3.00 | +0.00 | -1.45 | +0.00 | -3.10 | +56.89 |
| 1 | 4 | +88.00 | +6.00 | -4.50 | -16.40 | +3.00 | +0.00 | -1.30 | +0.00 | -2.05 | +72.75 |
| 2 | 10 | +64.00 | +3.00 | -4.50 | -16.86 | -9.00 | +0.00 | -1.45 | +0.00 | -2.95 | +32.24 |
| 3 | 9 | +80.00 | +15.00 | -2.50 | -3.56 | +9.00 | -0.50 | -1.45 | +4.50 | -3.20 | +97.29 |

Highlights:
- t53 star bot 4 (seat 1)
- t72 star bot 10 (seat 2)
- t89 star bot 4 (seat 1)
- t96 star bot 7 (seat 0)
- t103 star bot 4 (seat 1)
- t111 star bot 10 (seat 2)
- t131 star bot 10 (seat 2)
- t143 star bot 7 (seat 0)
- t188 died bot 4 (seat 1) lives left 2
- t188 kill bot 9 (seat 3) → bot 4 (seat 1)
- t241 died bot 10 (seat 2) lives left 2 (own_shell)
- t385 died bot 7 (seat 0) lives left 2
- t385 kill bot 9 (seat 3) → bot 7 (seat 0)
- t448 died bot 10 (seat 2) lives left 1
- t448 kill bot 4 (seat 1) → bot 10 (seat 2)
- t477 died bot 4 (seat 1) lives left 1
- t477 kill bot 9 (seat 3) → bot 4 (seat 1)
- t595 died bot 9 (seat 3) lives left 2
- t595 kill bot 7 (seat 0) → bot 9 (seat 3)
- t645 died bot 7 (seat 0) lives left 1
- t645 kill bot 10 (seat 2) → bot 7 (seat 0)
- t813 died bot 10 (seat 2) lives left 0
- t813 kill bot 4 (seat 1) → bot 10 (seat 2)
- t836 died bot 4 (seat 1) lives left 0
- t836 kill bot 9 (seat 3) → bot 4 (seat 1)
- t953 died bot 7 (seat 0) lives left 0
- t953 kill bot 9 (seat 3) → bot 7 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 762589312  ended tick 1080

5/boost P2 50 (k2 s22 L0 d3) | 0/shield P1 56 (k6 s16 L3 d0) | 6/pierce P4 3 (k1 s0 L0 d3) | 3/cloak P3 12 (k0 s6 L0 d3)

m2 tally  kills=9 deaths=9 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 boost | boost | P2 | 50 | 2 | 22 | 0 | 3 | 0 | 77 | 69 | 0 | 0 | False | 0 | 164.43 |
| 1 | 0 net 0 shield | shield | P1 | 56 | 6 | 16 | 3 | 0 | 0 | 111 | 93 | 0 | 1 | True | 0 | 152.95 |
| 2 | 6 net 6 pierce | pierce | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 63 | 55 | 1 | 0 | False | 3 | -34.00 |
| 3 | 3 net 3 cloak | cloak | P3 | 12 | 0 | 6 | 0 | 3 | 0 | 38 | 35 | 0 | 0 | False | 0 | 14.13 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 5 | +176.00 | +6.00 | -4.50 | -11.52 | +3.00 | +0.00 | -1.10 | +0.00 | -3.45 | +164.43 |
| 1 | 0 | +128.00 | +18.00 | -1.00 | +0.00 | +9.00 | +0.00 | -1.40 | +5.00 | -4.65 | +152.95 |
| 2 | 6 | +0.00 | +3.00 | -4.50 | -17.60 | -9.00 | -1.50 | -1.65 | +0.00 | -2.75 | -34.00 |
| 3 | 3 | +48.00 | +0.00 | -4.50 | -23.92 | -3.00 | +0.00 | -0.70 | +0.00 | -1.75 | +14.13 |

Highlights:
- t60 star bot 3 (seat 3)
- t61 star bot 0 (seat 1)
- t62 star bot 5 (seat 0)
- t84 star bot 3 (seat 3)
- t103 star bot 3 (seat 3)
- t119 star bot 5 (seat 0)
- t124 star bot 3 (seat 3)
- t135 died bot 3 (seat 3) lives left 2
- t135 kill bot 6 (seat 2) → bot 3 (seat 3)
- t171 star bot 5 (seat 0)
- t362 died bot 3 (seat 3) lives left 1
- t362 kill bot 5 (seat 0) → bot 3 (seat 3)
- t389 died bot 5 (seat 0) lives left 2
- t389 kill bot 0 (seat 1) → bot 5 (seat 0)
- t460 died bot 3 (seat 3) lives left 0
- t460 kill bot 0 (seat 1) → bot 3 (seat 3)
- t523 died bot 6 (seat 2) lives left 2
- t523 kill bot 0 (seat 1) → bot 6 (seat 2)
- t675 died bot 6 (seat 2) lives left 1
- t675 kill bot 5 (seat 0) → bot 6 (seat 2)
- t722 died bot 5 (seat 0) lives left 1
- t722 kill bot 0 (seat 1) → bot 5 (seat 0)
- t776 died bot 6 (seat 2) lives left 0
- t776 kill bot 0 (seat 1) → bot 6 (seat 2)
- t1080 died bot 5 (seat 0) lives left 0
- t1080 kill bot 0 (seat 1) → bot 5 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 3  seed 966274036  ended tick 1200

2/pierce P3 13 (k1 s5 L0 d3) | 8/shield P1 60 (k4 s22 L2 d1) | 1/boost P2 43 (k3 s16 L1 d2) | 11/cloak P4 4 (k0 s2 L0 d3)

m3 tally  kills=8 deaths=9 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | Shots | Wasted | Self hits | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 pierce | pierce | P3 | 13 | 1 | 5 | 0 | 3 | 0 | 72 | 61 | 0 | 0 | False | 0 | 16.17 |
| 1 | 8 net 8 shield | shield | P1 | 60 | 4 | 22 | 2 | 1 | 1 | 104 | 82 | 1 | 1 | True | 0 | 191.69 |
| 2 | 1 net 1 boost | boost | P2 | 43 | 3 | 16 | 1 | 2 | 0 | 88 | 68 | 2 | 2 | True | 0 | 130.03 |
| 3 | 11 net 11 cloak | cloak | P4 | 4 | 0 | 2 | 0 | 3 | 0 | 30 | 25 | 0 | 0 | False | 1 | -11.63 |

| Seat | Bot | stars | kills | hp_lost | taken_out | place | idle | denied | center | wasted | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2 | +40.00 | +3.00 | -4.50 | -14.78 | -3.00 | +0.00 | -1.50 | +0.00 | -3.05 | +16.17 |
| 1 | 8 | +176.00 | +12.00 | -2.50 | -3.56 | +9.00 | +0.00 | -1.15 | +6.00 | -4.10 | +191.69 |
| 2 | 1 | +128.00 | +9.00 | -3.50 | -7.12 | +3.00 | +0.00 | -1.45 | +5.50 | -3.40 | +130.03 |
| 3 | 11 | +16.00 | +0.00 | -4.50 | -10.28 | -9.00 | -0.50 | -2.10 | +0.00 | -1.25 | -11.63 |

Highlights:
- t114 star bot 11 (seat 3)
- t133 star bot 1 (seat 2)
- t140 star bot 1 (seat 2)
- t160 star bot 2 (seat 0)
- t185 star bot 1 (seat 2)
- t188 died bot 2 (seat 0) lives left 2
- t188 kill bot 8 (seat 1) → bot 2 (seat 0)
- t190 star bot 11 (seat 3)
- t209 star bot 1 (seat 2)
- t210 star bot 8 (seat 1)
- t469 died bot 11 (seat 3) lives left 2
- t469 kill bot 8 (seat 1) → bot 11 (seat 3)
- t495 died bot 1 (seat 2) lives left 2
- t495 kill bot 2 (seat 0) → bot 1 (seat 2)
- t546 died bot 11 (seat 3) lives left 1
- t546 kill bot 1 (seat 2) → bot 11 (seat 3)
- t577 died bot 2 (seat 0) lives left 1
- t577 kill bot 8 (seat 1) → bot 2 (seat 0)
- t839 died bot 8 (seat 1) lives left 2 (own_shell)
- t917 died bot 2 (seat 0) lives left 0
- t917 kill bot 1 (seat 2) → bot 2 (seat 0)
- t1083 died bot 1 (seat 2) lives left 1
- t1083 kill bot 8 (seat 1) → bot 1 (seat 2)
- t1142 died bot 11 (seat 3) lives left 0
- t1142 kill bot 1 (seat 2) → bot 11 (seat 3)
- later star pickups omitted (kept the first 8)
