# Round 2620 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.561e-04. entropy 0.0076.

Partition: 4 7 5 0 / 6 3 2 1

PPO: 0:-0.031 1:-0.160 2:-0.143 3:-0.148 4:-0.048 5:-0.669 6:-0.062 7:-0.180

Reward terms, mean per network seat: dense +2.19, taken_out -14.04, place -12.50, idle -5.75, star_denied -0.66, total -30.76, idle windows 11.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 183533678  ended tick 1200

4/shield P4 6 (k0 s0 L3 d0) | 7/shield P1 7 (k1 s0 L2 d1) | 5/shield P2 7 (k1 s0 L2 d1) | 0/shield P3 7 (k1 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 19 | -69.50 |
| 1 | 7 net 7 free | shield | P1 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 5 | -29.12 |
| 2 | 5 net 5 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 13 | -13.39 |
| 3 | 0 net 0 locked | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 8 | -32.15 |

Highlights:
- t705 died bot 0 (seat 3) lives left 2
- t705 kill bot 7 (seat 1) → bot 0 (seat 3)
- t729 died bot 7 (seat 1) lives left 2
- t729 kill bot 5 (seat 2) → bot 7 (seat 1)
- t1064 died bot 5 (seat 2) lives left 2
- t1064 kill bot 0 (seat 3) → bot 5 (seat 2)

## Match 2  seed 39519430  ended tick 1200

6/cloak P4 4 (k0 s0 L2 d1) | 3/cloak P1 23 (k1 s7 L3 d0) | 2/pierce P2 6 (k0 s0 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 7 | -103.44 |
| 1 | 3 net 3 locked | cloak | P1 | 23 | 1 | 7 | 3 | 0 | 0 | 1 | True | 1 | 65.50 |
| 2 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 19 | -31.75 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 20 | -32.25 |

Highlights:
- t596 died bot 6 (seat 0) lives left 2
- t596 kill bot 3 (seat 1) → bot 6 (seat 0)
- t918 star bot 3 (seat 1)
- t973 star bot 3 (seat 1)
- t1018 star bot 3 (seat 1)
- t1096 star bot 3 (seat 1)
- t1106 star bot 3 (seat 1)
- t1163 star bot 3 (seat 1)
- t1200 star bot 3 (seat 1)
