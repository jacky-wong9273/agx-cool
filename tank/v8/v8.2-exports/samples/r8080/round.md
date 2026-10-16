# Round 8080 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.794e-04. entropy 0.0027.

Partition: 2 3 1 4 / 0 7 5 6

PPO: 0:0.092 1:-0.048 2:0.049 3:-0.026 4:-0.116 5:-0.096 6:0.466 7:-0.282

Reward terms, mean per network seat: dense +2.00, taken_out -20.81, place -12.50, idle -3.88, star_denied -0.66, total -35.84, idle windows 7.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 478840999  ended tick 1200

2/pierce P2 6 (k0 s0 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1) | 1/boost P1 9 (k1 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 2 | -21.50 |
| 1 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 12 | -113.12 |
| 2 | 1 net 1 locked | boost | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 2 | 51.00 |
| 3 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 22 | -31.50 |

Highlights:
- t314 died bot 3 (seat 1) lives left 2
- t314 kill bot 1 (seat 2) → bot 3 (seat 1)

## Match 2  seed 329130324  ended tick 1200

0/shield P3 5 (k1 s0 L1 d2) | 7/shield P1 21 (k3 s4 L2 d1) | 5/shield P2 10 (k0 s3 L2 d1) | 6/boost P4 5 (k1 s0 L1 d2)

m2 tally  kills=5 deaths=6 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 6 | -96.29 |
| 1 | 7 net 7 free | shield | P1 | 21 | 3 | 4 | 2 | 1 | 0 | 3 | True | 5 | 47.70 |
| 2 | 5 net 5 free | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 2 | True | 5 | -31.67 |
| 3 | 6 net 6 free | boost | P4 | 5 | 1 | 0 | 1 | 2 | 1 | 3 | True | 8 | -91.34 |

Highlights:
- t208 star bot 5 (seat 2)
- t272 star bot 7 (seat 1)
- t350 star bot 7 (seat 1)
- t401 star bot 7 (seat 1)
- t666 died bot 0 (seat 0) lives left 2
- t666 kill bot 7 (seat 1) → bot 0 (seat 0)
- t724 died bot 5 (seat 2) lives left 2
- t724 kill bot 7 (seat 1) → bot 5 (seat 2)
- t770 died bot 6 (seat 3) lives left 2 (own_bomb)
- t857 star bot 5 (seat 2)
- t870 star bot 5 (seat 2)
- t1033 died bot 7 (seat 1) lives left 2
- t1033 kill bot 0 (seat 0) → bot 7 (seat 1)
- t1123 died bot 0 (seat 0) lives left 1
- t1123 kill bot 6 (seat 3) → bot 0 (seat 0)
- t1136 star bot 7 (seat 1)
- t1140 died bot 6 (seat 3) lives left 1
- t1140 kill bot 7 (seat 1) → bot 6 (seat 3)
