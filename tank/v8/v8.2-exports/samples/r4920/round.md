# Round 4920 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.614e-04. entropy 0.0056.

Partition: 2 1 7 4 / 5 3 0 6

PPO: 0:0.066 1:-0.005 2:0.011 3:0.010 4:-0.236 5:0.013 6:0.478 7:-0.009

Reward terms, mean per network seat: dense +2.06, taken_out -5.44, place -12.50, idle -6.19, star_denied -0.84, total -22.91, idle windows 12.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 888904914  ended tick 1200

2/pierce P2 6 (k0 s0 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 7/shield P1 10 (k0 s2 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 18 | -42.83 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -45.83 |
| 2 | 7 net 7 free | shield | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 20 | 43.50 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 6 | -37.33 |

Highlights:
- t321 star bot 7 (seat 2)
- t359 star bot 7 (seat 2)

## Match 2  seed 830252286  ended tick 1200

5/shield P2 6 (k0 s0 L3 d0) | 3/cloak P1 23 (k1 s7 L3 d0) | 0/shield P4 4 (k0 s0 L2 d1) | 6/shield P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 6 | -25.25 |
| 1 | 3 net 3 locked | cloak | P1 | 23 | 1 | 7 | 3 | 0 | 0 | 3 | True | 0 | 67.00 |
| 2 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 7 | -110.74 |
| 3 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 18 | -31.75 |

Highlights:
- t207 star bot 3 (seat 1)
- t230 star bot 3 (seat 1)
- t362 star bot 3 (seat 1)
- t363 died bot 0 (seat 2) lives left 2
- t363 kill bot 3 (seat 1) → bot 0 (seat 2)
- t441 star bot 3 (seat 1)
- t523 star bot 3 (seat 1)
- t554 star bot 3 (seat 1)
- t1190 star bot 3 (seat 1)
