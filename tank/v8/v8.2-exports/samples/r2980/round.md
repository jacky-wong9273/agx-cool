# Round 2980 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.169e-04. entropy 0.0073.

Partition: 4 7 2 0 / 3 1 5 6

PPO: 0:-0.024 1:-0.058 2:0.025 3:0.025 4:-0.057 5:-0.121 6:-0.248 7:-0.069

Reward terms, mean per network seat: dense +2.62, taken_out -20.43, place -12.50, idle -4.12, star_denied -1.03, total -35.46, idle windows 8.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 449588553  ended tick 1200

4/shield P4 4 (k0 s0 L2 d1) | 7/cloak P2 8 (k0 s2 L2 d1) | 2/pierce P1 15 (k3 s1 L2 d1) | 0/shield P3 7 (k1 s0 L2 d1)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 1 | -107.22 |
| 1 | 7 net 7 free | cloak | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 16 | -52.26 |
| 2 | 2 net 2 locked | pierce | P1 | 15 | 3 | 1 | 2 | 1 | 0 | 2 | True | 2 | 43.38 |
| 3 | 0 net 0 locked | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 1 | -62.43 |

Highlights:
- t174 star bot 2 (seat 2)
- t247 died bot 7 (seat 1) lives left 2
- t247 kill bot 2 (seat 2) → bot 7 (seat 1)
- t364 died bot 4 (seat 0) lives left 2
- t364 kill bot 2 (seat 2) → bot 4 (seat 0)
- t918 died bot 0 (seat 3) lives left 2
- t918 kill bot 2 (seat 2) → bot 0 (seat 3)
- t1032 died bot 2 (seat 2) lives left 2
- t1032 kill bot 0 (seat 3) → bot 2 (seat 2)
- t1199 star bot 7 (seat 1)
- t1200 star bot 7 (seat 1)

## Match 2  seed 325678982  ended tick 1200

3/cloak P1 22 (k0 s8 L3 d0) | 1/boost P2 6 (k0 s0 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1)

m2 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 22 | 0 | 8 | 3 | 0 | 0 | 3 | True | 1 | 65.50 |
| 1 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 9 | -27.00 |
| 2 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 20 | -33.00 |
| 3 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 16 | -110.62 |

Highlights:
- t204 star bot 3 (seat 0)
- t398 star bot 3 (seat 0)
- t400 star bot 3 (seat 0)
- t478 star bot 3 (seat 0)
- t554 star bot 3 (seat 0)
- t554 died bot 6 (seat 3) lives left 2 (own_bomb)
- t679 star bot 3 (seat 0)
- t703 star bot 3 (seat 0)
- t822 star bot 3 (seat 0)
