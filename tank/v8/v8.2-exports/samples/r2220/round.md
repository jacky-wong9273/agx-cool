# Round 2220 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.950e-04. entropy 0.0080.

Partition: 3 0 4 6 / 7 5 1 2

PPO: 0:-0.005 1:-0.035 2:-0.086 3:-0.003 4:-0.058 5:0.049 6:-0.257 7:-0.087

Reward terms, mean per network seat: dense +0.44, taken_out -12.83, place -12.50, idle -5.88, star_denied -0.19, total -30.96, idle windows 11.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1027078984  ended tick 1200

3/cloak P4 5 (k1 s0 L1 d2) | 0/shield P1 10 (k2 s0 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 6/shield P2 8 (k0 s1 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 9 | -127.48 |
| 1 | 0 net 0 locked | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 10 | 10.39 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 9 | -45.25 |
| 3 | 6 net 6 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 5 | -1.50 |

Highlights:
- t530 star bot 6 (seat 3)
- t531 died bot 0 (seat 1) lives left 2
- t531 kill bot 3 (seat 0) → bot 0 (seat 1)
- t625 died bot 3 (seat 0) lives left 2
- t625 kill bot 0 (seat 1) → bot 3 (seat 0)
- t821 died bot 3 (seat 0) lives left 1
- t821 kill bot 0 (seat 1) → bot 3 (seat 0)

## Match 2  seed 415329880  ended tick 1200

7/shield P4 4 (k0 s0 L2 d1) | 5/shield P2 6 (k0 s0 L3 d0) | 1/boost P1 8 (k0 s1 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 0 | False | 4 | -64.80 |
| 1 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -32.25 |
| 2 | 1 net 1 locked | boost | P1 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 15 | 43.50 |
| 3 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 18 | -30.25 |

Highlights:
- t512 star bot 1 (seat 2)
- t1189 died bot 7 (seat 0) lives left 2 (own_bomb)
