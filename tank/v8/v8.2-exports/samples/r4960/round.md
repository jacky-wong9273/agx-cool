# Round 4960 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.557e-04. entropy 0.0055.

Partition: 6 7 4 2 / 3 1 0 5

PPO: 0:0.102 1:-0.044 2:-0.057 3:-0.051 4:-0.035 5:-0.338 6:0.050 7:0.004

Reward terms, mean per network seat: dense +0.12, taken_out -1.26, place -12.50, idle -6.00, star_denied -0.09, total -19.73, idle windows 12.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 884202036  ended tick 1200

6/boost P1 6 (k0 s0 L3 d0) | 7/shield P2 6 (k0 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 2/pierce P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | boost | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 17 | -21.00 |
| 1 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 0 | -12.50 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 12 | -18.50 |
| 3 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | -25.50 |

Highlights: none recorded.

## Match 2  seed 635656388  ended tick 1200

3/cloak P2 6 (k0 s1 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0) | 0/shield P4 6 (k0 s0 L3 d0) | 5/shield P1 9 (k1 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 2 | -10.59 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -60.25 |
| 2 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 14 | -57.75 |
| 3 | 5 net 5 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 7 | 48.25 |

Highlights:
- t241 star bot 3 (seat 0)
- t1085 died bot 3 (seat 0) lives left 2
- t1085 kill bot 5 (seat 3) → bot 3 (seat 0)
