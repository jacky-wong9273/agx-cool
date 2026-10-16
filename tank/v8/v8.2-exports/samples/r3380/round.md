# Round 3380 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.693e-04. entropy 0.0070.

Partition: 1 5 6 4 / 7 0 2 3

PPO: 0:0.061 1:-0.164 2:-0.062 3:-0.106 4:-0.024 5:-0.288 6:-0.181 7:0.734

Reward terms, mean per network seat: dense +2.19, taken_out -18.23, place -12.50, idle -7.00, star_denied -0.66, total -36.20, idle windows 14.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 313551579  ended tick 1200

1/boost P4 4 (k0 s0 L2 d1) | 5/shield P2 6 (k0 s0 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 4/shield P1 9 (k1 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 17 | -82.30 |
| 1 | 5 net 5 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -30.50 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 16 | -29.50 |
| 3 | 4 net 4 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 16 | 45.00 |

Highlights:
- t1063 died bot 1 (seat 0) lives left 2
- t1063 kill bot 4 (seat 3) → bot 1 (seat 0)

## Match 2  seed 290457367  ended tick 1200

7/cloak P2 10 (k2 s0 L2 d1) | 0/shield P3 7 (k1 s0 L2 d1) | 2/pierce P4 7 (k1 s0 L2 d1) | 3/cloak P1 18 (k0 s7 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | cloak | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 1 | True | 12 | -52.42 |
| 1 | 0 net 0 locked | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 9 | -96.55 |
| 2 | 2 net 2 locked | pierce | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 0 | False | 18 | -60.21 |
| 3 | 3 net 3 locked | cloak | P1 | 18 | 0 | 7 | 2 | 1 | 0 | 1 | True | 3 | 16.92 |

Highlights:
- t126 died bot 7 (seat 0) lives left 2
- t126 kill bot 0 (seat 1) → bot 7 (seat 0)
- t193 star bot 3 (seat 3)
- t380 died bot 3 (seat 3) lives left 2
- t380 kill bot 2 (seat 2) → bot 3 (seat 3)
- t430 died bot 0 (seat 1) lives left 2
- t430 kill bot 7 (seat 0) → bot 0 (seat 1)
- t531 star bot 3 (seat 3)
- t559 star bot 3 (seat 3)
- t932 star bot 3 (seat 3)
- t954 star bot 3 (seat 3)
- t1007 star bot 3 (seat 3)
- t1179 star bot 3 (seat 3)
- t1190 died bot 2 (seat 2) lives left 2
- t1190 kill bot 7 (seat 0) → bot 2 (seat 2)
