# Round 4220 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.592e-04. entropy 0.0062.

Partition: 7 6 3 0 / 5 2 4 1

PPO: 0:-0.044 1:0.060 2:-0.129 3:-0.002 4:-0.070 5:-0.099 6:-0.468 7:-0.073

Reward terms, mean per network seat: dense -0.69, taken_out -12.83, place -12.50, idle -6.62, star_denied +0.00, total -32.64, idle windows 13.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 438106260  ended tick 1200

7/shield P2 6 (k0 s0 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1) | 0/shield P1 7 (k1 s0 L2 d1)

m1 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 6 | -24.00 |
| 1 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 17 | -29.50 |
| 2 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 6 | -79.42 |
| 3 | 0 net 0 locked | shield | P1 | 7 | 1 | 0 | 2 | 1 | 1 | 1 | True | 6 | 0.95 |

Highlights:
- t219 died bot 0 (seat 3) lives left 2 (own_bomb)
- t1021 died bot 3 (seat 2) lives left 2
- t1021 kill bot 0 (seat 3) → bot 3 (seat 2)

## Match 2  seed 26510653  ended tick 1200

5/shield P1 6 (k0 s0 L3 d0) | 2/pierce P2 6 (k0 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 17 | -5.17 |
| 1 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 15 | -4.17 |
| 2 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 1 | True | 15 | -111.18 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -8.67 |

Highlights:
- t453 died bot 4 (seat 2) lives left 2 (own_bomb)
