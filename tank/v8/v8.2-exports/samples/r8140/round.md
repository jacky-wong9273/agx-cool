# Round 8140 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.747e-04. entropy 0.0027.

Partition: 4 3 6 2 / 5 1 7 0

PPO: 0:0.042 1:-0.110 2:-0.059 3:-0.052 4:-0.074 5:0.164 6:0.027 7:0.062

Reward terms, mean per network seat: dense +1.12, taken_out -22.46, place -12.50, idle -4.88, star_denied -0.16, total -38.87, idle windows 9.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 715629062  ended tick 1200

4/shield P3 9 (k1 s0 L3 d0) | 3/cloak P4 0 (k0 s0 L0 d3) | 6/shield P2 10 (k2 s1 L1 d2) | 2/pierce P1 12 (k2 s0 L3 d0)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 22 | -49.25 |
| 1 | 3 net 3 locked | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 8 | -185.75 |
| 2 | 6 net 6 free | shield | P2 | 10 | 2 | 1 | 1 | 2 | 0 | 3 | True | 5 | -49.86 |
| 3 | 2 net 2 locked | pierce | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 11 | 48.75 |

Highlights:
- t313 died bot 3 (seat 1) lives left 2
- t313 kill bot 2 (seat 3) → bot 3 (seat 1)
- t539 died bot 3 (seat 1) lives left 1
- t539 kill bot 6 (seat 2) → bot 3 (seat 1)
- t570 died bot 6 (seat 2) lives left 2
- t570 kill bot 2 (seat 3) → bot 6 (seat 2)
- t668 died bot 3 (seat 1) lives left 0
- t668 kill bot 6 (seat 2) → bot 3 (seat 1)
- t900 star bot 6 (seat 2)
- t1023 died bot 6 (seat 2) lives left 1
- t1023 kill bot 4 (seat 0) → bot 6 (seat 2)

## Match 2  seed 423608905  ended tick 1200

5/shield P2 6 (k0 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 7/shield P3 6 (k0 s0 L3 d0) | 0/shield P1 11 (k1 s1 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 4 | -22.75 |
| 1 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 22 | -83.34 |
| 2 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 4 | -22.75 |
| 3 | 0 net 0 locked | shield | P1 | 11 | 1 | 1 | 3 | 0 | 0 | 3 | True | 2 | 54.00 |

Highlights:
- t200 star bot 0 (seat 3)
- t1085 died bot 1 (seat 1) lives left 2
- t1085 kill bot 0 (seat 3) → bot 1 (seat 1)
