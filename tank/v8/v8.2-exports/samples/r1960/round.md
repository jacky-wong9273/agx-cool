# Round 1960 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.174e-04. entropy 0.0082.

Partition: 7 4 2 3 / 5 0 6 1

PPO: 0:-0.125 1:-0.032 2:-0.060 3:-0.091 4:-0.234 5:-0.004 6:3.927 7:0.157

Reward terms, mean per network seat: dense +0.88, taken_out -45.27, place -12.50, idle -6.31, star_denied -0.09, total -63.30, idle windows 12.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 193829687  ended tick 1200

7/shield P4 6 (k0 s0 L3 d0) | 4/shield P1 10 (k2 s0 L2 d1) | 2/pierce P3 6 (k0 s1 L2 d1) | 3/cloak P2 6 (k2 s0 L0 d3)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 18 | -69.25 |
| 1 | 4 net 4 free | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 8 | 18.06 |
| 2 | 2 net 2 locked | pierce | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 4 | -60.37 |
| 3 | 3 net 3 locked | cloak | P2 | 6 | 2 | 0 | 0 | 3 | 1 | 0 | False | 15 | -84.75 |

Highlights:
- t262 star bot 2 (seat 2)
- t534 died bot 3 (seat 3) lives left 2
- t534 kill bot 4 (seat 1) → bot 3 (seat 3)
- t712 died bot 4 (seat 1) lives left 2
- t712 kill bot 3 (seat 3) → bot 4 (seat 1)
- t722 died bot 3 (seat 3) lives left 1
- t722 kill bot 4 (seat 1) → bot 3 (seat 3)
- t963 died bot 2 (seat 2) lives left 2
- t963 kill bot 3 (seat 3) → bot 2 (seat 2)
- t1111 died bot 3 (seat 3) lives left 0 (own_bomb)

## Match 2  seed 656571376  ended tick 1200

5/shield P2 9 (k1 s0 L3 d0) | 0/shield P1 13 (k3 s0 L2 d1) | 6/pierce P4 0 (k0 s0 L0 d3) | 1/boost P3 2 (k0 s0 L1 d2)

m2 tally  kills=4 deaths=6 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 17 | -6.50 |
| 1 | 0 net 0 locked | shield | P1 | 13 | 3 | 0 | 2 | 1 | 1 | 1 | True | 19 | 4.72 |
| 2 | 6 net 6 free | pierce | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 4 | -201.61 |
| 3 | 1 net 1 locked | boost | P3 | 2 | 0 | 0 | 1 | 2 | 1 | 3 | True | 16 | -106.72 |

Highlights:
- t201 died bot 6 (seat 2) lives left 2
- t201 kill bot 0 (seat 1) → bot 6 (seat 2)
- t293 died bot 6 (seat 2) lives left 1
- t293 kill bot 0 (seat 1) → bot 6 (seat 2)
- t377 died bot 6 (seat 2) lives left 0
- t377 kill bot 0 (seat 1) → bot 6 (seat 2)
- t412 died bot 0 (seat 1) lives left 2 (own_bomb)
- t543 died bot 1 (seat 3) lives left 2
- t543 kill bot 5 (seat 0) → bot 1 (seat 3)
- t995 died bot 1 (seat 3) lives left 1 (own_bomb)
