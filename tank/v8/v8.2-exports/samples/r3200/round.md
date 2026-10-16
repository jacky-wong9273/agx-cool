# Round 3200 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.912e-04. entropy 0.0071.

Partition: 5 0 4 3 / 2 7 6 1

PPO: 0:0.044 1:-0.108 2:-0.031 3:-0.026 4:-0.063 5:-0.088 6:-0.109 7:0.211

Reward terms, mean per network seat: dense -0.12, taken_out -24.06, place -12.50, idle -5.38, star_denied +0.00, total -42.06, idle windows 10.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 462227773  ended tick 1200

5/shield P3 4 (k0 s0 L2 d1) | 0/shield P1 6 (k0 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1) | 3/cloak P2 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=2 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 5 | -80.11 |
| 1 | 0 net 0 locked | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | 17.00 |
| 2 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 10 | -73.39 |
| 3 | 3 net 3 locked | cloak | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 13 | 17.50 |

Highlights:
- t849 died bot 5 (seat 0) lives left 2 (own_bomb)
- t1000 died bot 4 (seat 2) lives left 2 (own_bomb)

## Match 2  seed 58809841  ended tick 1200

2/pierce P1 18 (k4 s0 L3 d0) | 7/cloak P3 4 (k0 s0 L2 d1) | 6/shield P2 6 (k0 s0 L3 d0) | 1/boost P4 0 (k0 s0 L0 d3)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P1 | 18 | 4 | 0 | 3 | 0 | 0 | 1 | True | 15 | 53.50 |
| 1 | 7 net 7 free | cloak | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 12 | -70.52 |
| 2 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 9 | -4.50 |
| 3 | 1 net 1 locked | boost | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 7 | -195.97 |

Highlights:
- t242 died bot 1 (seat 3) lives left 2
- t242 kill bot 2 (seat 0) → bot 1 (seat 3)
- t368 died bot 1 (seat 3) lives left 1
- t368 kill bot 2 (seat 0) → bot 1 (seat 3)
- t543 died bot 1 (seat 3) lives left 0
- t543 kill bot 2 (seat 0) → bot 1 (seat 3)
- t904 died bot 7 (seat 1) lives left 2
- t904 kill bot 2 (seat 0) → bot 7 (seat 1)
