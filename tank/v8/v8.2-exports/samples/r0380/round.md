# Round 380 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.968e-04. entropy 0.0097.

Partition: 5 3 4 1 / 7 0 6 2

PPO: 0:-0.012 1:-0.198 2:-0.031 3:-0.070 4:-0.037 5:0.565 6:-0.133 7:-0.056

Reward terms, mean per network seat: dense +2.25, taken_out -22.83, place -12.50, idle -5.81, star_denied -0.94, total -39.83, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 640380184  ended tick 1200

5/shield P2 9 (k1 s0 L3 d0) | 3/cloak P3 8 (k0 s2 L2 d1) | 4/shield P1 17 (k1 s5 L2 d1) | 1/boost P4 6 (k0 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 9 | -4.25 |
| 1 | 3 net 3 locked | cloak | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 6 | -68.36 |
| 2 | 4 net 4 free | shield | P1 | 17 | 1 | 5 | 2 | 1 | 0 | 1 | True | 4 | 16.36 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -72.25 |

Highlights:
- t194 star bot 3 (seat 1)
- t217 star bot 3 (seat 1)
- t304 star bot 4 (seat 2)
- t429 star bot 4 (seat 2)
- t436 died bot 4 (seat 2) lives left 2
- t436 kill bot 5 (seat 0) → bot 4 (seat 2)
- t830 died bot 3 (seat 1) lives left 2
- t830 kill bot 4 (seat 2) → bot 3 (seat 1)
- t1080 star bot 4 (seat 2)
- t1129 star bot 4 (seat 2)
- t1151 star bot 4 (seat 2)

## Match 2  seed 587957943  ended tick 1200

7/shield P3 6 (k0 s0 L3 d0) | 0/shield P1 11 (k1 s1 L3 d0) | 6/shield P4 2 (k0 s0 L1 d2) | 2/pierce P2 9 (k1 s2 L1 d2)

m2 tally  kills=2 deaths=4 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -51.25 |
| 1 | 0 net 0 locked | shield | P1 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 15 | 45.50 |
| 2 | 6 net 6 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 15 | -123.29 |
| 3 | 2 net 2 locked | pierce | P2 | 9 | 1 | 2 | 1 | 2 | 2 | 2 | True | 4 | -61.09 |

Highlights:
- t161 died bot 6 (seat 2) lives left 2
- t161 kill bot 0 (seat 1) → bot 6 (seat 2)
- t177 star bot 0 (seat 1)
- t443 died bot 2 (seat 3) lives left 2 (own_bomb)
- t748 star bot 2 (seat 3)
- t750 star bot 2 (seat 3)
- t931 died bot 2 (seat 3) lives left 1 (own_bomb)
- t1152 died bot 6 (seat 2) lives left 1
- t1152 kill bot 2 (seat 3) → bot 6 (seat 2)
