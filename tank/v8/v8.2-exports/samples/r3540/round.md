# Round 3540 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.493e-04. entropy 0.0068.

Partition: 3 7 1 5 / 0 6 4 2

PPO: 0:0.073 1:-0.001 2:-0.048 3:-0.058 4:0.018 5:-0.009 6:0.737 7:0.098

Reward terms, mean per network seat: dense +1.69, taken_out -12.31, place -12.50, idle -5.50, star_denied -0.47, total -29.10, idle windows 11.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 67035839  ended tick 1200

3/cloak P2 8 (k0 s2 L2 d1) | 7/shield P4 6 (k0 s0 L3 d0) | 1/boost P1 9 (k1 s0 L3 d0) | 5/shield P3 8 (k0 s1 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 3 | -18.42 |
| 1 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -70.75 |
| 2 | 1 net 1 locked | boost | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 9 | 46.75 |
| 3 | 5 net 5 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 10 | -43.50 |

Highlights:
- t254 star bot 3 (seat 0)
- t852 star bot 5 (seat 3)
- t966 died bot 3 (seat 0) lives left 2
- t966 kill bot 1 (seat 2) → bot 3 (seat 0)
- t1151 star bot 3 (seat 0)

## Match 2  seed 517347593  ended tick 1200

0/shield P1 10 (k2 s0 L2 d1) | 6/shield P4 6 (k0 s0 L3 d0) | 4/shield P3 7 (k1 s0 L2 d1) | 2/pierce P2 8 (k0 s2 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 12 | 10.54 |
| 1 | 6 net 6 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 17 | -69.50 |
| 2 | 4 net 4 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 2 | True | 7 | -75.86 |
| 3 | 2 net 2 locked | pierce | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 10 | -12.03 |

Highlights:
- t270 star bot 2 (seat 3)
- t324 star bot 2 (seat 3)
- t574 died bot 0 (seat 0) lives left 2
- t574 kill bot 4 (seat 2) → bot 0 (seat 0)
- t696 died bot 4 (seat 2) lives left 2
- t696 kill bot 0 (seat 0) → bot 4 (seat 2)
- t1092 died bot 2 (seat 3) lives left 2
- t1092 kill bot 0 (seat 0) → bot 2 (seat 3)
