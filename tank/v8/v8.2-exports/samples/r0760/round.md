# Round 760 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.873e-04. entropy 0.0093.

Partition: 1 5 7 0 / 3 6 2 4

PPO: 0:-0.047 1:0.048 2:-0.036 3:-0.059 4:0.025 5:0.064 6:0.395 7:-0.087

Reward terms, mean per network seat: dense +1.62, taken_out -23.63, place -12.50, idle -6.38, star_denied -0.66, total -41.53, idle windows 12.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 976517944  ended tick 1200

1/boost P4 4 (k0 s0 L2 d1) | 5/cloak P1 7 (k1 s0 L2 d1) | 7/shield P2 6 (k0 s0 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 17 | -102.23 |
| 1 | 5 net 5 free | cloak | P1 | 7 | 1 | 0 | 2 | 1 | 1 | 2 | True | 6 | 13.65 |
| 2 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 14 | -27.00 |
| 3 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 22 | -32.00 |

Highlights:
- t659 died bot 5 (seat 1) lives left 2 (own_bomb)
- t734 died bot 1 (seat 0) lives left 2
- t734 kill bot 5 (seat 1) → bot 1 (seat 0)

## Match 2  seed 740472311  ended tick 1200

3/cloak P3 6 (k0 s1 L2 d1) | 6/shield P4 5 (k1 s0 L1 d2) | 2/pierce P1 19 (k1 s6 L2 d1) | 4/shield P2 9 (k1 s0 L3 d0)

m2 tally  kills=3 deaths=4 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 2 | True | 9 | -85.76 |
| 1 | 6 net 6 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 1 | 3 | True | 9 | -124.69 |
| 2 | 2 net 2 locked | pierce | P1 | 19 | 1 | 6 | 2 | 1 | 0 | 2 | True | 2 | 36.02 |
| 3 | 4 net 4 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 23 | -10.25 |

Highlights:
- t165 star bot 3 (seat 0)
- t502 died bot 3 (seat 0) lives left 2
- t502 kill bot 2 (seat 2) → bot 3 (seat 0)
- t556 star bot 2 (seat 2)
- t589 died bot 6 (seat 1) lives left 2
- t589 kill bot 4 (seat 3) → bot 6 (seat 1)
- t856 died bot 2 (seat 2) lives left 2
- t856 kill bot 6 (seat 1) → bot 2 (seat 2)
- t921 died bot 6 (seat 1) lives left 1 (own_bomb)
- t968 star bot 2 (seat 2)
- t1016 star bot 2 (seat 2)
- t1070 star bot 2 (seat 2)
- t1102 star bot 2 (seat 2)
- t1195 star bot 2 (seat 2)
