# Round 500 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.945e-04. entropy 0.0096.

Partition: 7 3 0 5 / 4 2 1 6

PPO: 0:-0.042 1:0.013 2:-0.039 3:-0.040 4:-0.406 5:-0.063 6:-0.046 7:0.062

Reward terms, mean per network seat: dense +1.62, taken_out -27.56, place -12.50, idle -5.00, star_denied -0.38, total -43.81, idle windows 10.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 193926599  ended tick 1200

7/shield P1 14 (k0 s4 L3 d0) | 3/cloak P3 4 (k0 s0 L2 d1) | 0/shield P4 4 (k0 s0 L2 d1) | 5/shield P2 10 (k2 s0 L2 d1)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 2 | True | 8 | 53.50 |
| 1 | 3 net 3 locked | cloak | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 21 | -87.13 |
| 2 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 10 | -83.50 |
| 3 | 5 net 5 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 1 | 3 | True | 7 | -20.71 |

Highlights:
- t267 star bot 7 (seat 0)
- t312 star bot 7 (seat 0)
- t336 star bot 7 (seat 0)
- t384 star bot 7 (seat 0)
- t851 died bot 0 (seat 2) lives left 2
- t851 kill bot 5 (seat 3) → bot 0 (seat 2)
- t876 died bot 3 (seat 1) lives left 2
- t876 kill bot 5 (seat 3) → bot 3 (seat 1)
- t942 died bot 5 (seat 3) lives left 2 (own_bomb)

## Match 2  seed 290735101  ended tick 1200

4/shield P1 18 (k4 s0 L3 d0) | 2/pierce P3 2 (k0 s0 L1 d2) | 1/boost P4 0 (k0 s0 L0 d3) | 6/shield P2 9 (k1 s0 L3 d0)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P1 | 18 | 4 | 0 | 3 | 0 | 0 | 1 | True | 9 | 56.50 |
| 1 | 2 net 2 locked | pierce | P3 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 10 | -95.94 |
| 2 | 1 net 1 locked | boost | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 6 | -170.66 |
| 3 | 6 net 6 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 9 | -2.50 |

Highlights:
- t370 died bot 1 (seat 2) lives left 2
- t370 kill bot 4 (seat 0) → bot 1 (seat 2)
- t583 died bot 2 (seat 1) lives left 2
- t583 kill bot 4 (seat 0) → bot 2 (seat 1)
- t721 died bot 1 (seat 2) lives left 1
- t721 kill bot 4 (seat 0) → bot 1 (seat 2)
- t812 died bot 1 (seat 2) lives left 0
- t812 kill bot 4 (seat 0) → bot 1 (seat 2)
- t1076 died bot 2 (seat 1) lives left 1
- t1076 kill bot 6 (seat 3) → bot 2 (seat 1)
