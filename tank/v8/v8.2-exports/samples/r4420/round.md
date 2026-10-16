# Round 4420 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.316e-04. entropy 0.0060.

Partition: 2 3 5 1 / 7 6 0 4

PPO: 0:-0.012 1:0.040 2:0.063 3:0.009 4:-0.237 5:-0.093 6:-0.039 7:-0.027

Reward terms, mean per network seat: dense +1.69, taken_out -19.03, place -12.50, idle -5.94, star_denied -0.56, total -36.34, idle windows 11.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 918428410  ended tick 1200

2/pierce P3 9 (k1 s0 L3 d0) | 3/cloak P1 12 (k0 s4 L2 d1) | 5/shield P2 10 (k2 s0 L2 d1) | 1/boost P4 5 (k1 s0 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 21 | -49.50 |
| 1 | 3 net 3 locked | cloak | P1 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 17 | 34.46 |
| 2 | 5 net 5 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 10 | -23.08 |
| 3 | 1 net 1 locked | boost | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 12 | -115.45 |

Highlights:
- t723 died bot 1 (seat 3) lives left 2
- t723 kill bot 5 (seat 2) → bot 1 (seat 3)
- t892 star bot 3 (seat 1)
- t903 star bot 3 (seat 1)
- t928 died bot 5 (seat 2) lives left 2
- t928 kill bot 1 (seat 3) → bot 5 (seat 2)
- t955 star bot 3 (seat 1)
- t995 died bot 1 (seat 3) lives left 1
- t995 kill bot 5 (seat 2) → bot 1 (seat 3)
- t1005 star bot 3 (seat 1)
- t1040 died bot 3 (seat 1) lives left 2
- t1040 kill bot 2 (seat 0) → bot 3 (seat 1)

## Match 2  seed 173243453  ended tick 1200

7/shield P3 6 (k0 s0 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1) | 0/shield P1 9 (k1 s0 L3 d0) | 4/shield P2 8 (k0 s2 L2 d1)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 11 | -46.50 |
| 1 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 12 | -101.74 |
| 2 | 0 net 0 locked | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 7 | 48.50 |
| 3 | 4 net 4 free | shield | P2 | 8 | 0 | 2 | 2 | 1 | 1 | 2 | True | 5 | -37.45 |

Highlights:
- t128 star bot 4 (seat 3)
- t156 star bot 4 (seat 3)
- t603 died bot 4 (seat 3) lives left 2 (own_bomb)
- t699 died bot 6 (seat 1) lives left 2
- t699 kill bot 0 (seat 2) → bot 6 (seat 1)
