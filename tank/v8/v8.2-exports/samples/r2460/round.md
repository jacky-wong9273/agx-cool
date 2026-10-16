# Round 2460 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.722e-04. entropy 0.0078.

Partition: 1 7 6 5 / 2 3 0 4

PPO: 0:-0.057 1:0.010 2:-0.103 3:-0.037 4:0.195 5:0.019 6:-0.422 7:1.249

Reward terms, mean per network seat: dense +2.69, taken_out -51.19, place -12.50, idle -3.19, star_denied -0.75, total -64.94, idle windows 6.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 47307489  ended tick 1200

1/boost P4 5 (k1 s0 L1 d2) | 7/shield P2 8 (k2 s0 L1 d2) | 6/shield P1 21 (k3 s3 L3 d0) | 5/shield P3 8 (k0 s3 L1 d2)

m1 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 2 | True | 2 | -145.42 |
| 1 | 7 net 7 free | shield | P2 | 8 | 2 | 0 | 1 | 2 | 0 | 3 | True | 4 | -90.27 |
| 2 | 6 net 6 free | shield | P1 | 21 | 3 | 3 | 3 | 0 | 0 | 1 | True | 7 | 59.75 |
| 3 | 5 net 5 free | shield | P3 | 8 | 0 | 3 | 1 | 2 | 0 | 2 | True | 2 | -123.43 |

Highlights:
- t95 died bot 7 (seat 1) lives left 2
- t95 kill bot 6 (seat 2) → bot 7 (seat 1)
- t162 star bot 5 (seat 3)
- t191 died bot 5 (seat 3) lives left 2
- t191 kill bot 6 (seat 2) → bot 5 (seat 3)
- t211 died bot 1 (seat 0) lives left 2
- t211 kill bot 7 (seat 1) → bot 1 (seat 0)
- t279 star bot 5 (seat 3)
- t290 star bot 6 (seat 2)
- t473 died bot 7 (seat 1) lives left 1
- t473 kill bot 6 (seat 2) → bot 7 (seat 1)
- t584 died bot 5 (seat 3) lives left 1
- t584 kill bot 1 (seat 0) → bot 5 (seat 3)
- t623 died bot 1 (seat 0) lives left 1
- t623 kill bot 7 (seat 1) → bot 1 (seat 0)
- t700 star bot 5 (seat 3)
- t869 star bot 6 (seat 2)
- t917 star bot 6 (seat 2)

## Match 2  seed 227038766  ended tick 1200

2/pierce P3 6 (k0 s0 L3 d0) | 3/cloak P1 10 (k0 s2 L3 d0) | 0/shield P4 3 (k1 s0 L0 d3) | 4/shield P2 7 (k1 s0 L2 d1)

m2 tally  kills=2 deaths=4 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -52.00 |
| 1 | 3 net 3 locked | cloak | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 2 | True | 1 | 53.00 |
| 2 | 0 net 0 locked | shield | P4 | 3 | 1 | 0 | 0 | 3 | 2 | 0 | False | 4 | -176.48 |
| 3 | 4 net 4 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 8 | -44.70 |

Highlights:
- t190 died bot 0 (seat 2) lives left 2
- t190 kill bot 4 (seat 3) → bot 0 (seat 2)
- t367 star bot 3 (seat 1)
- t393 died bot 0 (seat 2) lives left 1 (own_bomb)
- t452 died bot 4 (seat 3) lives left 2
- t452 kill bot 0 (seat 2) → bot 4 (seat 3)
- t472 star bot 3 (seat 1)
- t902 died bot 0 (seat 2) lives left 0 (own_bomb)
