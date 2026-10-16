# Round 8420 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.543e-04. entropy 0.0024.

Partition: 0 7 4 2 / 5 3 1 6

PPO: 0:0.056 1:-0.023 2:0.034 3:-0.046 4:-0.507 5:0.648 6:-0.063 7:0.036

Reward terms, mean per network seat: dense +4.88, taken_out -13.66, place -12.50, idle -6.56, star_denied -1.50, total -29.35, idle windows 13.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 56160353  ended tick 1200

0/shield P2 6 (k0 s0 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 4/shield P1 9 (k1 s0 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -32.00 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 5 | -23.00 |
| 2 | 4 net 4 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 20 | 43.00 |
| 3 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 15 | -84.77 |

Highlights:
- t1016 died bot 2 (seat 3) lives left 2
- t1016 kill bot 4 (seat 2) → bot 2 (seat 3)

## Match 2  seed 24806595  ended tick 1200

5/shield P4 2 (k0 s0 L1 d2) | 3/cloak P1 30 (k2 s10 L2 d1) | 1/boost P3 10 (k2 s0 L2 d1) | 6/shield P2 19 (k1 s6 L2 d1)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 21 | -107.49 |
| 1 | 3 net 3 locked | cloak | P1 | 30 | 2 | 10 | 2 | 1 | 0 | 0 | False | 5 | 68.51 |
| 2 | 1 net 1 locked | boost | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 13 | -70.74 |
| 3 | 6 net 6 free | shield | P2 | 19 | 1 | 6 | 2 | 1 | 0 | 1 | True | 2 | -28.28 |

Highlights:
- t241 star bot 6 (seat 3)
- t253 star bot 6 (seat 3)
- t300 star bot 6 (seat 3)
- t400 star bot 6 (seat 3)
- t490 star bot 6 (seat 3)
- t505 star bot 6 (seat 3)
- t579 died bot 6 (seat 3) lives left 2
- t579 kill bot 1 (seat 2) → bot 6 (seat 3)
- t674 star bot 3 (seat 1)
- t700 star bot 3 (seat 1)
- t835 died bot 5 (seat 0) lives left 2
- t835 kill bot 3 (seat 1) → bot 5 (seat 0)
- t865 died bot 1 (seat 2) lives left 2
- t865 kill bot 6 (seat 3) → bot 1 (seat 2)
- t1161 died bot 5 (seat 0) lives left 1
- t1161 kill bot 3 (seat 1) → bot 5 (seat 0)
- t1179 died bot 3 (seat 1) lives left 2
- t1179 kill bot 1 (seat 2) → bot 3 (seat 1)
- later star pickups omitted (kept the first 8)
