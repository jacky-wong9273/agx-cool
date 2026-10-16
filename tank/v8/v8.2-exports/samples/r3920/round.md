# Round 3920 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.998e-04. entropy 0.0065.

Partition: 3 2 1 4 / 7 5 0 6

PPO: 0:-0.096 1:-0.073 2:-0.013 3:0.087 4:-0.034 5:0.305 6:0.087 7:0.199

Reward terms, mean per network seat: dense +1.06, taken_out -18.47, place -12.50, idle -4.31, star_denied -0.28, total -34.50, idle windows 8.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 407196769  ended tick 1200

3/cloak P3 4 (k0 s0 L2 d1) | 2/pierce P1 11 (k3 s0 L1 d2) | 1/boost P4 4 (k0 s0 L2 d1) | 4/shield P2 10 (k2 s0 L2 d1)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 2 | -88.94 |
| 1 | 2 net 2 locked | pierce | P1 | 11 | 3 | 0 | 1 | 2 | 0 | 1 | True | 8 | 8.49 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 17 | -84.63 |
| 3 | 4 net 4 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 0 | False | 2 | 3.40 |

Highlights:
- t617 died bot 3 (seat 0) lives left 2
- t617 kill bot 2 (seat 1) → bot 3 (seat 0)
- t795 died bot 2 (seat 1) lives left 2
- t795 kill bot 4 (seat 3) → bot 2 (seat 1)
- t876 died bot 1 (seat 2) lives left 2
- t876 kill bot 2 (seat 1) → bot 1 (seat 2)
- t1032 died bot 2 (seat 1) lives left 1
- t1032 kill bot 4 (seat 3) → bot 2 (seat 1)
- t1199 died bot 4 (seat 3) lives left 2
- t1199 kill bot 2 (seat 1) → bot 4 (seat 3)

## Match 2  seed 316139956  ended tick 1200

7/shield P2 6 (k0 s0 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0) | 0/shield P4 6 (k0 s0 L3 d0) | 6/shield P1 10 (k0 s3 L2 d1)

m2 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 7 | -38.58 |
| 1 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 9 | -39.08 |
| 2 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -44.58 |
| 3 | 6 net 6 free | shield | P1 | 10 | 0 | 3 | 2 | 1 | 1 | 3 | True | 3 | 7.93 |

Highlights:
- t293 died bot 6 (seat 3) lives left 2 (own_bomb)
- t935 star bot 6 (seat 3)
- t1012 star bot 6 (seat 3)
- t1058 star bot 6 (seat 3)
