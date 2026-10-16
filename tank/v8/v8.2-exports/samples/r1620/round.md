# Round 1620 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.430e-04. entropy 0.0085.

Partition: 1 7 6 3 / 4 0 5 2

PPO: 0:-0.051 1:-0.053 2:-0.036 3:-0.008 4:-0.078 5:-0.731 6:-0.202 7:0.995

Reward terms, mean per network seat: dense +1.25, taken_out -21.29, place -12.50, idle -4.75, star_denied -0.66, total -37.95, idle windows 9.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 127612886  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 7/shield P4 5 (k1 s0 L1 d2) | 6/shield P2 9 (k1 s0 L3 d0) | 3/cloak P1 13 (k1 s3 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 13 | -48.25 |
| 1 | 7 net 7 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 2 | True | 9 | -114.23 |
| 2 | 6 net 6 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 18 | -7.75 |
| 3 | 3 net 3 locked | cloak | P1 | 13 | 1 | 3 | 2 | 1 | 0 | 2 | True | 4 | 21.52 |

Highlights:
- t604 died bot 7 (seat 1) lives left 2
- t604 kill bot 6 (seat 2) → bot 7 (seat 1)
- t681 died bot 3 (seat 3) lives left 2
- t681 kill bot 7 (seat 1) → bot 3 (seat 3)
- t847 star bot 3 (seat 3)
- t850 star bot 3 (seat 3)
- t876 star bot 3 (seat 3)
- t1066 died bot 7 (seat 1) lives left 1
- t1066 kill bot 3 (seat 3) → bot 7 (seat 1)

## Match 2  seed 718248261  ended tick 1200

4/cloak P4 0 (k0 s0 L0 d3) | 0/shield P3 4 (k0 s0 L2 d1) | 5/shield P1 14 (k0 s4 L3 d0) | 2/pierce P2 9 (k1 s0 L3 d0)

m2 tally  kills=1 deaths=4 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 3 | 0 | False | 14 | -138.38 |
| 1 | 0 net 0 locked | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 9 | -70.99 |
| 2 | 5 net 5 free | shield | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 1 | True | 4 | 55.00 |
| 3 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 5 | -0.50 |

Highlights:
- t212 star bot 5 (seat 2)
- t261 star bot 5 (seat 2)
- t300 star bot 5 (seat 2)
- t406 star bot 5 (seat 2)
- t562 died bot 4 (seat 0) lives left 2 (own_bomb)
- t895 died bot 4 (seat 0) lives left 1 (own_bomb)
- t896 died bot 0 (seat 1) lives left 2
- t896 kill bot 2 (seat 3) → bot 0 (seat 1)
- t1146 died bot 4 (seat 0) lives left 0 (own_bomb)
