# Round 6640 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.283e-04. entropy 0.0040.

Partition: 2 1 3 7 / 6 0 5 4

PPO: 0:0.099 1:0.030 2:-0.006 3:-0.037 4:-0.003 5:0.388 6:0.015 7:-0.005

Reward terms, mean per network seat: dense +4.31, taken_out -9.85, place -12.50, idle -5.00, star_denied -1.59, total -24.63, idle windows 10.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 393386354  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0) | 3/cloak P1 10 (k0 s2 L3 d0) | 7/shield P2 8 (k0 s1 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -62.75 |
| 1 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -62.75 |
| 2 | 3 net 3 locked | cloak | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 11 | 47.75 |
| 3 | 7 net 7 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 8 | -2.50 |

Highlights:
- t1036 star bot 3 (seat 2)
- t1073 star bot 7 (seat 3)
- t1168 star bot 3 (seat 2)

## Match 2  seed 288328069  ended tick 1200

6/boost P3 14 (k0 s4 L3 d0) | 0/shield P2 14 (k0 s5 L2 d1) | 5/shield P4 6 (k0 s1 L2 d1) | 4/shield P1 20 (k2 s4 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | boost | P3 | 14 | 0 | 4 | 3 | 0 | 0 | 2 | True | 10 | -40.00 |
| 1 | 0 net 0 locked | shield | P2 | 14 | 0 | 5 | 2 | 1 | 0 | 2 | True | 3 | -37.44 |
| 2 | 5 net 5 free | shield | P4 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 0 | -99.83 |
| 3 | 4 net 4 free | shield | P1 | 20 | 2 | 4 | 3 | 0 | 0 | 1 | True | 0 | 60.50 |

Highlights:
- t156 star bot 6 (seat 0)
- t211 star bot 6 (seat 0)
- t294 star bot 0 (seat 1)
- t303 star bot 0 (seat 1)
- t354 star bot 0 (seat 1)
- t434 died bot 0 (seat 1) lives left 2
- t434 kill bot 4 (seat 3) → bot 0 (seat 1)
- t450 star bot 4 (seat 3)
- t585 died bot 5 (seat 2) lives left 2
- t585 kill bot 4 (seat 3) → bot 5 (seat 2)
- t649 star bot 4 (seat 3)
- t650 star bot 4 (seat 3)
- later star pickups omitted (kept the first 8)
