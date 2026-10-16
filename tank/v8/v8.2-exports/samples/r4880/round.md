# Round 4880 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.670e-04. entropy 0.0056.

Partition: 5 6 7 3 / 0 4 2 1

PPO: 0:0.003 1:-0.029 2:-0.011 3:-0.079 4:0.162 5:0.169 6:0.188 7:0.040

Reward terms, mean per network seat: dense -0.25, taken_out -8.00, place -12.50, idle -6.94, star_denied -0.09, total -27.78, idle windows 13.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 798308518  ended tick 1200

5/shield P2 6 (k0 s0 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 7/shield P4 6 (k0 s0 L3 d0) | 3/cloak P1 8 (k0 s1 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 17 | -43.08 |
| 1 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -45.58 |
| 2 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -43.58 |
| 3 | 3 net 3 locked | cloak | P1 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 2 | 50.00 |

Highlights:
- t329 star bot 3 (seat 3)

## Match 2  seed 413518678  ended tick 1200

0/shield P1 9 (k1 s0 L3 d0) | 4/shield P3 4 (k0 s0 L2 d1) | 2/pierce P4 4 (k0 s0 L2 d1) | 1/boost P2 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 4 | 49.50 |
| 1 | 4 net 4 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 14 | -99.51 |
| 2 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 15 | -81.99 |
| 3 | 1 net 1 locked | boost | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -8.00 |

Highlights:
- t459 died bot 4 (seat 1) lives left 2 (own_bomb)
- t896 died bot 2 (seat 2) lives left 2
- t896 kill bot 0 (seat 0) → bot 2 (seat 2)
