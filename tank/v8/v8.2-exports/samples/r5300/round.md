# Round 5300 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.077e-04. entropy 0.0052.

Partition: 3 2 7 5 / 0 4 6 1

PPO: 0:-0.073 1:-0.044 2:-0.012 3:0.021 4:-0.313 5:-0.203 6:-0.143 7:-0.493

Reward terms, mean per network seat: dense +0.31, taken_out -11.98, place -12.50, idle -7.12, star_denied -0.38, total -31.67, idle windows 14.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 129669586  ended tick 1200

3/cloak P4 4 (k0 s0 L2 d1) | 2/pierce P3 6 (k0 s0 L3 d0) | 7/shield P1 12 (k0 s4 L2 d1) | 5/shield P2 9 (k1 s0 L3 d0)

m1 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 9 | -114.78 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -53.50 |
| 2 | 7 net 7 free | shield | P1 | 12 | 0 | 4 | 2 | 1 | 0 | 1 | True | 7 | 25.23 |
| 3 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 18 | -8.00 |

Highlights:
- t150 died bot 3 (seat 0) lives left 2 (own_bomb)
- t339 star bot 7 (seat 2)
- t396 star bot 7 (seat 2)
- t400 star bot 7 (seat 2)
- t827 died bot 7 (seat 2) lives left 2
- t827 kill bot 5 (seat 3) → bot 7 (seat 2)
- t933 star bot 7 (seat 2)

## Match 2  seed 377318667  ended tick 1200

0/shield P1 6 (k0 s0 L3 d0) | 4/shield P2 6 (k0 s0 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 13 | -3.17 |
| 1 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 13 | -3.17 |
| 2 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 19 | -92.32 |
| 3 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 11 | -3.67 |

Highlights:
- t924 died bot 6 (seat 2) lives left 2 (own_bomb)
