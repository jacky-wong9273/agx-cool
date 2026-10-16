# Round 7800 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.033e-04. entropy 0.0030.

Partition: 6 4 5 7 / 1 0 2 3

PPO: 0:-0.117 1:-0.035 2:-0.018 3:0.007 4:0.202 5:0.009 6:0.078 7:0.078

Reward terms, mean per network seat: dense +2.88, taken_out -9.30, place -12.50, idle -3.94, star_denied -0.94, total -23.80, idle windows 7.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 507304909  ended tick 1200

6/shield P1 21 (k1 s7 L2 d1) | 4/shield P4 4 (k0 s0 L2 d1) | 5/shield P2 11 (k1 s1 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 21 | 1 | 7 | 2 | 1 | 0 | 2 | True | 2 | 26.74 |
| 1 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 16 | -89.12 |
| 2 | 5 net 5 free | shield | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 7 | -1.25 |
| 3 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 7 | -46.00 |

Highlights:
- t371 star bot 6 (seat 0)
- t409 star bot 6 (seat 0)
- t483 star bot 6 (seat 0)
- t497 star bot 6 (seat 0)
- t518 star bot 6 (seat 0)
- t587 died bot 6 (seat 0) lives left 2
- t587 kill bot 5 (seat 2) → bot 6 (seat 0)
- t599 star bot 5 (seat 2)
- t691 star bot 6 (seat 0)
- t800 star bot 6 (seat 0)
- t982 died bot 4 (seat 1) lives left 2
- t982 kill bot 6 (seat 0) → bot 4 (seat 1)

## Match 2  seed 1005497059  ended tick 1200

1/boost P2 6 (k0 s0 L3 d0) | 0/shield P1 16 (k2 s2 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0) | 3/cloak P4 2 (k0 s0 L1 d2)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 8 | -25.00 |
| 1 | 0 net 0 locked | shield | P1 | 16 | 2 | 2 | 3 | 0 | 0 | 3 | True | 3 | 58.00 |
| 2 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 17 | -29.00 |
| 3 | 3 net 3 locked | cloak | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 3 | -84.80 |

Highlights:
- t131 star bot 0 (seat 1)
- t155 star bot 0 (seat 1)
- t1021 died bot 3 (seat 3) lives left 2
- t1021 kill bot 0 (seat 1) → bot 3 (seat 3)
- t1147 died bot 3 (seat 3) lives left 1
- t1147 kill bot 0 (seat 1) → bot 3 (seat 3)
