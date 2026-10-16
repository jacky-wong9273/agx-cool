# Round 1920 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.207e-04. entropy 0.0083.

Partition: 2 0 4 6 / 7 1 3 5

PPO: 0:0.099 1:-0.076 2:-0.044 3:-0.026 4:0.045 5:0.012 6:-0.569 7:-0.225

Reward terms, mean per network seat: dense +2.12, taken_out -16.45, place -12.50, idle -5.50, star_denied -0.75, total -33.08, idle windows 11.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 783210250  ended tick 1200

2/pierce P2 6 (k0 s0 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0) | 4/shield P4 4 (k0 s0 L2 d1) | 6/shield P1 9 (k1 s0 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -31.50 |
| 1 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -33.00 |
| 2 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 11 | -102.83 |
| 3 | 6 net 6 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 9 | 47.00 |

Highlights:
- t620 died bot 4 (seat 2) lives left 2
- t620 kill bot 6 (seat 3) → bot 4 (seat 2)

## Match 2  seed 143042171  ended tick 1200

7/shield P1 17 (k1 s5 L2 d1) | 1/boost P4 7 (k1 s0 L2 d1) | 3/cloak P3 9 (k1 s0 L3 d0) | 5/shield P2 10 (k0 s3 L2 d1)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P1 | 17 | 1 | 5 | 2 | 1 | 0 | 3 | True | 4 | 20.56 |
| 1 | 1 net 1 locked | boost | P4 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 2 | -84.46 |
| 2 | 3 net 3 locked | cloak | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 14 | -47.00 |
| 3 | 5 net 5 free | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 2 | True | 1 | -33.40 |

Highlights:
- t567 died bot 7 (seat 0) lives left 2
- t567 kill bot 1 (seat 1) → bot 7 (seat 0)
- t625 died bot 5 (seat 3) lives left 2
- t625 kill bot 3 (seat 2) → bot 5 (seat 3)
- t718 star bot 5 (seat 3)
- t738 star bot 7 (seat 0)
- t759 star bot 7 (seat 0)
- t800 star bot 5 (seat 3)
- t830 star bot 5 (seat 3)
- t905 died bot 1 (seat 1) lives left 2
- t905 kill bot 7 (seat 0) → bot 1 (seat 1)
- t977 star bot 7 (seat 0)
- t1015 star bot 7 (seat 0)
- t1192 star bot 7 (seat 0)
