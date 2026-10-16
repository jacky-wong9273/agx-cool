# Round 5040 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.444e-04. entropy 0.0055.

Partition: 3 2 5 4 / 0 1 7 6

PPO: 0:0.018 1:-0.067 2:-0.090 3:0.029 4:-0.354 5:0.085 6:0.016 7:-0.063

Reward terms, mean per network seat: dense +6.44, taken_out -8.27, place -12.50, idle -5.06, star_denied -2.34, total -21.74, idle windows 10.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1062678673  ended tick 1200

3/cloak P1 32 (k0 s13 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1) | 5/shield P3 6 (k0 s0 L3 d0) | 4/shield P2 9 (k1 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 32 | 0 | 13 | 3 | 0 | 0 | 3 | True | 4 | 74.00 |
| 1 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 7 | -87.76 |
| 2 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -55.75 |
| 3 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 15 | -8.25 |

Highlights:
- t249 star bot 3 (seat 0)
- t250 star bot 3 (seat 0)
- t302 star bot 3 (seat 0)
- t350 star bot 3 (seat 0)
- t441 star bot 3 (seat 0)
- t502 star bot 3 (seat 0)
- t550 star bot 3 (seat 0)
- t671 star bot 3 (seat 0)
- t953 died bot 2 (seat 1) lives left 2
- t953 kill bot 4 (seat 3) → bot 2 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 629465922  ended tick 1200

0/shield P1 19 (k1 s6 L2 d1) | 1/boost P3 8 (k0 s1 L3 d0) | 7/shield P4 6 (k0 s0 L3 d0) | 6/shield P2 17 (k1 s5 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 19 | 1 | 6 | 2 | 1 | 0 | 1 | True | 2 | 14.31 |
| 1 | 1 net 1 locked | boost | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 9 | -45.25 |
| 2 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 18 | -72.00 |
| 3 | 6 net 6 free | shield | P2 | 17 | 1 | 5 | 2 | 1 | 0 | 0 | False | 3 | 6.79 |

Highlights:
- t263 died bot 0 (seat 0) lives left 2
- t263 kill bot 6 (seat 3) → bot 0 (seat 0)
- t284 star bot 6 (seat 3)
- t358 star bot 0 (seat 0)
- t400 star bot 0 (seat 0)
- t509 star bot 0 (seat 0)
- t578 star bot 0 (seat 0)
- t636 star bot 0 (seat 0)
- t672 star bot 1 (seat 1)
- t773 star bot 6 (seat 3)
- t1190 died bot 6 (seat 3) lives left 2
- t1190 kill bot 0 (seat 0) → bot 6 (seat 3)
- later star pickups omitted (kept the first 8)
