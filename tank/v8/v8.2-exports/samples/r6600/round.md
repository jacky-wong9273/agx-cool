# Round 6600 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.333e-04. entropy 0.0041.

Partition: 7 0 3 1 / 2 6 4 5

PPO: 0:-0.053 1:-0.073 2:-0.037 3:0.005 4:0.189 5:0.011 6:1.063 7:-0.115

Reward terms, mean per network seat: dense +9.06, taken_out -32.31, place -12.50, idle -3.88, star_denied -3.09, total -42.72, idle windows 7.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 416425525  ended tick 1200

7/shield P3 9 (k1 s0 L3 d0) | 0/shield P2 20 (k0 s8 L2 d1) | 3/cloak P1 28 (k2 s10 L1 d2) | 1/boost P4 8 (k2 s0 L1 d2)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 15 | -49.00 |
| 1 | 0 net 0 locked | shield | P2 | 20 | 0 | 8 | 2 | 1 | 0 | 1 | True | 3 | -29.58 |
| 2 | 3 net 3 locked | cloak | P1 | 28 | 2 | 10 | 1 | 2 | 0 | 0 | False | 3 | 32.44 |
| 3 | 1 net 1 locked | boost | P4 | 8 | 2 | 0 | 1 | 2 | 0 | 3 | True | 15 | -117.11 |

Highlights:
- t288 star bot 3 (seat 2)
- t392 died bot 1 (seat 3) lives left 2
- t392 kill bot 3 (seat 2) → bot 1 (seat 3)
- t413 star bot 0 (seat 1)
- t424 star bot 0 (seat 1)
- t447 star bot 3 (seat 2)
- t453 star bot 0 (seat 1)
- t524 died bot 0 (seat 1) lives left 2
- t524 kill bot 7 (seat 0) → bot 0 (seat 1)
- t563 star bot 3 (seat 2)
- t609 star bot 3 (seat 2)
- t610 died bot 3 (seat 2) lives left 2
- t610 kill bot 1 (seat 3) → bot 3 (seat 2)
- t613 star bot 0 (seat 1)
- t1142 died bot 1 (seat 3) lives left 1
- t1142 kill bot 3 (seat 2) → bot 1 (seat 3)
- t1191 died bot 3 (seat 2) lives left 1
- t1191 kill bot 1 (seat 3) → bot 3 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 693613574  ended tick 1200

2/pierce P1 30 (k2 s9 L3 d0) | 6/shield P2 12 (k0 s5 L1 d2) | 4/shield P3 9 (k1 s0 L3 d0) | 5/shield P4 4 (k0 s1 L1 d2)

m2 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 30 | 2 | 9 | 3 | 0 | 0 | 2 | True | 4 | 70.00 |
| 1 | 6 net 6 free | shield | P2 | 12 | 0 | 5 | 1 | 2 | 0 | 2 | True | 3 | -62.41 |
| 2 | 4 net 4 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 6 | -44.75 |
| 3 | 5 net 5 free | shield | P4 | 4 | 0 | 1 | 1 | 2 | 1 | 1 | True | 13 | -141.34 |

Highlights:
- t198 died bot 5 (seat 3) lives left 2 (own_bomb)
- t200 star bot 6 (seat 1)
- t231 star bot 6 (seat 1)
- t305 star bot 2 (seat 0)
- t319 died bot 6 (seat 1) lives left 2
- t319 kill bot 2 (seat 0) → bot 6 (seat 1)
- t431 star bot 5 (seat 3)
- t501 star bot 6 (seat 1)
- t570 star bot 6 (seat 1)
- t637 star bot 2 (seat 0)
- t666 star bot 2 (seat 0)
- t906 died bot 5 (seat 3) lives left 1
- t906 kill bot 4 (seat 2) → bot 5 (seat 3)
- t939 died bot 6 (seat 1) lives left 1
- t939 kill bot 2 (seat 0) → bot 6 (seat 1)
- later star pickups omitted (kept the first 8)
