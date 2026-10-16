# Round 2900 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.259e-04. entropy 0.0074.

Partition: 7 5 1 2 / 0 4 3 6

PPO: 0:0.008 1:0.032 2:-0.160 3:0.022 4:-0.354 5:1.077 6:0.563 7:-0.065

Reward terms, mean per network seat: dense +2.38, taken_out -20.58, place -12.50, idle -6.50, star_denied -0.66, total -37.86, idle windows 13.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 138738441  ended tick 1200

7/cloak P3 8 (k0 s1 L3 d0) | 5/shield P4 4 (k0 s0 L2 d1) | 1/boost P1 11 (k1 s2 L2 d1) | 2/pierce P2 10 (k2 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | cloak | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 16 | -47.00 |
| 1 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 22 | -114.00 |
| 2 | 1 net 1 locked | boost | P1 | 11 | 1 | 2 | 2 | 1 | 0 | 3 | True | 4 | 16.73 |
| 3 | 2 net 2 locked | pierce | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 5 | -31.90 |

Highlights:
- t203 star bot 7 (seat 0)
- t309 star bot 1 (seat 2)
- t468 died bot 5 (seat 1) lives left 2
- t468 kill bot 2 (seat 3) → bot 5 (seat 1)
- t509 star bot 1 (seat 2)
- t601 died bot 1 (seat 2) lives left 2
- t601 kill bot 2 (seat 3) → bot 1 (seat 2)
- t701 died bot 2 (seat 3) lives left 2
- t701 kill bot 1 (seat 2) → bot 2 (seat 3)

## Match 2  seed 920489363  ended tick 1200

0/shield P2 6 (k0 s0 L3 d0) | 4/shield P3 4 (k0 s0 L2 d1) | 3/cloak P1 23 (k3 s4 L3 d0) | 6/shield P4 2 (k0 s0 L1 d2)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 20 | -12.50 |
| 1 | 4 net 4 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 17 | -62.19 |
| 2 | 3 net 3 locked | cloak | P1 | 23 | 3 | 4 | 3 | 0 | 0 | 1 | True | 1 | 65.50 |
| 3 | 6 net 6 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 19 | -117.50 |

Highlights:
- t232 star bot 3 (seat 2)
- t535 star bot 3 (seat 2)
- t554 star bot 3 (seat 2)
- t603 died bot 6 (seat 3) lives left 2
- t603 kill bot 3 (seat 2) → bot 6 (seat 3)
- t961 star bot 3 (seat 2)
- t1071 died bot 4 (seat 1) lives left 2
- t1071 kill bot 3 (seat 2) → bot 4 (seat 1)
- t1122 died bot 6 (seat 3) lives left 1
- t1122 kill bot 3 (seat 2) → bot 6 (seat 3)
