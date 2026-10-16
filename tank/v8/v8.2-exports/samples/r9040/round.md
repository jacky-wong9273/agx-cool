# Round 9040 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.203e-04. entropy 0.0019.

Partition: 6 4 3 5 / 0 2 7 1

PPO: 0:0.026 1:0.055 2:-0.001 3:-0.146 4:0.007 5:-0.046 6:-0.055 7:-0.424

Reward terms, mean per network seat: dense +1.81, taken_out -9.46, place -12.50, idle -6.19, star_denied -0.66, total -27.00, idle windows 12.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 663709011  ended tick 1200

6/shield P2 6 (k0 s0 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 3/cloak P1 12 (k0 s3 L3 d0) | 5/shield P4 6 (k0 s0 L3 d0)

m1 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 5 | -37.08 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -46.08 |
| 2 | 3 net 3 locked | cloak | P1 | 12 | 0 | 3 | 3 | 0 | 0 | 3 | True | 8 | 51.50 |
| 3 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -46.08 |

Highlights:
- t969 star bot 3 (seat 2)
- t1015 star bot 3 (seat 2)
- t1050 star bot 3 (seat 2)

## Match 2  seed 591964978  ended tick 1200

0/shield P2 11 (k1 s3 L1 d2) | 2/pierce P3 6 (k0 s0 L3 d0) | 7/shield P1 12 (k2 s1 L2 d1) | 1/boost P4 6 (k0 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 11 | 1 | 3 | 1 | 2 | 0 | 1 | True | 2 | -61.98 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 15 | -59.50 |
| 2 | 7 net 7 free | shield | P1 | 12 | 2 | 1 | 2 | 1 | 0 | 3 | True | 0 | 44.77 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -61.50 |

Highlights:
- t239 star bot 0 (seat 0)
- t274 star bot 0 (seat 0)
- t435 died bot 0 (seat 0) lives left 2
- t435 kill bot 7 (seat 2) → bot 0 (seat 0)
- t715 star bot 7 (seat 2)
- t886 died bot 0 (seat 0) lives left 1
- t886 kill bot 7 (seat 2) → bot 0 (seat 0)
- t1080 died bot 7 (seat 2) lives left 2
- t1080 kill bot 0 (seat 0) → bot 7 (seat 2)
- t1154 star bot 0 (seat 0)
