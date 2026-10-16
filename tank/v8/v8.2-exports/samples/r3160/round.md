# Round 3160 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.960e-04. entropy 0.0072.

Partition: 5 3 2 0 / 4 1 6 7

PPO: 0:-0.049 1:-0.118 2:-0.134 3:-0.035 4:0.002 5:-0.040 6:0.021 7:-0.023

Reward terms, mean per network seat: dense +2.81, taken_out -37.65, place -12.50, idle -5.44, star_denied -0.84, total -53.62, idle windows 10.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 913730330  ended tick 1200

5/shield P4 2 (k0 s0 L1 d2) | 3/cloak P3 6 (k0 s0 L3 d0) | 2/pierce P2 10 (k2 s1 L1 d2) | 0/shield P1 16 (k2 s3 L2 d1)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 1 | True | 17 | -155.40 |
| 1 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 17 | -50.00 |
| 2 | 2 net 2 locked | pierce | P2 | 10 | 2 | 1 | 1 | 2 | 0 | 3 | True | 14 | -70.17 |
| 3 | 0 net 0 locked | shield | P1 | 16 | 2 | 3 | 2 | 1 | 0 | 1 | True | 8 | 14.96 |

Highlights:
- t251 star bot 2 (seat 2)
- t338 died bot 5 (seat 0) lives left 2 (own_bomb)
- t484 died bot 0 (seat 3) lives left 2
- t484 kill bot 2 (seat 2) → bot 0 (seat 3)
- t486 died bot 2 (seat 2) lives left 2
- t486 kill bot 0 (seat 3) → bot 2 (seat 2)
- t563 died bot 5 (seat 0) lives left 1
- t563 kill bot 2 (seat 2) → bot 5 (seat 0)
- t715 star bot 0 (seat 3)
- t770 star bot 0 (seat 3)
- t801 star bot 0 (seat 3)
- t819 died bot 2 (seat 2) lives left 1
- t819 kill bot 0 (seat 3) → bot 2 (seat 2)

## Match 2  seed 561475926  ended tick 1200

4/shield P2 12 (k2 s0 L3 d0) | 1/boost P3 6 (k0 s1 L2 d1) | 6/shield P1 15 (k1 s4 L2 d1) | 7/cloak P4 5 (k1 s0 L1 d2)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 15 | -3.75 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 16 | -52.82 |
| 2 | 6 net 6 free | shield | P1 | 15 | 1 | 4 | 2 | 1 | 0 | 1 | True | 0 | 21.80 |
| 3 | 7 net 7 free | cloak | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 1 | True | 0 | -133.60 |

Highlights:
- t175 star bot 1 (seat 1)
- t341 died bot 7 (seat 3) lives left 2
- t341 kill bot 6 (seat 2) → bot 7 (seat 3)
- t603 died bot 6 (seat 2) lives left 2
- t603 kill bot 7 (seat 3) → bot 6 (seat 2)
- t816 died bot 7 (seat 3) lives left 1
- t816 kill bot 4 (seat 0) → bot 7 (seat 3)
- t1042 star bot 6 (seat 2)
- t1052 star bot 6 (seat 2)
- t1120 star bot 6 (seat 2)
- t1150 star bot 6 (seat 2)
- t1159 died bot 1 (seat 1) lives left 2
- t1159 kill bot 4 (seat 0) → bot 1 (seat 1)
