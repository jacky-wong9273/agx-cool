# Round 1240 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.663e-04. entropy 0.0089.

Partition: 6 7 1 0 / 5 4 2 3

PPO: 0:-0.081 1:-0.075 2:-0.233 3:-0.058 4:0.225 5:0.029 6:-0.303 7:-0.425

Reward terms, mean per network seat: dense +1.94, taken_out -30.65, place -12.50, idle -3.44, star_denied -0.47, total -45.12, idle windows 6.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 925767223  ended tick 1200

6/shield P3 6 (k0 s0 L3 d0) | 7/shield P1 10 (k2 s0 L2 d1) | 1/boost P4 4 (k0 s0 L2 d1) | 0/shield P2 9 (k1 s1 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 18 | -49.75 |
| 1 | 7 net 7 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 16 | 18.01 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 6 | -85.33 |
| 3 | 0 net 0 locked | shield | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 4 | -23.51 |

Highlights:
- t317 star bot 0 (seat 3)
- t798 died bot 7 (seat 1) lives left 2
- t798 kill bot 0 (seat 3) → bot 7 (seat 1)
- t860 died bot 0 (seat 3) lives left 2
- t860 kill bot 7 (seat 1) → bot 0 (seat 3)
- t936 died bot 1 (seat 2) lives left 2
- t936 kill bot 7 (seat 1) → bot 1 (seat 2)

## Match 2  seed 882343259  ended tick 1200

5/shield P1 14 (k2 s2 L2 d1) | 4/shield P3 9 (k1 s0 L3 d0) | 2/pierce P2 11 (k1 s2 L2 d1) | 3/cloak P4 0 (k0 s0 L0 d3)

m2 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 14 | 2 | 2 | 2 | 1 | 0 | 1 | True | 4 | 13.49 |
| 1 | 4 net 4 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 2 | -40.00 |
| 2 | 2 net 2 locked | pierce | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 2 | True | 0 | -28.19 |
| 3 | 3 net 3 locked | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | False | 5 | -165.65 |

Highlights:
- t170 star bot 5 (seat 0)
- t255 died bot 3 (seat 3) lives left 2
- t255 kill bot 2 (seat 2) → bot 3 (seat 3)
- t459 died bot 5 (seat 0) lives left 2
- t459 kill bot 4 (seat 1) → bot 5 (seat 0)
- t578 star bot 5 (seat 0)
- t626 died bot 3 (seat 3) lives left 1
- t626 kill bot 5 (seat 0) → bot 3 (seat 3)
- t645 star bot 2 (seat 2)
- t650 star bot 2 (seat 2)
- t700 died bot 2 (seat 2) lives left 2
- t700 kill bot 5 (seat 0) → bot 2 (seat 2)
- t1003 died bot 3 (seat 3) lives left 0 (own_bomb)
