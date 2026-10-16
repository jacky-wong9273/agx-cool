# Round 1140 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.715e-04. entropy 0.0090.

Partition: 6 3 5 4 / 2 7 1 0

PPO: 0:-0.054 1:0.017 2:-0.046 3:-0.205 4:1.487 5:-0.092 6:-0.134 7:-0.034

Reward terms, mean per network seat: dense +0.25, taken_out -11.07, place -12.50, idle -5.81, star_denied -0.09, total -29.23, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 80686430  ended tick 1200

6/shield P2 6 (k0 s0 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 5/shield P1 9 (k1 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -30.50 |
| 1 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 16 | -28.00 |
| 2 | 5 net 5 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 12 | 46.00 |
| 3 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 15 | -117.14 |

Highlights:
- t158 died bot 4 (seat 3) lives left 2
- t158 kill bot 5 (seat 2) → bot 4 (seat 3)

## Match 2  seed 786359486  ended tick 1200

2/pierce P4 2 (k0 s0 L1 d2) | 7/shield P3 6 (k0 s0 L3 d0) | 1/boost P2 8 (k0 s1 L3 d0) | 0/shield P1 12 (k2 s0 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 4 | -106.19 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 10 | -46.25 |
| 2 | 1 net 1 locked | boost | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 2 | 0.00 |
| 3 | 0 net 0 locked | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 13 | 48.25 |

Highlights:
- t100 star bot 1 (seat 2)
- t594 died bot 2 (seat 0) lives left 2
- t594 kill bot 0 (seat 3) → bot 2 (seat 0)
- t1155 died bot 2 (seat 0) lives left 1
- t1155 kill bot 0 (seat 3) → bot 2 (seat 0)
