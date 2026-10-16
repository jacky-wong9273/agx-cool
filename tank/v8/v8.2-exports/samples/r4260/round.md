# Round 4260 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.538e-04. entropy 0.0062.

Partition: 3 0 4 1 / 7 2 6 5

PPO: 0:-0.086 1:-0.031 2:-0.157 3:0.002 4:-0.186 5:-0.501 6:-0.156 7:0.011

Reward terms, mean per network seat: dense +2.06, taken_out -13.52, place -12.50, idle -7.12, star_denied -0.75, total -31.83, idle windows 14.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 500497860  ended tick 1200

3/cloak P1 18 (k0 s8 L1 d2) | 0/shield P2 10 (k2 s0 L2 d1) | 4/shield P4 6 (k0 s0 L3 d0) | 1/boost P3 9 (k1 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P1 | 18 | 0 | 8 | 1 | 2 | 0 | 2 | True | 3 | 13.72 |
| 1 | 0 net 0 locked | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 10 | -34.54 |
| 2 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 22 | -74.00 |
| 3 | 1 net 1 locked | boost | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 20 | -50.00 |

Highlights:
- t132 star bot 3 (seat 0)
- t250 star bot 3 (seat 0)
- t263 star bot 3 (seat 0)
- t300 star bot 3 (seat 0)
- t452 star bot 3 (seat 0)
- t620 star bot 3 (seat 0)
- t677 star bot 3 (seat 0)
- t727 died bot 0 (seat 1) lives left 2
- t727 kill bot 1 (seat 3) → bot 0 (seat 1)
- t764 died bot 3 (seat 0) lives left 2
- t764 kill bot 0 (seat 1) → bot 3 (seat 0)
- t971 star bot 3 (seat 0)
- t985 died bot 3 (seat 0) lives left 1
- t985 kill bot 0 (seat 1) → bot 3 (seat 0)

## Match 2  seed 429614073  ended tick 1200

7/shield P2 6 (k0 s0 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0) | 6/shield P4 4 (k0 s0 L2 d1) | 5/shield P1 9 (k1 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 14 | -27.00 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -31.50 |
| 2 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 12 | -98.30 |
| 3 | 5 net 5 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 10 | 47.00 |

Highlights:
- t776 died bot 6 (seat 2) lives left 2
- t776 kill bot 5 (seat 3) → bot 6 (seat 2)
