# Round 360 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.971e-04. entropy 0.0097.

Partition: 5 1 3 6 / 0 2 4 7

PPO: 0:0.009 1:-0.085 2:-0.061 3:-0.021 4:0.364 5:-0.006 6:-0.088 7:-0.442

Reward terms, mean per network seat: dense +0.44, taken_out -27.80, place -12.50, idle -5.81, star_denied -0.47, total -46.14, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 7391721  ended tick 1200

5/shield P4 4 (k0 s0 L2 d1) | 1/boost P3 6 (k0 s1 L2 d1) | 3/cloak P2 7 (k1 s0 L2 d1) | 6/shield P1 10 (k2 s1 L1 d2)

m1 tally  kills=3 deaths=5 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 12 | -95.17 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 1 | 2 | 1 | 1 | 1 | True | 9 | -91.34 |
| 2 | 3 net 3 locked | cloak | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 3 | True | 16 | -46.76 |
| 3 | 6 net 6 free | shield | P1 | 10 | 2 | 1 | 1 | 2 | 1 | 3 | True | 6 | 6.14 |

Highlights:
- t243 died bot 1 (seat 1) lives left 2 (own_bomb)
- t465 star bot 1 (seat 1)
- t502 died bot 3 (seat 2) lives left 2
- t502 kill bot 6 (seat 3) → bot 3 (seat 2)
- t697 died bot 6 (seat 3) lives left 2
- t697 kill bot 3 (seat 2) → bot 6 (seat 3)
- t809 star bot 6 (seat 3)
- t829 died bot 5 (seat 0) lives left 2
- t829 kill bot 6 (seat 3) → bot 5 (seat 0)
- t1050 died bot 6 (seat 3) lives left 1 (own_bomb)

## Match 2  seed 820269710  ended tick 1200

0/shield P1 10 (k0 s3 L2 d1) | 2/pierce P2 6 (k0 s0 L3 d0) | 4/shield P4 2 (k0 s0 L1 d2) | 7/shield P3 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=3 suicides=3

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 10 | 0 | 3 | 2 | 1 | 1 | 2 | True | 12 | 16.03 |
| 1 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 7 | -25.75 |
| 2 | 4 net 4 free | shield | P4 | 2 | 0 | 0 | 1 | 2 | 2 | 0 | False | 9 | -100.52 |
| 3 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -31.75 |

Highlights:
- t710 died bot 4 (seat 2) lives left 2 (own_bomb)
- t717 died bot 0 (seat 0) lives left 2 (own_bomb)
- t894 star bot 0 (seat 0)
- t913 star bot 0 (seat 0)
- t951 star bot 0 (seat 0)
- t1200 died bot 4 (seat 2) lives left 1 (own_bomb)
