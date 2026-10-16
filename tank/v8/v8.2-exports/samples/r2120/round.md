# Round 2120 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.039e-04. entropy 0.0081.

Partition: 1 6 7 2 / 0 3 5 4

PPO: 0:0.115 1:-0.087 2:-0.091 3:-0.163 4:-0.729 5:0.366 6:-0.075 7:0.261

Reward terms, mean per network seat: dense +3.00, taken_out -32.89, place -12.50, idle -2.81, star_denied -0.84, total -46.05, idle windows 5.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 848973858  ended tick 1200

1/boost P2 12 (k0 s4 L2 d1) | 6/shield P1 14 (k2 s3 L1 d2) | 7/shield P4 7 (k1 s0 L2 d1) | 2/pierce P3 8 (k2 s0 L1 d2)

m1 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 1 | 0.36 |
| 1 | 6 net 6 free | shield | P1 | 14 | 2 | 3 | 1 | 2 | 0 | 3 | True | 2 | 15.84 |
| 2 | 7 net 7 free | shield | P4 | 7 | 1 | 0 | 2 | 1 | 1 | 1 | True | 14 | -109.56 |
| 3 | 2 net 2 locked | pierce | P3 | 8 | 2 | 0 | 1 | 2 | 0 | 2 | True | 11 | -101.12 |

Highlights:
- t233 star bot 6 (seat 1)
- t337 died bot 2 (seat 3) lives left 2
- t337 kill bot 6 (seat 1) → bot 2 (seat 3)
- t448 died bot 7 (seat 2) lives left 2 (own_bomb)
- t708 died bot 6 (seat 1) lives left 2
- t708 kill bot 2 (seat 3) → bot 6 (seat 1)
- t824 star bot 6 (seat 1)
- t850 star bot 6 (seat 1)
- t872 star bot 1 (seat 0)
- t901 star bot 1 (seat 0)
- t1005 star bot 1 (seat 0)
- t1052 star bot 1 (seat 0)
- t1057 died bot 2 (seat 3) lives left 1
- t1057 kill bot 6 (seat 1) → bot 2 (seat 3)
- t1119 died bot 6 (seat 1) lives left 1
- t1119 kill bot 2 (seat 3) → bot 6 (seat 1)
- t1147 died bot 1 (seat 0) lives left 2
- t1147 kill bot 7 (seat 2) → bot 1 (seat 0)

## Match 2  seed 3864672  ended tick 1200

0/shield P1 10 (k2 s0 L2 d1) | 3/cloak P4 2 (k0 s0 L1 d2) | 5/shield P3 8 (k0 s2 L2 d1) | 4/shield P2 10 (k2 s0 L2 d1)

m2 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 10 | 2 | 0 | 2 | 1 | 1 | 1 | True | 2 | -17.92 |
| 1 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 0 | False | 5 | -103.67 |
| 2 | 5 net 5 free | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 5 | -68.68 |
| 3 | 4 net 4 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 5 | 16.33 |

Highlights:
- t300 died bot 0 (seat 0) lives left 2 (own_bomb)
- t620 died bot 3 (seat 1) lives left 2
- t620 kill bot 4 (seat 3) → bot 3 (seat 1)
- t631 star bot 5 (seat 2)
- t789 died bot 5 (seat 2) lives left 2
- t789 kill bot 4 (seat 3) → bot 5 (seat 2)
- t1083 star bot 5 (seat 2)
- t1084 died bot 4 (seat 3) lives left 2
- t1084 kill bot 0 (seat 0) → bot 4 (seat 3)
- t1186 died bot 3 (seat 1) lives left 1
- t1186 kill bot 0 (seat 0) → bot 3 (seat 1)
