# Round 5680 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.547e-04. entropy 0.0049.

Partition: 5 4 7 6 / 1 2 0 3

PPO: 0:-0.069 1:0.014 2:0.055 3:-0.036 4:-0.051 5:-0.145 6:-0.082 7:-0.291

Reward terms, mean per network seat: dense +0.69, taken_out -14.42, place -12.50, idle -7.38, star_denied -0.09, total -33.70, idle windows 14.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 610442607  ended tick 1200

5/shield P2 9 (k1 s0 L3 d0) | 4/shield P4 2 (k0 s0 L1 d2) | 7/cloak P3 9 (k1 s0 L3 d0) | 6/shield P1 9 (k1 s1 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 2 | -18.75 |
| 1 | 4 net 4 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 2 | -132.83 |
| 2 | 7 net 7 free | cloak | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 14 | -24.25 |
| 3 | 6 net 6 free | shield | P1 | 9 | 1 | 1 | 2 | 1 | 0 | 3 | True | 5 | 4.24 |

Highlights:
- t194 died bot 4 (seat 1) lives left 2
- t194 kill bot 5 (seat 0) → bot 4 (seat 1)
- t208 died bot 6 (seat 3) lives left 2
- t208 kill bot 7 (seat 2) → bot 6 (seat 3)
- t495 star bot 6 (seat 3)
- t920 died bot 4 (seat 1) lives left 1
- t920 kill bot 6 (seat 3) → bot 4 (seat 1)

## Match 2  seed 395270394  ended tick 1200

1/boost P1 6 (k0 s0 L3 d0) | 2/pierce P2 6 (k0 s0 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0) | 3/cloak P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -24.50 |
| 1 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -24.00 |
| 2 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -25.00 |
| 3 | 3 net 3 locked | cloak | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -24.50 |

Highlights: none recorded.
