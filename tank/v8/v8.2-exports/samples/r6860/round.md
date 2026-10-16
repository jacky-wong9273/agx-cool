# Round 6860 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.018e-04. entropy 0.0038.

Partition: 5 6 3 7 / 0 2 1 4

PPO: 0:-0.135 1:0.143 2:0.032 3:0.091 4:0.069 5:-0.012 6:1.936 7:0.008

Reward terms, mean per network seat: dense +4.06, taken_out -44.69, place -12.50, idle -2.94, star_denied -0.75, total -56.81, idle windows 5.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 301323072  ended tick 1200

5/shield P2 11 (k3 s0 L1 d2) | 6/shield P4 2 (k0 s1 L0 d3) | 3/cloak P3 7 (k1 s0 L2 d1) | 7/shield P1 21 (k3 s4 L2 d1)

m1 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 11 | 3 | 0 | 1 | 2 | 0 | 3 | True | 4 | -63.57 |
| 1 | 6 net 6 free | shield | P4 | 2 | 0 | 1 | 0 | 3 | 0 | 0 | False | 1 | -155.09 |
| 2 | 3 net 3 locked | cloak | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 3 | -64.87 |
| 3 | 7 net 7 free | shield | P1 | 21 | 3 | 4 | 2 | 1 | 0 | 3 | True | 3 | 54.94 |

Highlights:
- t340 died bot 6 (seat 1) lives left 2
- t340 kill bot 7 (seat 3) → bot 6 (seat 1)
- t421 star bot 7 (seat 3)
- t479 died bot 5 (seat 0) lives left 2
- t479 kill bot 3 (seat 2) → bot 5 (seat 0)
- t491 star bot 7 (seat 3)
- t503 star bot 7 (seat 3)
- t562 died bot 6 (seat 1) lives left 1
- t562 kill bot 7 (seat 3) → bot 6 (seat 1)
- t683 star bot 6 (seat 1)
- t844 died bot 5 (seat 0) lives left 1
- t844 kill bot 7 (seat 3) → bot 5 (seat 0)
- t885 died bot 3 (seat 2) lives left 2
- t885 kill bot 5 (seat 0) → bot 3 (seat 2)
- t911 star bot 7 (seat 3)
- t1096 died bot 6 (seat 1) lives left 0
- t1096 kill bot 5 (seat 0) → bot 6 (seat 1)
- t1113 died bot 7 (seat 3) lives left 2
- t1113 kill bot 5 (seat 0) → bot 7 (seat 3)

## Match 2  seed 333499717  ended tick 1200

0/shield P1 17 (k3 s2 L2 d1) | 2/pierce P3 7 (k1 s0 L2 d1) | 1/boost P4 2 (k0 s0 L1 d2) | 4/shield P2 9 (k1 s1 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 17 | 3 | 2 | 2 | 1 | 0 | 3 | True | 3 | 36.13 |
| 1 | 2 net 2 locked | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 16 | -94.09 |
| 2 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 15 | -143.82 |
| 3 | 4 net 4 free | shield | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 2 | -24.14 |

Highlights:
- t230 died bot 2 (seat 1) lives left 2
- t230 kill bot 0 (seat 0) → bot 2 (seat 1)
- t244 star bot 0 (seat 0)
- t290 died bot 1 (seat 2) lives left 2
- t290 kill bot 2 (seat 1) → bot 1 (seat 2)
- t319 star bot 4 (seat 3)
- t814 died bot 1 (seat 2) lives left 1
- t814 kill bot 0 (seat 0) → bot 1 (seat 2)
- t839 died bot 4 (seat 3) lives left 2
- t839 kill bot 0 (seat 0) → bot 4 (seat 3)
- t856 star bot 0 (seat 0)
- t885 died bot 0 (seat 0) lives left 2
- t885 kill bot 4 (seat 3) → bot 0 (seat 0)
