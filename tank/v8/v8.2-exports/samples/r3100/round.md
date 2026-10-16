# Round 3100 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.030e-04. entropy 0.0072.

Partition: 4 7 3 1 / 5 6 0 2

PPO: 0:-0.117 1:-0.022 2:-0.040 3:-0.038 4:-0.079 5:-0.005 6:-0.296 7:-0.581

Reward terms, mean per network seat: dense -0.12, taken_out -20.72, place -12.50, idle -5.62, star_denied -0.28, total -39.26, idle windows 11.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 137787611  ended tick 1200

4/shield P1 6 (k0 s0 L3 d0) | 7/cloak P2 6 (k0 s0 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 18 | -22.50 |
| 1 | 7 net 7 free | cloak | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 17 | -21.50 |
| 2 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 7 | -17.00 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 18 | -22.00 |

Highlights: none recorded.

## Match 2  seed 1016554888  ended tick 1200

5/shield P3 6 (k0 s2 L1 d2) | 6/shield P1 8 (k0 s1 L3 d0) | 0/shield P4 5 (k1 s0 L1 d2) | 2/pierce P2 7 (k1 s0 L2 d1)

m2 tally  kills=2 deaths=5 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 6 | 0 | 2 | 1 | 2 | 2 | 2 | True | 7 | -109.89 |
| 1 | 6 net 6 free | shield | P1 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 2 | 49.50 |
| 2 | 0 net 0 locked | shield | P4 | 5 | 1 | 0 | 1 | 2 | 1 | 0 | False | 2 | -112.41 |
| 3 | 2 net 2 locked | pierce | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 19 | -58.24 |

Highlights:
- t106 died bot 2 (seat 3) lives left 2
- t106 kill bot 0 (seat 2) → bot 2 (seat 3)
- t118 died bot 0 (seat 2) lives left 2
- t118 kill bot 2 (seat 3) → bot 0 (seat 2)
- t206 star bot 6 (seat 1)
- t422 died bot 5 (seat 0) lives left 2 (own_bomb)
- t867 died bot 5 (seat 0) lives left 1 (own_bomb)
- t1103 star bot 5 (seat 0)
- t1146 star bot 5 (seat 0)
- t1175 died bot 0 (seat 2) lives left 1 (own_bomb)
