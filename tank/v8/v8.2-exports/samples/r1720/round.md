# Round 1720 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.359e-04. entropy 0.0085.

Partition: 7 2 6 1 / 3 5 4 0

PPO: 0:0.048 1:-0.033 2:-0.065 3:0.006 4:0.234 5:-0.332 6:-0.480 7:0.086

Reward terms, mean per network seat: dense +2.31, taken_out -24.28, place -12.50, idle -5.00, star_denied -0.94, total -40.41, idle windows 10.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 39391003  ended tick 1200

7/shield P4 6 (k0 s0 L3 d0) | 2/pierce P2 11 (k1 s1 L3 d0) | 6/pierce P3 6 (k0 s1 L2 d1) | 1/boost P1 12 (k0 s4 L2 d1)

m1 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 15 | -69.50 |
| 1 | 2 net 2 locked | pierce | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 4 | 0.75 |
| 2 | 6 net 6 free | pierce | P3 | 6 | 0 | 1 | 2 | 1 | 1 | 2 | True | 6 | -76.05 |
| 3 | 1 net 1 locked | boost | P1 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 3 | 30.32 |

Highlights:
- t721 star bot 1 (seat 3)
- t721 died bot 6 (seat 2) lives left 2 (own_bomb)
- t873 star bot 1 (seat 3)
- t875 died bot 1 (seat 3) lives left 2
- t875 kill bot 2 (seat 1) → bot 1 (seat 3)
- t917 star bot 6 (seat 2)
- t988 star bot 1 (seat 3)
- t1072 star bot 1 (seat 3)
- t1171 star bot 2 (seat 1)

## Match 2  seed 594124099  ended tick 1200

3/cloak P2 9 (k1 s0 L3 d0) | 5/pierce P3 9 (k1 s0 L3 d0) | 4/shield P4 2 (k0 s0 L1 d2) | 0/shield P1 13 (k1 s4 L1 d2)

m2 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 20 | -28.00 |
| 1 | 5 net 5 free | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 16 | -26.50 |
| 2 | 4 net 4 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 1 | True | 13 | -134.36 |
| 3 | 0 net 0 locked | shield | P1 | 13 | 1 | 4 | 1 | 2 | 1 | 1 | True | 3 | -19.91 |

Highlights:
- t113 died bot 0 (seat 3) lives left 2 (own_bomb)
- t270 star bot 0 (seat 3)
- t342 star bot 0 (seat 3)
- t559 died bot 4 (seat 2) lives left 2
- t559 kill bot 0 (seat 3) → bot 4 (seat 2)
- t822 died bot 0 (seat 3) lives left 1
- t822 kill bot 5 (seat 1) → bot 0 (seat 3)
- t862 died bot 4 (seat 2) lives left 1
- t862 kill bot 3 (seat 0) → bot 4 (seat 2)
- t1150 star bot 0 (seat 3)
- t1189 star bot 0 (seat 3)
