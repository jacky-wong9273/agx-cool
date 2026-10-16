# Round 1940 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.190e-04. entropy 0.0083.

Partition: 3 2 1 4 / 5 7 0 6

PPO: 0:-0.068 1:-0.096 2:-0.097 3:-0.009 4:-0.086 5:0.004 6:-0.026 7:-0.162

Reward terms, mean per network seat: dense +2.50, taken_out -13.66, place -12.50, idle -5.69, star_denied -0.66, total -30.01, idle windows 11.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 285311794  ended tick 1200

3/cloak P1 10 (k2 s0 L2 d1) | 2/pierce P3 6 (k0 s0 L3 d0) | 1/boost P2 9 (k1 s1 L2 d1) | 4/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 11 | 6.88 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 12 | -46.25 |
| 2 | 1 net 1 locked | boost | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 0 | False | 2 | 1.23 |
| 3 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 16 | -70.23 |

Highlights:
- t164 star bot 1 (seat 2)
- t464 died bot 3 (seat 0) lives left 2
- t464 kill bot 1 (seat 2) → bot 3 (seat 0)
- t1192 died bot 1 (seat 2) lives left 2
- t1192 kill bot 3 (seat 0) → bot 1 (seat 2)
- t1195 died bot 4 (seat 3) lives left 2
- t1195 kill bot 3 (seat 0) → bot 4 (seat 3)

## Match 2  seed 430103548  ended tick 1200

5/shield P1 17 (k1 s4 L3 d0) | 7/shield P2 11 (k1 s2 L2 d1) | 0/shield P4 4 (k0 s0 L2 d1) | 6/pierce P3 7 (k1 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 2 | True | 5 | 57.50 |
| 1 | 7 net 7 free | shield | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 3 | True | 7 | -18.51 |
| 2 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 16 | -116.66 |
| 3 | 6 net 6 free | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 22 | -54.00 |

Highlights:
- t312 died bot 0 (seat 2) lives left 2
- t312 kill bot 5 (seat 0) → bot 0 (seat 2)
- t646 star bot 5 (seat 0)
- t681 star bot 5 (seat 0)
- t705 star bot 5 (seat 0)
- t791 star bot 7 (seat 1)
- t803 star bot 7 (seat 1)
- t832 star bot 5 (seat 0)
- t953 died bot 7 (seat 1) lives left 2
- t953 kill bot 6 (seat 3) → bot 7 (seat 1)
- t1168 died bot 6 (seat 3) lives left 2
- t1168 kill bot 7 (seat 1) → bot 6 (seat 3)
