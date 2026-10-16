# Round 940 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.806e-04. entropy 0.0092.

Partition: 7 0 2 1 / 5 6 4 3

PPO: 0:-0.143 1:0.066 2:-0.052 3:-0.032 4:-0.138 5:0.036 6:-0.137 7:0.435

Reward terms, mean per network seat: dense +0.31, taken_out -8.78, place -12.50, idle -5.69, star_denied -0.19, total -26.84, idle windows 11.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 959835776  ended tick 1200

7/shield P2 8 (k0 s2 L2 d1) | 0/shield P3 6 (k0 s0 L3 d0) | 2/pierce P1 9 (k1 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 2 | True | 5 | -44.09 |
| 1 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 9 | -56.00 |
| 2 | 2 net 2 locked | pierce | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 4 | 49.50 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 9 | -56.00 |

Highlights:
- t359 died bot 7 (seat 0) lives left 2
- t359 kill bot 2 (seat 2) → bot 7 (seat 0)
- t545 star bot 7 (seat 0)
- t550 star bot 7 (seat 0)

## Match 2  seed 113102117  ended tick 1200

5/shield P1 9 (k1 s0 L3 d0) | 6/shield P2 6 (k0 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 7 | 49.50 |
| 1 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 21 | -31.00 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -28.00 |
| 3 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 21 | -98.67 |

Highlights:
- t829 died bot 3 (seat 3) lives left 2
- t829 kill bot 5 (seat 0) → bot 3 (seat 3)
