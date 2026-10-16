# Round 7940 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.910e-04. entropy 0.0029.

Partition: 2 4 1 5 / 0 6 7 3

PPO: 0:0.096 1:-0.062 2:-0.081 3:0.007 4:-0.010 5:-0.043 6:0.054 7:-0.016

Reward terms, mean per network seat: dense +3.44, taken_out -16.05, place -12.50, idle -4.81, star_denied -1.03, total -30.96, idle windows 9.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 604108117  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1) | 1/boost P1 12 (k2 s0 L3 d0) | 5/shield P2 12 (k0 s4 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 18 | -50.00 |
| 1 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 21 | -84.45 |
| 2 | 1 net 1 locked | boost | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 20 | 44.50 |
| 3 | 5 net 5 free | shield | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 1 | -35.96 |

Highlights:
- t235 star bot 5 (seat 3)
- t274 star bot 5 (seat 3)
- t298 star bot 5 (seat 3)
- t409 star bot 5 (seat 3)
- t424 died bot 5 (seat 3) lives left 2
- t424 kill bot 1 (seat 2) → bot 5 (seat 3)
- t1074 died bot 4 (seat 1) lives left 2
- t1074 kill bot 1 (seat 2) → bot 4 (seat 1)

## Match 2  seed 507779910  ended tick 1200

0/shield P4 4 (k0 s1 L1 d2) | 6/shield P2 12 (k0 s4 L2 d1) | 7/shield P1 14 (k2 s1 L3 d0) | 3/cloak P3 11 (k1 s1 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P4 | 4 | 0 | 1 | 1 | 2 | 0 | 0 | False | 4 | -100.25 |
| 1 | 6 net 6 free | shield | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 2 | -35.51 |
| 2 | 7 net 7 free | shield | P1 | 14 | 2 | 1 | 3 | 0 | 0 | 3 | True | 8 | 52.50 |
| 3 | 3 net 3 locked | cloak | P3 | 11 | 1 | 1 | 3 | 0 | 0 | 2 | True | 3 | -38.50 |

Highlights:
- t64 star bot 3 (seat 3)
- t300 star bot 7 (seat 2)
- t306 star bot 6 (seat 1)
- t400 star bot 6 (seat 1)
- t450 star bot 6 (seat 1)
- t485 died bot 6 (seat 1) lives left 2
- t485 kill bot 7 (seat 2) → bot 6 (seat 1)
- t693 died bot 0 (seat 0) lives left 2
- t693 kill bot 3 (seat 3) → bot 0 (seat 0)
- t809 star bot 0 (seat 0)
- t922 star bot 6 (seat 1)
- t1176 died bot 0 (seat 0) lives left 1
- t1176 kill bot 7 (seat 2) → bot 0 (seat 0)
