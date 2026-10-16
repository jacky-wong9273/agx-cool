# Round 6040 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.056e-04. entropy 0.0046.

Partition: 6 0 5 3 / 1 7 2 4

PPO: 0:0.187 1:-0.128 2:0.012 3:0.029 4:-0.511 5:-0.020 6:0.021 7:-0.207

Reward terms, mean per network seat: dense +3.44, taken_out -26.30, place -12.50, idle -4.00, star_denied -0.94, total -40.30, idle windows 8.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 575406798  ended tick 1200

6/shield P4 7 (k1 s0 L2 d1) | 0/shield P1 19 (k1 s6 L2 d1) | 5/shield P2 10 (k2 s0 L2 d1) | 3/cloak P3 7 (k1 s1 L1 d2)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 4 | -92.55 |
| 1 | 0 net 0 locked | shield | P1 | 19 | 1 | 6 | 2 | 1 | 0 | 1 | True | 2 | 22.17 |
| 2 | 5 net 5 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 11 | -28.89 |
| 3 | 3 net 3 locked | cloak | P3 | 7 | 1 | 1 | 1 | 2 | 0 | 3 | True | 6 | -124.30 |

Highlights:
- t170 star bot 0 (seat 1)
- t211 star bot 0 (seat 1)
- t276 died bot 3 (seat 3) lives left 2
- t276 kill bot 6 (seat 0) → bot 3 (seat 3)
- t312 star bot 0 (seat 1)
- t467 star bot 0 (seat 1)
- t524 died bot 0 (seat 1) lives left 2
- t524 kill bot 3 (seat 3) → bot 0 (seat 1)
- t605 died bot 3 (seat 3) lives left 1
- t605 kill bot 5 (seat 2) → bot 3 (seat 3)
- t644 star bot 0 (seat 1)
- t656 star bot 0 (seat 1)
- t776 died bot 6 (seat 0) lives left 2
- t776 kill bot 5 (seat 2) → bot 6 (seat 0)
- t839 died bot 5 (seat 2) lives left 2
- t839 kill bot 0 (seat 1) → bot 5 (seat 2)
- t871 star bot 3 (seat 3)

## Match 2  seed 693272752  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 7/shield P2 7 (k1 s0 L2 d1) | 2/pierce P4 6 (k0 s0 L3 d0) | 4/shield P1 13 (k1 s3 L2 d1)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -60.75 |
| 1 | 7 net 7 free | shield | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 11 | -12.56 |
| 2 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 7 | -54.25 |
| 3 | 4 net 4 free | shield | P1 | 13 | 1 | 3 | 2 | 1 | 0 | 1 | True | 3 | 28.70 |

Highlights:
- t360 star bot 4 (seat 3)
- t426 star bot 4 (seat 3)
- t439 star bot 4 (seat 3)
- t836 died bot 4 (seat 3) lives left 2
- t836 kill bot 7 (seat 1) → bot 4 (seat 3)
- t1113 died bot 7 (seat 1) lives left 2
- t1113 kill bot 4 (seat 3) → bot 7 (seat 1)
