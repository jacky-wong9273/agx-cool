# Round 4620 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.037e-04. entropy 0.0058.

Partition: 0 3 1 4 / 6 2 7 5

PPO: 0:-0.009 1:-0.062 2:-0.046 3:0.044 4:-0.221 5:0.387 6:0.079 7:-0.068

Reward terms, mean per network seat: dense -0.12, taken_out -10.30, place -12.50, idle -7.88, star_denied +0.00, total -30.80, idle windows 15.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 208539553  ended tick 1200

0/shield P1 6 (k0 s0 L3 d0) | 3/cloak P2 6 (k0 s0 L3 d0) | 1/boost P3 6 (k0 s0 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 8 | -18.00 |
| 1 | 3 net 3 locked | cloak | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -24.50 |
| 2 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 7 | -16.00 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 22 | -24.50 |

Highlights: none recorded.

## Match 2  seed 949223841  ended tick 1200

6/boost P4 4 (k0 s0 L2 d1) | 2/pierce P3 6 (k0 s0 L3 d0) | 7/shield P1 9 (k1 s0 L3 d0) | 5/shield P2 7 (k1 s0 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 14 | -112.57 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -52.50 |
| 2 | 7 net 7 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 16 | 45.00 |
| 3 | 5 net 5 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 11 | -43.33 |

Highlights:
- t360 died bot 6 (seat 0) lives left 2
- t360 kill bot 5 (seat 3) → bot 6 (seat 0)
- t532 died bot 5 (seat 3) lives left 2
- t532 kill bot 7 (seat 2) → bot 5 (seat 3)
