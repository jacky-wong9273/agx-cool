# Round 2300 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.876e-04. entropy 0.0079.

Partition: 4 1 3 0 / 7 6 2 5

PPO: 0:0.009 1:-0.033 2:0.138 3:-0.044 4:-0.049 5:0.213 6:-0.039 7:-0.641

Reward terms, mean per network seat: dense +1.69, taken_out -28.40, place -12.50, idle -4.81, star_denied -0.44, total -44.46, idle windows 9.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 84421225  ended tick 1200

4/shield P3 8 (k0 s2 L2 d1) | 1/boost P1 13 (k3 s0 L2 d1) | 3/cloak P4 0 (k0 s0 L0 d3) | 0/shield P2 9 (k1 s0 L3 d0)

m1 tally  kills=4 deaths=5 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 5 | -61.86 |
| 1 | 1 net 1 locked | boost | P1 | 13 | 3 | 0 | 2 | 1 | 0 | 1 | True | 3 | 9.47 |
| 2 | 3 net 3 locked | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | False | 11 | -181.14 |
| 3 | 0 net 0 locked | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 6 | -1.50 |

Highlights:
- t217 star bot 4 (seat 0)
- t295 died bot 1 (seat 1) lives left 2
- t295 kill bot 0 (seat 3) → bot 1 (seat 1)
- t351 died bot 3 (seat 2) lives left 2
- t351 kill bot 1 (seat 1) → bot 3 (seat 2)
- t600 died bot 3 (seat 2) lives left 1
- t600 kill bot 1 (seat 1) → bot 3 (seat 2)
- t749 died bot 3 (seat 2) lives left 0 (own_bomb)
- t915 died bot 4 (seat 0) lives left 2
- t915 kill bot 1 (seat 1) → bot 4 (seat 0)
- t1117 star bot 4 (seat 0)

## Match 2  seed 334384610  ended tick 1200

7/shield P2 8 (k0 s2 L2 d1) | 6/shield P4 7 (k1 s0 L2 d1) | 2/pierce P1 9 (k1 s0 L3 d0) | 5/pierce P3 8 (k0 s1 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 14 | -22.26 |
| 1 | 6 net 6 free | shield | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 16 | -99.65 |
| 2 | 2 net 2 locked | pierce | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 16 | 43.75 |
| 3 | 5 net 5 free | pierce | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 6 | -42.50 |

Highlights:
- t149 star bot 7 (seat 0)
- t150 star bot 7 (seat 0)
- t193 star bot 5 (seat 3)
- t707 died bot 6 (seat 1) lives left 2
- t707 kill bot 2 (seat 2) → bot 6 (seat 1)
- t991 died bot 7 (seat 0) lives left 2
- t991 kill bot 6 (seat 1) → bot 7 (seat 0)
