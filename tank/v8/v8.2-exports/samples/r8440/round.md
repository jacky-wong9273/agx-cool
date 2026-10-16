# Round 8440 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.530e-04. entropy 0.0024.

Partition: 2 5 6 1 / 7 3 4 0

PPO: 0:-0.077 1:0.219 2:0.110 3:0.099 4:0.005 5:-0.054 6:0.029 7:-0.031

Reward terms, mean per network seat: dense +2.31, taken_out -41.78, place -12.50, idle -3.31, star_denied -0.25, total -55.53, idle windows 6.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 668548616  ended tick 1200

2/pierce P1 13 (k3 s0 L2 d1) | 5/shield P2 8 (k0 s1 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 3 (k1 s0 L0 d3)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 3 | True | 14 | 5.26 |
| 1 | 5 net 5 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 2 | 1.00 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 13 | -46.75 |
| 3 | 1 net 1 locked | boost | P4 | 3 | 1 | 0 | 0 | 3 | 0 | 0 | False | 2 | -201.71 |

Highlights:
- t86 died bot 1 (seat 3) lives left 2
- t86 kill bot 2 (seat 0) → bot 1 (seat 3)
- t179 died bot 1 (seat 3) lives left 1
- t179 kill bot 2 (seat 0) → bot 1 (seat 3)
- t297 died bot 2 (seat 0) lives left 2
- t297 kill bot 1 (seat 3) → bot 2 (seat 0)
- t378 died bot 1 (seat 3) lives left 0
- t378 kill bot 2 (seat 0) → bot 1 (seat 3)
- t494 star bot 5 (seat 1)

## Match 2  seed 869268865  ended tick 1200

7/shield P3 6 (k0 s1 L2 d1) | 3/cloak P4 2 (k0 s1 L0 d3) | 4/shield P1 13 (k3 s0 L2 d1) | 0/shield P2 12 (k2 s0 L3 d0)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 3 | -81.95 |
| 1 | 3 net 3 locked | cloak | P4 | 2 | 0 | 1 | 0 | 3 | 0 | 0 | False | 2 | -170.76 |
| 2 | 4 net 4 free | shield | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 0 | False | 12 | 48.64 |
| 3 | 0 net 0 locked | shield | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 5 | 2.00 |

Highlights:
- t237 died bot 3 (seat 1) lives left 2
- t237 kill bot 4 (seat 2) → bot 3 (seat 1)
- t470 died bot 7 (seat 0) lives left 2
- t470 kill bot 0 (seat 3) → bot 7 (seat 0)
- t538 star bot 3 (seat 1)
- t627 star bot 7 (seat 0)
- t647 died bot 3 (seat 1) lives left 1
- t647 kill bot 4 (seat 2) → bot 3 (seat 1)
- t842 died bot 3 (seat 1) lives left 0
- t842 kill bot 4 (seat 2) → bot 3 (seat 1)
- t1175 died bot 4 (seat 2) lives left 2
- t1175 kill bot 0 (seat 3) → bot 4 (seat 2)
