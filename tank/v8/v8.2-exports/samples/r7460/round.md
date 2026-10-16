# Round 7460 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.359e-04. entropy 0.0033.

Partition: 3 0 7 5 / 1 6 4 2

PPO: 0:-0.134 1:0.019 2:-0.002 3:0.032 4:0.037 5:0.007 6:0.287 7:0.066

Reward terms, mean per network seat: dense +6.44, taken_out -19.71, place -12.50, idle -2.94, star_denied -2.16, total -30.86, idle windows 5.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 37993166  ended tick 1200

3/cloak P4 7 (k1 s0 L2 d1) | 0/shield P2 21 (k1 s6 L3 d0) | 7/shield P3 8 (k0 s2 L2 d1) | 5/shield P1 29 (k1 s11 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 4 | -83.86 |
| 1 | 0 net 0 locked | shield | P2 | 21 | 1 | 6 | 3 | 0 | 0 | 1 | True | 2 | 9.75 |
| 2 | 7 net 7 free | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 3 | -62.81 |
| 3 | 5 net 5 free | shield | P1 | 29 | 1 | 11 | 2 | 1 | 0 | 3 | True | 3 | 28.19 |

Highlights:
- t186 star bot 5 (seat 3)
- t234 star bot 5 (seat 3)
- t258 star bot 5 (seat 3)
- t300 star bot 0 (seat 1)
- t375 star bot 7 (seat 2)
- t427 star bot 5 (seat 3)
- t448 died bot 5 (seat 3) lives left 2
- t448 kill bot 3 (seat 0) → bot 5 (seat 3)
- t563 star bot 5 (seat 3)
- t574 star bot 5 (seat 3)
- t960 died bot 7 (seat 2) lives left 2
- t960 kill bot 5 (seat 3) → bot 7 (seat 2)
- t967 died bot 3 (seat 0) lives left 2
- t967 kill bot 0 (seat 1) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 636909417  ended tick 1200

1/boost P1 10 (k2 s0 L2 d1) | 6/shield P2 9 (k1 s1 L2 d1) | 4/shield P3 8 (k0 s2 L2 d1) | 2/pierce P4 8 (k0 s1 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 4 | 17.62 |
| 1 | 6 net 6 free | shield | P2 | 9 | 1 | 1 | 2 | 1 | 0 | 2 | True | 4 | -40.10 |
| 2 | 4 net 4 free | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 12 | -48.45 |
| 3 | 2 net 2 locked | pierce | P4 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 15 | -67.25 |

Highlights:
- t482 died bot 6 (seat 1) lives left 2
- t482 kill bot 1 (seat 0) → bot 6 (seat 1)
- t671 died bot 1 (seat 0) lives left 2
- t671 kill bot 6 (seat 1) → bot 1 (seat 0)
- t787 star bot 2 (seat 3)
- t907 star bot 4 (seat 2)
- t970 star bot 4 (seat 2)
- t1152 died bot 4 (seat 2) lives left 2
- t1152 kill bot 1 (seat 0) → bot 4 (seat 2)
- t1194 star bot 6 (seat 1)
