# Round 3120 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.007e-04. entropy 0.0072.

Partition: 1 7 0 2 / 4 3 5 6

PPO: 0:-0.032 1:-0.035 2:0.012 3:-0.035 4:-0.046 5:1.785 6:-0.034 7:-0.278

Reward terms, mean per network seat: dense +2.06, taken_out -20.61, place -12.50, idle -4.88, star_denied -0.56, total -36.48, idle windows 9.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 477565353  ended tick 1200

1/boost P4 5 (k1 s0 L1 d2) | 7/cloak P3 6 (k0 s1 L2 d1) | 0/shield P2 7 (k1 s0 L2 d1) | 2/pierce P1 14 (k2 s1 L3 d0)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 0 | False | 3 | -93.42 |
| 1 | 7 net 7 free | cloak | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 20 | -56.88 |
| 2 | 0 net 0 locked | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 1 | -2.96 |
| 3 | 2 net 2 locked | pierce | P1 | 14 | 2 | 1 | 3 | 0 | 0 | 2 | True | 3 | 55.25 |

Highlights:
- t618 star bot 2 (seat 3)
- t751 died bot 1 (seat 0) lives left 2
- t751 kill bot 0 (seat 2) → bot 1 (seat 0)
- t1062 star bot 7 (seat 1)
- t1121 died bot 7 (seat 1) lives left 2
- t1121 kill bot 2 (seat 3) → bot 7 (seat 1)
- t1163 died bot 0 (seat 2) lives left 2
- t1163 kill bot 1 (seat 0) → bot 0 (seat 2)
- t1190 died bot 1 (seat 0) lives left 1
- t1190 kill bot 2 (seat 3) → bot 1 (seat 0)

## Match 2  seed 657279893  ended tick 1200

4/shield P2 9 (k1 s0 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 5/shield P4 0 (k0 s0 L0 d3) | 6/shield P1 15 (k1 s4 L2 d1)

m2 tally  kills=2 deaths=4 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 19 | -7.50 |
| 1 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -53.00 |
| 2 | 5 net 5 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 2 | 0 | False | 4 | -164.89 |
| 3 | 6 net 6 free | shield | P1 | 15 | 1 | 4 | 2 | 1 | 0 | 2 | True | 4 | 31.55 |

Highlights:
- t325 died bot 5 (seat 2) lives left 2 (own_bomb)
- t467 star bot 6 (seat 3)
- t537 died bot 5 (seat 2) lives left 1 (own_bomb)
- t636 star bot 6 (seat 3)
- t650 star bot 6 (seat 3)
- t744 star bot 6 (seat 3)
- t852 died bot 6 (seat 3) lives left 2
- t852 kill bot 4 (seat 0) → bot 6 (seat 3)
- t1029 died bot 5 (seat 2) lives left 0
- t1029 kill bot 6 (seat 3) → bot 5 (seat 2)
