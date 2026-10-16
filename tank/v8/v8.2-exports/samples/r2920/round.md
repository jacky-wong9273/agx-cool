# Round 2920 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.236e-04. entropy 0.0074.

Partition: 7 0 6 2 / 5 4 3 1

PPO: 0:-0.114 1:-0.009 2:-0.149 3:-0.021 4:3.170 5:-0.252 6:-0.034 7:0.080

Reward terms, mean per network seat: dense +3.62, taken_out -33.25, place -12.50, idle -5.19, star_denied -0.94, total -48.25, idle windows 10.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 966280902  ended tick 1200

7/cloak P4 7 (k1 s0 L2 d1) | 0/shield P3 9 (k1 s0 L3 d0) | 6/shield P2 9 (k1 s1 L2 d1) | 2/pierce P1 9 (k1 s2 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | cloak | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 15 | -117.10 |
| 1 | 0 net 0 locked | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 15 | -45.75 |
| 2 | 6 net 6 free | shield | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 1 | True | 1 | -35.47 |
| 3 | 2 net 2 locked | pierce | P1 | 9 | 1 | 2 | 1 | 2 | 0 | 1 | True | 5 | -14.76 |

Highlights:
- t48 died bot 7 (seat 0) lives left 2
- t48 kill bot 0 (seat 1) → bot 7 (seat 0)
- t203 star bot 6 (seat 2)
- t355 died bot 2 (seat 3) lives left 2
- t355 kill bot 7 (seat 0) → bot 2 (seat 3)
- t588 died bot 6 (seat 2) lives left 2
- t588 kill bot 2 (seat 3) → bot 6 (seat 2)
- t924 died bot 2 (seat 3) lives left 1
- t924 kill bot 6 (seat 2) → bot 2 (seat 3)
- t1136 star bot 2 (seat 3)
- t1191 star bot 2 (seat 3)

## Match 2  seed 634074468  ended tick 1200

5/shield P2 13 (k3 s0 L2 d1) | 4/shield P4 0 (k0 s0 L0 d3) | 3/cloak P1 22 (k0 s8 L3 d0) | 1/boost P3 9 (k1 s0 L3 d0)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 13 | 3 | 0 | 2 | 1 | 0 | 3 | True | 15 | -6.36 |
| 1 | 4 net 4 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 11 | -181.54 |
| 2 | 3 net 3 locked | cloak | P1 | 22 | 0 | 8 | 3 | 0 | 0 | 1 | True | 2 | 63.50 |
| 3 | 1 net 1 locked | boost | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 19 | -48.50 |

Highlights:
- t309 died bot 4 (seat 1) lives left 2
- t309 kill bot 5 (seat 0) → bot 4 (seat 1)
- t462 star bot 3 (seat 2)
- t575 died bot 4 (seat 1) lives left 1
- t575 kill bot 5 (seat 0) → bot 4 (seat 1)
- t648 star bot 3 (seat 2)
- t650 star bot 3 (seat 2)
- t722 star bot 3 (seat 2)
- t757 star bot 3 (seat 2)
- t800 died bot 4 (seat 1) lives left 0
- t800 kill bot 5 (seat 0) → bot 4 (seat 1)
- t1019 star bot 3 (seat 2)
- t1050 star bot 3 (seat 2)
- t1108 star bot 3 (seat 2)
- t1153 died bot 5 (seat 0) lives left 2
- t1153 kill bot 1 (seat 3) → bot 5 (seat 0)
