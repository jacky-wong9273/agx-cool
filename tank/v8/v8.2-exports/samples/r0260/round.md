# Round 260 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.985e-04. entropy 0.0098.

Partition: 3 0 5 7 / 2 4 6 1

PPO: 0:-0.036 1:-0.103 2:-0.084 3:-0.060 4:0.208 5:-0.094 6:1.316 7:-0.434

Reward terms, mean per network seat: dense +0.12, taken_out -24.19, place -12.50, idle -6.00, star_denied -0.19, total -42.75, idle windows 12.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 330069901  ended tick 1200

3/cloak P1 9 (k1 s0 L3 d0) | 0/shield P2 6 (k0 s0 L3 d0) | 5/shield P3 4 (k0 s0 L2 d1) | 7/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 9 | 47.50 |
| 1 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -12.50 |
| 2 | 5 net 5 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 5 | -72.67 |
| 3 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 5 | -64.67 |

Highlights:
- t966 died bot 5 (seat 2) lives left 2
- t966 kill bot 3 (seat 0) → bot 5 (seat 2)
- t1084 died bot 7 (seat 3) lives left 2 (own_bomb)

## Match 2  seed 517008985  ended tick 1200

2/pierce P3 2 (k0 s0 L1 d2) | 4/shield P2 8 (k0 s2 L2 d1) | 6/shield P4 2 (k0 s0 L1 d2) | 1/boost P1 15 (k3 s0 L3 d0)

m2 tally  kills=3 deaths=5 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 14 | -131.03 |
| 1 | 4 net 4 free | shield | P2 | 8 | 0 | 2 | 2 | 1 | 1 | 2 | True | 8 | -36.42 |
| 2 | 6 net 6 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 1 | 3 | True | 20 | -123.72 |
| 3 | 1 net 1 locked | boost | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 1 | True | 11 | 51.50 |

Highlights:
- t394 died bot 6 (seat 2) lives left 2
- t394 kill bot 1 (seat 3) → bot 6 (seat 2)
- t524 died bot 2 (seat 0) lives left 2
- t524 kill bot 1 (seat 3) → bot 2 (seat 0)
- t670 died bot 4 (seat 1) lives left 2 (own_bomb)
- t729 died bot 2 (seat 0) lives left 1
- t729 kill bot 1 (seat 3) → bot 2 (seat 0)
- t935 star bot 4 (seat 1)
- t982 star bot 4 (seat 1)
- t984 died bot 6 (seat 2) lives left 1 (own_bomb)
