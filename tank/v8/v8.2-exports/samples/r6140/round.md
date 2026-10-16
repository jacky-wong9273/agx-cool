# Round 6140 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.923e-04. entropy 0.0045.

Partition: 4 5 0 6 / 2 1 3 7

PPO: 0:-0.047 1:-0.069 2:0.113 3:-0.008 4:0.058 5:0.085 6:0.010 7:-0.308

Reward terms, mean per network seat: dense +2.50, taken_out -13.99, place -12.50, idle -7.75, star_denied -0.84, total -32.58, idle windows 15.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 928211558  ended tick 1200

4/shield P2 6 (k0 s1 L2 d1) | 5/shield P1 9 (k1 s0 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0) | 6/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 20 | -54.05 |
| 1 | 5 net 5 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 23 | 41.25 |
| 2 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -61.25 |
| 3 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -61.75 |

Highlights:
- t195 star bot 4 (seat 0)
- t317 died bot 4 (seat 0) lives left 2
- t317 kill bot 5 (seat 1) → bot 4 (seat 0)

## Match 2  seed 920743986  ended tick 1200

2/pierce P3 6 (k0 s1 L2 d1) | 1/boost P4 6 (k0 s0 L3 d0) | 3/cloak P1 21 (k1 s7 L2 d1) | 7/shield P2 9 (k1 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 2 | True | 4 | -91.46 |
| 1 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 16 | -70.00 |
| 2 | 3 net 3 locked | cloak | P1 | 21 | 1 | 7 | 2 | 1 | 0 | 3 | True | 3 | 43.60 |
| 3 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 14 | -7.00 |

Highlights:
- t175 star bot 2 (seat 0)
- t183 died bot 2 (seat 0) lives left 2
- t183 kill bot 3 (seat 2) → bot 2 (seat 0)
- t254 star bot 3 (seat 2)
- t281 star bot 3 (seat 2)
- t296 star bot 3 (seat 2)
- t626 star bot 3 (seat 2)
- t671 star bot 3 (seat 2)
- t943 died bot 3 (seat 2) lives left 2
- t943 kill bot 7 (seat 3) → bot 3 (seat 2)
- t1119 star bot 3 (seat 2)
- t1163 star bot 3 (seat 2)
