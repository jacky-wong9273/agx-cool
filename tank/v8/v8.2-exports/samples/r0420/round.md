# Round 420 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.961e-04. entropy 0.0096.

Partition: 6 3 5 4 / 0 2 7 1

PPO: 0:-0.179 1:0.033 2:-0.050 3:-0.079 4:-0.330 5:0.066 6:-0.043 7:-0.092

Reward terms, mean per network seat: dense +0.75, taken_out -27.70, place -12.50, idle -4.94, star_denied -0.28, total -44.67, idle windows 9.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1050632547  ended tick 1200

6/shield P1 16 (k2 s2 L3 d0) | 3/cloak P2 6 (k0 s0 L3 d0) | 5/shield P4 2 (k0 s0 L1 d2) | 4/shield P3 4 (k0 s1 L1 d2)

m1 tally  kills=2 deaths=4 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 16 | 2 | 2 | 3 | 0 | 0 | 1 | True | 4 | 56.75 |
| 1 | 3 net 3 locked | cloak | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 5 | -3.75 |
| 2 | 5 net 5 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 11 | -144.81 |
| 3 | 4 net 4 free | shield | P3 | 4 | 0 | 1 | 1 | 2 | 2 | 3 | True | 10 | -101.58 |

Highlights:
- t331 died bot 5 (seat 2) lives left 2
- t331 kill bot 6 (seat 0) → bot 5 (seat 2)
- t466 died bot 4 (seat 3) lives left 2 (own_bomb)
- t732 died bot 5 (seat 2) lives left 1
- t732 kill bot 6 (seat 0) → bot 5 (seat 2)
- t883 star bot 6 (seat 0)
- t900 star bot 6 (seat 0)
- t912 star bot 4 (seat 3)
- t1030 died bot 4 (seat 3) lives left 1 (own_bomb)

## Match 2  seed 146614724  ended tick 1200

0/shield P4 4 (k0 s0 L2 d1) | 2/pierce P2 6 (k0 s0 L3 d0) | 7/cloak P3 5 (k1 s0 L1 d2) | 1/boost P1 12 (k2 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 6 | -103.82 |
| 1 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -12.50 |
| 2 | 7 net 7 free | cloak | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 2 | True | 8 | -97.13 |
| 3 | 1 net 1 locked | boost | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 11 | 49.50 |

Highlights:
- t426 died bot 7 (seat 2) lives left 2
- t426 kill bot 1 (seat 3) → bot 7 (seat 2)
- t548 died bot 0 (seat 0) lives left 2
- t548 kill bot 7 (seat 2) → bot 0 (seat 0)
- t1077 died bot 7 (seat 2) lives left 1
- t1077 kill bot 1 (seat 3) → bot 7 (seat 2)
