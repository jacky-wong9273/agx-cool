# Round 3960 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.945e-04. entropy 0.0064.

Partition: 2 5 7 1 / 3 4 0 6

PPO: 0:0.072 1:0.062 2:-0.015 3:0.060 4:-0.060 5:-0.033 6:-0.092 7:0.017

Reward terms, mean per network seat: dense +1.31, taken_out -21.37, place -12.50, idle -4.81, star_denied -0.19, total -37.55, idle windows 9.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 396675812  ended tick 1200

2/pierce P3 4 (k0 s0 L2 d1) | 5/shield P2 8 (k0 s1 L3 d0) | 7/shield P1 12 (k2 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 5 | -88.32 |
| 1 | 5 net 5 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 6 | -2.00 |
| 2 | 7 net 7 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 6 | 52.25 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 22 | -89.26 |

Highlights:
- t212 star bot 5 (seat 1)
- t691 died bot 2 (seat 0) lives left 2
- t691 kill bot 7 (seat 2) → bot 2 (seat 0)
- t832 died bot 1 (seat 3) lives left 2
- t832 kill bot 7 (seat 2) → bot 1 (seat 3)

## Match 2  seed 848866596  ended tick 1200

3/cloak P4 4 (k0 s0 L2 d1) | 4/shield P3 5 (k1 s0 L1 d2) | 0/shield P1 12 (k2 s1 L2 d1) | 6/shield P2 10 (k2 s0 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 9 | -94.54 |
| 1 | 4 net 4 free | shield | P3 | 5 | 1 | 0 | 1 | 2 | 0 | 3 | True | 19 | -100.84 |
| 2 | 0 net 0 locked | shield | P1 | 12 | 2 | 1 | 2 | 1 | 0 | 2 | True | 2 | 28.28 |
| 3 | 6 net 6 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 8 | -6.01 |

Highlights:
- t652 died bot 4 (seat 1) lives left 2
- t652 kill bot 6 (seat 3) → bot 4 (seat 1)
- t807 died bot 3 (seat 0) lives left 2
- t807 kill bot 0 (seat 2) → bot 3 (seat 0)
- t828 died bot 0 (seat 2) lives left 2
- t828 kill bot 4 (seat 1) → bot 0 (seat 2)
- t999 died bot 4 (seat 1) lives left 1
- t999 kill bot 6 (seat 3) → bot 4 (seat 1)
- t1137 died bot 6 (seat 3) lives left 2
- t1137 kill bot 0 (seat 2) → bot 6 (seat 3)
- t1142 star bot 0 (seat 2)
