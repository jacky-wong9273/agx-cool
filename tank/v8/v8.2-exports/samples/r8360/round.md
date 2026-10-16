# Round 8360 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.584e-04. entropy 0.0025.

Partition: 3 6 4 5 / 1 0 7 2

PPO: 0:0.121 1:-0.015 2:-0.091 3:0.011 4:-0.280 5:0.133 6:-0.021 7:-0.051

Reward terms, mean per network seat: dense +0.75, taken_out +0.00, place -12.50, idle -7.81, star_denied -0.47, total -20.03, idle windows 15.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 890351566  ended tick 1200

3/cloak P2 6 (k0 s0 L3 d0) | 6/shield P1 8 (k0 s1 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 5/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -45.58 |
| 1 | 6 net 6 free | shield | P1 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 16 | 43.50 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -44.58 |
| 3 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 16 | -42.08 |

Highlights:
- t959 star bot 6 (seat 1)

## Match 2  seed 218289535  ended tick 1200

1/boost P2 6 (k0 s0 L3 d0) | 0/shield P1 14 (k0 s4 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 18 | -44.33 |
| 1 | 0 net 0 locked | shield | P1 | 14 | 0 | 4 | 3 | 0 | 0 | 1 | True | 4 | 55.00 |
| 2 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 9 | -38.83 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 16 | -43.33 |

Highlights:
- t575 star bot 0 (seat 1)
- t598 star bot 0 (seat 1)
- t600 star bot 0 (seat 1)
- t619 star bot 0 (seat 1)
