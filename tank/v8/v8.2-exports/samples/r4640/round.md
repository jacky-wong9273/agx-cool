# Round 4640 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.009e-04. entropy 0.0058.

Partition: 5 0 2 7 / 6 3 4 1

PPO: 0:-0.023 1:-0.126 2:-0.133 3:-0.011 4:0.000 5:-0.740 6:-0.099 7:0.055

Reward terms, mean per network seat: dense +2.31, taken_out -15.13, place -12.50, idle -4.31, star_denied -0.84, total -30.47, idle windows 8.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 984199911  ended tick 1200

5/shield P1 10 (k0 s2 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1) | 7/shield P2 9 (k1 s1 L2 d1)

m1 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 1 | 52.75 |
| 1 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 12 | -47.25 |
| 2 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 10 | -100.44 |
| 3 | 7 net 7 free | shield | P2 | 9 | 1 | 1 | 2 | 1 | 1 | 2 | True | 4 | -25.27 |

Highlights:
- t663 star bot 5 (seat 0)
- t702 star bot 5 (seat 0)
- t712 died bot 2 (seat 2) lives left 2
- t712 kill bot 7 (seat 3) → bot 2 (seat 2)
- t846 died bot 7 (seat 3) lives left 2 (own_bomb)
- t979 star bot 7 (seat 3)

## Match 2  seed 747276986  ended tick 1200

6/boost P4 6 (k0 s0 L3 d0) | 3/cloak P1 16 (k0 s6 L2 d1) | 4/shield P3 7 (k1 s0 L2 d1) | 1/boost P2 9 (k1 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 16 | -69.50 |
| 1 | 3 net 3 locked | cloak | P1 | 16 | 0 | 6 | 2 | 1 | 0 | 3 | True | 2 | 40.24 |
| 2 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 14 | -90.83 |
| 3 | 1 net 1 locked | boost | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 10 | -3.50 |

Highlights:
- t349 died bot 4 (seat 2) lives left 2
- t349 kill bot 1 (seat 3) → bot 4 (seat 2)
- t401 star bot 3 (seat 1)
- t713 star bot 3 (seat 1)
- t775 star bot 3 (seat 1)
- t888 star bot 3 (seat 1)
- t957 died bot 3 (seat 1) lives left 2
- t957 kill bot 4 (seat 2) → bot 3 (seat 1)
- t1147 star bot 3 (seat 1)
- t1150 star bot 3 (seat 1)
