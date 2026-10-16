# Round 4040 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.837e-04. entropy 0.0064.

Partition: 1 6 4 0 / 5 7 3 2

PPO: 0:0.067 1:0.038 2:0.077 3:-0.082 4:-0.068 5:-0.015 6:-0.114 7:0.188

Reward terms, mean per network seat: dense +0.38, taken_out -3.17, place -12.50, idle -6.19, star_denied -0.19, total -21.67, idle windows 12.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 876288803  ended tick 1200

1/boost P1 6 (k0 s0 L3 d0) | 6/shield P2 6 (k0 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 0/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 13 | -19.00 |
| 1 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 12 | -19.00 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 22 | -24.00 |
| 3 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 10 | -18.50 |

Highlights: none recorded.

## Match 2  seed 390810890  ended tick 1200

5/shield P3 6 (k0 s1 L2 d1) | 7/shield P4 6 (k0 s0 L3 d0) | 3/cloak P1 9 (k1 s0 L3 d0) | 2/pierce P2 8 (k0 s1 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 7 | -68.59 |
| 1 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 8 | -64.50 |
| 2 | 3 net 3 locked | cloak | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 13 | 45.50 |
| 3 | 2 net 2 locked | pierce | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 14 | -5.25 |

Highlights:
- t350 star bot 2 (seat 3)
- t851 star bot 5 (seat 0)
- t854 died bot 5 (seat 0) lives left 2
- t854 kill bot 3 (seat 2) → bot 5 (seat 0)
