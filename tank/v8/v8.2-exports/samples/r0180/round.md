# Round 180 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.993e-04. entropy 0.0098.

Partition: 1 2 7 4 / 3 6 0 5

PPO: 0:-0.091 1:0.024 2:-0.083 3:-0.020 4:-0.738 5:1.255 6:-0.193 7:-0.036

Reward terms, mean per network seat: dense +0.88, taken_out -32.06, place -12.50, idle -5.75, star_denied -0.47, total -49.91, idle windows 11.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 160866035  ended tick 1200

1/boost P1 12 (k2 s0 L3 d0) | 2/pierce P4 2 (k0 s0 L1 d2) | 7/shield P3 6 (k0 s2 L1 d2) | 4/shield P2 9 (k1 s0 L3 d0)

m1 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 13 | 49.00 |
| 1 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 14 | -140.95 |
| 2 | 7 net 7 free | shield | P3 | 6 | 0 | 2 | 1 | 2 | 1 | 1 | True | 6 | -123.44 |
| 3 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 14 | -5.50 |

Highlights:
- t306 died bot 7 (seat 2) lives left 2
- t306 kill bot 4 (seat 3) → bot 7 (seat 2)
- t480 died bot 2 (seat 1) lives left 2
- t480 kill bot 1 (seat 0) → bot 2 (seat 1)
- t625 died bot 7 (seat 2) lives left 1 (own_bomb)
- t771 died bot 2 (seat 1) lives left 1
- t771 kill bot 1 (seat 0) → bot 2 (seat 1)
- t1199 star bot 7 (seat 2)
- t1200 star bot 7 (seat 2)

## Match 2  seed 518942828  ended tick 1200

3/cloak P2 4 (k0 s0 L2 d1) | 6/shield P3 4 (k0 s0 L2 d1) | 0/shield P1 16 (k2 s3 L2 d1) | 5/shield P4 2 (k0 s0 L1 d2)

m2 tally  kills=2 deaths=5 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 10 | -35.14 |
| 1 | 6 net 6 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 10 | -36.14 |
| 2 | 0 net 0 locked | shield | P1 | 16 | 2 | 3 | 2 | 1 | 1 | 3 | True | 5 | 33.54 |
| 3 | 5 net 5 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 2 | 1 | True | 20 | -140.62 |

Highlights:
- t317 star bot 0 (seat 2)
- t364 star bot 0 (seat 2)
- t369 died bot 5 (seat 3) lives left 2 (own_bomb)
- t452 star bot 0 (seat 2)
- t879 died bot 0 (seat 2) lives left 2 (own_bomb)
- t904 died bot 5 (seat 3) lives left 1 (own_bomb)
- t1106 died bot 6 (seat 1) lives left 2
- t1106 kill bot 0 (seat 2) → bot 6 (seat 1)
- t1112 died bot 3 (seat 0) lives left 2
- t1112 kill bot 0 (seat 2) → bot 3 (seat 0)
