# Round 4540 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.149e-04. entropy 0.0059.

Partition: 5 6 3 7 / 2 4 1 0

PPO: 0:-0.115 1:-0.087 2:-0.158 3:0.019 4:0.070 5:-0.078 6:-0.126 7:-0.400

Reward terms, mean per network seat: dense +2.50, taken_out -20.17, place -12.50, idle -5.94, star_denied -0.75, total -36.85, idle windows 11.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 976250797  ended tick 1200

5/shield P4 6 (k0 s0 L3 d0) | 6/shield P3 8 (k0 s1 L3 d0) | 3/cloak P2 12 (k0 s6 L0 d3) | 7/cloak P1 17 (k3 s1 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 13 | -69.00 |
| 1 | 6 net 6 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 11 | -46.25 |
| 2 | 3 net 3 locked | cloak | P2 | 12 | 0 | 6 | 0 | 3 | 0 | 0 | False | 2 | -84.66 |
| 3 | 7 net 7 free | cloak | P1 | 17 | 3 | 1 | 3 | 0 | 0 | 1 | True | 4 | 55.75 |

Highlights:
- t103 star bot 6 (seat 1)
- t307 star bot 3 (seat 2)
- t362 star bot 7 (seat 3)
- t364 star bot 3 (seat 2)
- t402 star bot 3 (seat 2)
- t427 star bot 3 (seat 2)
- t460 died bot 3 (seat 2) lives left 2
- t460 kill bot 7 (seat 3) → bot 3 (seat 2)
- t605 star bot 3 (seat 2)
- t654 star bot 3 (seat 2)
- t663 died bot 3 (seat 2) lives left 1
- t663 kill bot 7 (seat 3) → bot 3 (seat 2)
- t1013 died bot 3 (seat 2) lives left 0
- t1013 kill bot 7 (seat 3) → bot 3 (seat 2)

## Match 2  seed 421536070  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1) | 1/boost P2 7 (k1 s0 L2 d1) | 0/shield P1 10 (k2 s0 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 21 | -51.50 |
| 1 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 18 | -112.37 |
| 2 | 1 net 1 locked | boost | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 20 | -25.80 |
| 3 | 0 net 0 locked | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 6 | 39.01 |

Highlights:
- t446 died bot 4 (seat 1) lives left 2
- t446 kill bot 0 (seat 3) → bot 4 (seat 1)
- t994 died bot 1 (seat 2) lives left 2
- t994 kill bot 0 (seat 3) → bot 1 (seat 2)
- t1054 died bot 0 (seat 3) lives left 2
- t1054 kill bot 1 (seat 2) → bot 0 (seat 3)
