# Round 2040 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.108e-04. entropy 0.0082.

Partition: 6 3 5 7 / 2 0 4 1

PPO: 0:-0.135 1:-0.042 2:-0.087 3:-0.032 4:-0.066 5:-0.405 6:0.443 7:-0.192

Reward terms, mean per network seat: dense +4.12, taken_out -18.38, place -12.50, idle -3.75, star_denied -1.69, total -32.19, idle windows 7.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1056672444  ended tick 1200

6/shield P3 6 (k0 s0 L3 d0) | 3/cloak P2 11 (k1 s3 L1 d2) | 5/shield P1 22 (k0 s9 L2 d1) | 7/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=1 deaths=3 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 10 | -59.00 |
| 1 | 3 net 3 locked | cloak | P2 | 11 | 1 | 3 | 1 | 2 | 2 | 1 | True | 7 | -73.06 |
| 2 | 5 net 5 free | shield | P1 | 22 | 0 | 9 | 2 | 1 | 0 | 3 | True | 1 | 54.06 |
| 3 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 5 | -56.00 |

Highlights:
- t241 star bot 5 (seat 2)
- t283 star bot 5 (seat 2)
- t403 star bot 3 (seat 1)
- t418 died bot 3 (seat 1) lives left 2 (own_bomb)
- t443 star bot 5 (seat 2)
- t539 star bot 5 (seat 2)
- t665 star bot 5 (seat 2)
- t718 star bot 5 (seat 2)
- t732 star bot 3 (seat 1)
- t757 died bot 3 (seat 1) lives left 1 (own_bomb)
- t1071 died bot 5 (seat 2) lives left 2
- t1071 kill bot 3 (seat 1) → bot 5 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 326155206  ended tick 1200

2/pierce P3 9 (k1 s0 L3 d0) | 0/shield P4 6 (k0 s0 L3 d0) | 4/pierce P2 11 (k1 s2 L2 d1) | 1/boost P1 12 (k0 s4 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 8 | -43.50 |
| 1 | 0 net 0 locked | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -72.00 |
| 2 | 4 net 4 free | pierce | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 3 | True | 7 | -31.30 |
| 3 | 1 net 1 locked | boost | P1 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 2 | 23.24 |

Highlights:
- t155 star bot 4 (seat 2)
- t225 star bot 1 (seat 3)
- t349 star bot 1 (seat 3)
- t450 star bot 1 (seat 3)
- t604 star bot 1 (seat 3)
- t721 died bot 4 (seat 2) lives left 2
- t721 kill bot 2 (seat 0) → bot 4 (seat 2)
- t722 died bot 1 (seat 3) lives left 2
- t722 kill bot 4 (seat 2) → bot 1 (seat 3)
- t842 star bot 4 (seat 2)
