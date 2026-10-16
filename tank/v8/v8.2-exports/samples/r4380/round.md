# Round 4380 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.372e-04. entropy 0.0061.

Partition: 2 4 3 5 / 0 7 6 1

PPO: 0:-0.035 1:-0.037 2:-0.070 3:0.070 4:0.633 5:-0.054 6:-0.002 7:0.015

Reward terms, mean per network seat: dense +0.88, taken_out -14.29, place -12.50, idle -8.00, star_denied -0.38, total -34.29, idle windows 16.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1047687454  ended tick 1200

2/pierce P2 6 (k0 s0 L3 d0) | 4/shield P4 5 (k1 s0 L1 d2) | 3/cloak P1 13 (k1 s3 L2 d1) | 5/shield P3 6 (k0 s0 L3 d0)

m1 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 17 | -30.25 |
| 1 | 4 net 4 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 1 | 3 | True | 17 | -114.07 |
| 2 | 3 net 3 locked | cloak | P1 | 13 | 1 | 3 | 2 | 1 | 0 | 1 | True | 1 | 9.45 |
| 3 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 21 | -31.75 |

Highlights:
- t219 died bot 3 (seat 2) lives left 2
- t219 kill bot 4 (seat 1) → bot 3 (seat 2)
- t426 died bot 4 (seat 1) lives left 2
- t426 kill bot 3 (seat 2) → bot 4 (seat 1)
- t927 star bot 3 (seat 2)
- t950 star bot 3 (seat 2)
- t1003 star bot 3 (seat 2)
- t1169 died bot 4 (seat 1) lives left 1 (own_bomb)

## Match 2  seed 331264600  ended tick 1200

0/shield P2 6 (k0 s1 L2 d1) | 7/shield P3 6 (k0 s0 L3 d0) | 6/shield P1 9 (k1 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 6 | 0 | 1 | 2 | 1 | 0 | 3 | True | 12 | -28.49 |
| 1 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 22 | -61.75 |
| 2 | 6 net 6 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 18 | 43.75 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 20 | -61.25 |

Highlights:
- t256 star bot 0 (seat 0)
- t896 died bot 0 (seat 0) lives left 2
- t896 kill bot 6 (seat 2) → bot 0 (seat 0)
