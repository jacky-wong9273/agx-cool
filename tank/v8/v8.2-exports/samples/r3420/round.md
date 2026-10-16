# Round 3420 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.644e-04. entropy 0.0069.

Partition: 5 2 3 1 / 6 0 7 4

PPO: 0:-0.028 1:-0.091 2:-0.148 3:-0.076 4:-0.043 5:-0.051 6:-0.254 7:-0.210

Reward terms, mean per network seat: dense +1.75, taken_out -17.58, place -12.50, idle -5.81, star_denied -0.47, total -34.61, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 727601287  ended tick 1200

5/shield P3 4 (k0 s0 L2 d1) | 2/pierce P2 10 (k2 s0 L2 d1) | 3/cloak P1 14 (k0 s4 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 17 | -70.86 |
| 1 | 2 net 2 locked | pierce | P2 | 10 | 2 | 0 | 2 | 1 | 1 | 1 | True | 10 | -18.34 |
| 2 | 3 net 3 locked | cloak | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 3 | True | 8 | 54.00 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 16 | -90.80 |

Highlights:
- t556 star bot 3 (seat 2)
- t776 died bot 1 (seat 3) lives left 2
- t776 kill bot 2 (seat 1) → bot 1 (seat 3)
- t1008 died bot 2 (seat 1) lives left 2 (own_bomb)
- t1012 star bot 3 (seat 2)
- t1094 died bot 5 (seat 0) lives left 2
- t1094 kill bot 2 (seat 1) → bot 5 (seat 0)
- t1129 star bot 3 (seat 2)
- t1150 star bot 3 (seat 2)

## Match 2  seed 336706831  ended tick 1200

6/shield P1 15 (k3 s0 L3 d0) | 0/shield P4 0 (k0 s0 L0 d3) | 7/shield P2 8 (k0 s1 L3 d0) | 4/shield P3 7 (k1 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 15 | 3 | 0 | 3 | 0 | 0 | 3 | True | 20 | 48.75 |
| 1 | 0 net 0 locked | shield | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 9 | -135.39 |
| 2 | 7 net 7 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 3 | 0.00 |
| 3 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 10 | -64.27 |

Highlights:
- t530 died bot 0 (seat 1) lives left 2
- t530 kill bot 4 (seat 3) → bot 0 (seat 1)
- t847 died bot 0 (seat 1) lives left 1
- t847 kill bot 6 (seat 0) → bot 0 (seat 1)
- t945 died bot 4 (seat 3) lives left 2
- t945 kill bot 6 (seat 0) → bot 4 (seat 3)
- t1120 star bot 7 (seat 2)
- t1184 died bot 0 (seat 1) lives left 0
- t1184 kill bot 6 (seat 0) → bot 0 (seat 1)
