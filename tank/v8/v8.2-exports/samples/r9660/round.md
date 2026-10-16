# Round 9660 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.026e-04. entropy 0.0013.

Partition: 5 6 2 4 / 0 7 3 1

PPO: 0:0.038 1:-0.012 2:0.030 3:0.011 4:-0.202 5:0.021 6:-0.393 7:-0.343

Reward terms, mean per network seat: dense +1.69, taken_out -16.70, place -12.50, idle -6.31, star_denied -0.47, total -34.30, idle windows 12.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 603117906  ended tick 1200

5/shield P4 2 (k0 s0 L1 d2) | 6/shield P1 16 (k2 s2 L3 d0) | 2/pierce P2 8 (k2 s0 L1 d2) | 4/shield P3 8 (k0 s1 L3 d0)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 1 | True | 6 | -134.71 |
| 1 | 6 net 6 free | shield | P1 | 16 | 2 | 2 | 3 | 0 | 0 | 3 | True | 4 | 57.75 |
| 2 | 2 net 2 locked | pierce | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 2 | True | 13 | -71.43 |
| 3 | 4 net 4 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 16 | -47.00 |

Highlights:
- t49 died bot 2 (seat 2) lives left 2
- t49 kill bot 6 (seat 1) → bot 2 (seat 2)
- t72 star bot 4 (seat 3)
- t275 star bot 6 (seat 1)
- t603 died bot 5 (seat 0) lives left 2
- t603 kill bot 2 (seat 2) → bot 5 (seat 0)
- t687 star bot 6 (seat 1)
- t750 died bot 5 (seat 0) lives left 1
- t750 kill bot 2 (seat 2) → bot 5 (seat 0)
- t986 died bot 2 (seat 2) lives left 1
- t986 kill bot 6 (seat 1) → bot 2 (seat 2)

## Match 2  seed 816924577  ended tick 1200

0/shield P2 6 (k0 s0 L3 d0) | 7/shield P1 10 (k0 s2 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 17 | -42.33 |
| 1 | 7 net 7 free | shield | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 6 | 51.00 |
| 2 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -45.83 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 15 | -41.83 |

Highlights:
- t811 star bot 7 (seat 1)
- t850 star bot 7 (seat 1)
