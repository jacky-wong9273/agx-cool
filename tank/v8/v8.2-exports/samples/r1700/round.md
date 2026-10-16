# Round 1700 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.374e-04. entropy 0.0085.

Partition: 2 7 1 4 / 6 3 0 5

PPO: 0:-0.057 1:0.029 2:-0.145 3:-0.041 4:-0.058 5:-0.620 6:0.405 7:-0.024

Reward terms, mean per network seat: dense +1.69, taken_out -17.00, place -12.50, idle -3.00, star_denied -0.66, total -31.46, idle windows 6.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 211025912  ended tick 1200

2/pierce P2 11 (k1 s1 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 1/boost P1 14 (k0 s5 L2 d1) | 4/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 2 | True | 7 | -0.25 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 4 | -54.50 |
| 2 | 1 net 1 locked | boost | P1 | 14 | 0 | 5 | 2 | 1 | 0 | 3 | True | 2 | 16.08 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 6 | -54.50 |

Highlights:
- t234 star bot 2 (seat 0)
- t241 star bot 1 (seat 2)
- t471 died bot 1 (seat 2) lives left 2
- t471 kill bot 2 (seat 0) → bot 1 (seat 2)
- t771 star bot 1 (seat 2)
- t814 star bot 1 (seat 2)
- t902 star bot 1 (seat 2)
- t1155 star bot 1 (seat 2)

## Match 2  seed 403017330  ended tick 1200

6/shield P2 7 (k1 s1 L1 d2) | 3/cloak P3 7 (k1 s0 L2 d1) | 0/shield P4 4 (k0 s0 L2 d1) | 5/shield P1 9 (k1 s0 L3 d0)

m2 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 7 | 1 | 1 | 1 | 2 | 0 | 2 | True | 9 | -64.38 |
| 1 | 3 net 3 locked | cloak | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 14 | -49.75 |
| 2 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 1 | True | 3 | -94.66 |
| 3 | 5 net 5 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 3 | 50.25 |

Highlights:
- t250 star bot 6 (seat 0)
- t337 died bot 6 (seat 0) lives left 2
- t337 kill bot 3 (seat 1) → bot 6 (seat 0)
- t763 died bot 0 (seat 2) lives left 2 (own_bomb)
- t987 died bot 6 (seat 0) lives left 1
- t987 kill bot 5 (seat 3) → bot 6 (seat 0)
- t1157 died bot 3 (seat 1) lives left 2
- t1157 kill bot 6 (seat 0) → bot 3 (seat 1)
