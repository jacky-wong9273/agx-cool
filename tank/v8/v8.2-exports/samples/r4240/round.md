# Round 4240 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.565e-04. entropy 0.0062.

Partition: 4 3 5 7 / 6 1 0 2

PPO: 0:0.014 1:-0.033 2:-0.043 3:-0.004 4:-0.090 5:-0.008 6:-0.222 7:0.239

Reward terms, mean per network seat: dense +2.94, taken_out -35.80, place -12.50, idle -2.94, star_denied -1.12, total -49.43, idle windows 5.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 943663610  ended tick 1200

4/shield P4 2 (k0 s0 L1 d2) | 3/cloak P1 20 (k0 s7 L3 d0) | 5/shield P3 9 (k1 s0 L3 d0) | 7/pierce P2 12 (k0 s4 L2 d1)

m1 tally  kills=1 deaths=3 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 2 | 2 | True | 20 | -140.22 |
| 1 | 3 net 3 locked | cloak | P1 | 20 | 0 | 7 | 3 | 0 | 0 | 2 | True | 3 | 61.00 |
| 2 | 5 net 5 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 4 | -42.75 |
| 3 | 7 net 7 free | pierce | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 2 | True | 0 | -22.21 |

Highlights:
- t150 star bot 7 (seat 3)
- t317 star bot 3 (seat 1)
- t332 died bot 4 (seat 0) lives left 2 (own_bomb)
- t370 star bot 3 (seat 1)
- t578 star bot 3 (seat 1)
- t648 star bot 3 (seat 1)
- t650 star bot 3 (seat 1)
- t833 died bot 7 (seat 3) lives left 2
- t833 kill bot 5 (seat 2) → bot 7 (seat 3)
- t932 star bot 7 (seat 3)
- t944 star bot 7 (seat 3)
- t957 died bot 4 (seat 0) lives left 1 (own_bomb)
- later star pickups omitted (kept the first 8)

## Match 2  seed 238691331  ended tick 1200

6/pierce P1 10 (k2 s0 L2 d1) | 1/boost P3 7 (k1 s1 L1 d2) | 0/shield P2 10 (k2 s0 L2 d1) | 2/pierce P4 2 (k0 s0 L1 d2)

m2 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | pierce | P1 | 10 | 2 | 0 | 2 | 1 | 1 | 1 | True | 2 | -17.39 |
| 1 | 1 net 1 locked | boost | P3 | 7 | 1 | 1 | 1 | 2 | 0 | 2 | True | 4 | -105.60 |
| 2 | 0 net 0 locked | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 8 | -12.81 |
| 3 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 6 | -115.43 |

Highlights:
- t143 star bot 1 (seat 1)
- t248 died bot 1 (seat 1) lives left 2
- t248 kill bot 6 (seat 0) → bot 1 (seat 1)
- t292 died bot 2 (seat 3) lives left 2
- t292 kill bot 0 (seat 2) → bot 2 (seat 3)
- t313 died bot 6 (seat 0) lives left 2 (own_bomb)
- t556 died bot 0 (seat 2) lives left 2
- t556 kill bot 1 (seat 1) → bot 0 (seat 2)
- t967 died bot 1 (seat 1) lives left 1
- t967 kill bot 0 (seat 2) → bot 1 (seat 1)
- t1156 died bot 2 (seat 3) lives left 1
- t1156 kill bot 6 (seat 0) → bot 2 (seat 3)
