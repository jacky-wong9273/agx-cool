# Round 1200 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.684e-04. entropy 0.0089.

Partition: 0 2 1 6 / 5 7 4 3

PPO: 0:-0.009 1:-0.132 2:-0.062 3:0.011 4:-0.544 5:0.083 6:-0.093 7:-0.565

Reward terms, mean per network seat: dense +1.44, taken_out -26.73, place -12.50, idle -5.88, star_denied -0.47, total -44.14, idle windows 11.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 438259747  ended tick 1200

0/shield P4 2 (k0 s0 L1 d2) | 2/pierce P3 5 (k1 s0 L1 d2) | 1/boost P1 12 (k2 s0 L3 d0) | 6/cloak P2 9 (k1 s1 L2 d1)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 3 | True | 7 | -126.24 |
| 1 | 2 net 2 locked | pierce | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 2 | -87.51 |
| 2 | 1 net 1 locked | boost | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 3 | 53.25 |
| 3 | 6 net 6 free | cloak | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 2 | True | 9 | -42.90 |

Highlights:
- t404 died bot 0 (seat 0) lives left 2 (own_bomb)
- t460 star bot 6 (seat 3)
- t463 died bot 6 (seat 3) lives left 2
- t463 kill bot 2 (seat 1) → bot 6 (seat 3)
- t615 died bot 2 (seat 1) lives left 2
- t615 kill bot 1 (seat 2) → bot 2 (seat 1)
- t991 died bot 0 (seat 0) lives left 1
- t991 kill bot 6 (seat 3) → bot 0 (seat 0)
- t1083 died bot 2 (seat 1) lives left 1
- t1083 kill bot 1 (seat 2) → bot 2 (seat 1)

## Match 2  seed 962951432  ended tick 1200

5/shield P2 6 (k0 s0 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 4/shield P1 17 (k1 s4 L3 d0) | 3/cloak P4 2 (k0 s0 L1 d2)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -33.50 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -31.00 |
| 2 | 4 net 4 free | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 2 | True | 8 | 56.50 |
| 3 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 3 | True | 21 | -141.69 |

Highlights:
- t401 died bot 3 (seat 3) lives left 2
- t401 kill bot 4 (seat 2) → bot 3 (seat 3)
- t867 died bot 3 (seat 3) lives left 1 (own_bomb)
- t1039 star bot 4 (seat 2)
- t1050 star bot 4 (seat 2)
- t1158 star bot 4 (seat 2)
- t1174 star bot 4 (seat 2)
