# Round 120 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.997e-04. entropy 0.0099.

Partition: 7 5 0 6 / 1 3 2 4

PPO: 0:-0.187 1:0.055 2:-0.103 3:-0.007 4:-0.346 5:-0.076 6:0.629 7:-0.334

Reward terms, mean per network seat: dense -0.06, taken_out -45.51, place -12.50, idle -5.56, star_denied -0.28, total -63.92, idle windows 11.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 113867021  ended tick 1200

7/shield P2 2 (k0 s0 L1 d2) | 5/shield P3 2 (k0 s0 L1 d2) | 0/shield P1 12 (k2 s0 L3 d0) | 6/boost P4 0 (k0 s0 L0 d3)

m1 tally  kills=2 deaths=7 suicides=5

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 2 | 0 | 0 | 1 | 2 | 2 | 2 | True | 22 | -92.95 |
| 1 | 5 net 5 free | shield | P3 | 2 | 0 | 0 | 1 | 2 | 1 | 3 | True | 5 | -57.26 |
| 2 | 0 net 0 locked | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 19 | 46.50 |
| 3 | 6 net 6 free | boost | P4 | 0 | 0 | 0 | 0 | 3 | 2 | 0 | False | 5 | -164.61 |

Highlights:
- t212 died bot 6 (seat 3) lives left 2 (own_bomb)
- t407 died bot 7 (seat 0) lives left 2 (own_bomb)
- t660 died bot 6 (seat 3) lives left 1 (own_bomb)
- t879 died bot 5 (seat 1) lives left 2 (own_bomb)
- t1004 died bot 6 (seat 3) lives left 0
- t1004 kill bot 0 (seat 2) → bot 6 (seat 3)
- t1005 died bot 7 (seat 0) lives left 1 (own_bomb)
- t1113 died bot 5 (seat 1) lives left 1
- t1113 kill bot 0 (seat 2) → bot 5 (seat 1)

## Match 2  seed 143626506  ended tick 1200

1/boost P3 7 (k1 s0 L2 d1) | 3/cloak P1 9 (k1 s1 L2 d1) | 2/pierce P2 7 (k1 s2 L0 d3) | 4/shield P4 5 (k1 s0 L1 d2)

m2 tally  kills=4 deaths=7 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 11 | -80.29 |
| 1 | 3 net 3 locked | cloak | P1 | 9 | 1 | 1 | 2 | 1 | 0 | 2 | True | 10 | 19.07 |
| 2 | 2 net 2 locked | pierce | P2 | 7 | 1 | 2 | 0 | 3 | 2 | 0 | False | 2 | -62.25 |
| 3 | 4 net 4 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 1 | 3 | True | 15 | -119.55 |

Highlights:
- t322 star bot 3 (seat 1)
- t347 died bot 2 (seat 2) lives left 2 (own_bomb)
- t529 star bot 2 (seat 2)
- t567 died bot 4 (seat 3) lives left 2
- t567 kill bot 2 (seat 2) → bot 4 (seat 3)
- t667 died bot 1 (seat 0) lives left 2
- t667 kill bot 3 (seat 1) → bot 1 (seat 0)
- t794 died bot 3 (seat 1) lives left 2
- t794 kill bot 4 (seat 3) → bot 3 (seat 1)
- t959 died bot 2 (seat 2) lives left 1 (own_bomb)
- t1039 died bot 4 (seat 3) lives left 1 (own_bomb)
- t1107 star bot 2 (seat 2)
- t1200 died bot 2 (seat 2) lives left 0
- t1200 kill bot 1 (seat 0) → bot 2 (seat 2)
