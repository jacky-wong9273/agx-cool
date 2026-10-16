# Round 3500 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.544e-04. entropy 0.0069.

Partition: 2 0 7 5 / 6 4 3 1

PPO: 0:-0.018 1:-0.051 2:-0.026 3:-0.044 4:-0.111 5:-0.157 6:-0.112 7:-0.106

Reward terms, mean per network seat: dense +1.50, taken_out -12.33, place -12.50, idle -6.19, star_denied -0.56, total -30.08, idle windows 12.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 878319319  ended tick 1200

2/pierce P4 4 (k0 s0 L2 d1) | 0/shield P1 13 (k1 s3 L2 d1) | 7/shield P2 9 (k1 s0 L3 d0) | 5/shield P3 7 (k1 s0 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 12 | -116.53 |
| 1 | 0 net 0 locked | shield | P1 | 13 | 1 | 3 | 2 | 1 | 0 | 2 | True | 1 | 14.78 |
| 2 | 7 net 7 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 18 | -7.25 |
| 3 | 5 net 5 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 12 | -54.86 |

Highlights:
- t179 died bot 2 (seat 0) lives left 2
- t179 kill bot 0 (seat 1) → bot 2 (seat 0)
- t433 died bot 0 (seat 1) lives left 2
- t433 kill bot 5 (seat 3) → bot 0 (seat 1)
- t784 star bot 0 (seat 1)
- t800 star bot 0 (seat 1)
- t923 star bot 0 (seat 1)
- t1091 died bot 5 (seat 3) lives left 2
- t1091 kill bot 7 (seat 2) → bot 5 (seat 3)

## Match 2  seed 328091660  ended tick 1200

6/shield P2 6 (k0 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 3/cloak P1 12 (k0 s3 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 16 | -43.08 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -46.58 |
| 2 | 3 net 3 locked | cloak | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 1 | True | 3 | 53.50 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 13 | -40.58 |

Highlights:
- t261 star bot 3 (seat 2)
- t302 star bot 3 (seat 2)
- t964 star bot 3 (seat 2)
